#!/usr/bin/env python3
"""zotero_sync.py — exporte les annotations Zotero vers library/notes/.

Prérequis :
  - Zotero 7+ ouvert
  - Settings -> Advanced -> "Allow other applications on this computer
    to communicate with Zotero" coché

Usage :
  python scripts/zotero_sync.py --all
  python scripts/zotero_sync.py --id arxiv:1706.03762
  python scripts/zotero_sync.py --check
  python scripts/zotero_sync.py --check --offline
  python scripts/zotero_sync.py --self-test

Zéro dépendance : stdlib uniquement.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CARDS = REPO / "library" / "cards"
NOTES = REPO / "library" / "notes"
LOCK = REPO / "library" / "zotero.lock.json"
DEFAULT_API = "http://127.0.0.1:23119/api"

HEADERS = {
    "Zotero-Allowed-Request": "true",
    "Accept": "application/json",
}

COLORS = {
    "#ffd400": "yellow",
    "#ff6666": "red",
    "#5fb236": "green",
    "#2ea8e5": "blue",
    "#a28ae5": "purple",
    "#e56eee": "magenta",
    "#f19837": "orange",
    "#aaaaaa": "gray",
}


class ZoteroError(RuntimeError):
    """Erreur de communication ou de données Zotero."""


# ---------------------------------------------------------------------------
# Frontmatter YAML minimal (sous-ensemble utilisé par les fiches)
# ---------------------------------------------------------------------------


def strip_comment(value: str) -> str:
    in_single = in_double = False
    for index, char in enumerate(value):
        if char == "'" and not in_double:
            in_single = not in_single
        elif char == '"' and not in_single:
            in_double = not in_double
        elif char == "#" and not in_single and not in_double:
            if index == 0 or value[index - 1].isspace():
                return value[:index].rstrip()
    return value


def parse_scalar(value: str):
    if len(value) >= 2 and value[0] == value[-1] == '"':
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return value[1:-1]
    if len(value) >= 2 and value[0] == value[-1] == "'":
        return value[1:-1]
    if value == "[]":
        return []
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        return [parse_scalar(part.strip()) for part in inner.split(",")] if inner else []
    lowered = value.lower()
    if lowered in ("null", "~"):
        return None
    if lowered == "true":
        return True
    if lowered == "false":
        return False
    if re.fullmatch(r"-?\d+", value):
        return int(value)
    if re.fullmatch(r"-?\d+\.\d+", value):
        return float(value)
    return value


def parse_frontmatter(text: str):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    end = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            end = index
            break
    if end is None:
        return {}, text

    data: dict = {}
    current: dict | None = data
    current_list: list | None = None
    fm_lines = lines[1:end]

    for index, raw in enumerate(fm_lines):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        stripped = raw.strip()

        if indent > 0 and current_list is not None and stripped.startswith("- "):
            current_list.append(parse_scalar(strip_comment(stripped[2:].strip())))
            continue

        key, separator, value = stripped.partition(":")
        if not separator:
            continue
        key = key.strip()
        value = strip_comment(value.strip())

        if indent == 0:
            current_list = None
            if value == "":
                is_block = False
                is_list = False
                for following in fm_lines[index + 1 :]:
                    if not following.strip() or following.lstrip().startswith("#"):
                        continue
                    is_block = (len(following) - len(following.lstrip(" "))) > 0
                    is_list = is_block and following.strip().startswith("- ")
                    break
                if is_block:
                    if is_list:
                        data[key] = []
                        current = None
                        current_list = data[key]
                    else:
                        data[key] = {}
                        current = data[key]
                else:
                    data[key] = ""
                    current = data
            else:
                data[key] = parse_scalar(value)
                current = data
        elif isinstance(current, dict):
            current[key] = parse_scalar(value) if value != "" else {}

    return data, "\n".join(lines[end + 1 :])


# ---------------------------------------------------------------------------
# Zotero local API
# ---------------------------------------------------------------------------


def api_base(api: str, library: str) -> str:
    if library in ("", "user"):
        return f"{api}/users/0"
    if library.startswith("group:"):
        return f"{api}/groups/{library.split(':', 1)[1]}"
    raise ZoteroError(f"zotero.library invalide : {library!r} (attendu user ou group:<id>)")


def get_json(url: str):
    request = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        if exc.code == 403:
            raise ZoteroError(
                "Zotero a refusé la requête (403). Active "
                '"Allow other applications on this computer to communicate with Zotero".'
            ) from exc
        if exc.code == 404:
            raise ZoteroError(f"Item Zotero introuvable : {url}") from exc
        raise ZoteroError(f"HTTP {exc.code} sur {url}") from exc
    except urllib.error.URLError as exc:
        raise ZoteroError(
            f"Zotero ne répond pas sur {DEFAULT_API}. Lance Zotero et active l'API locale. "
            f"({exc.reason})"
        ) from exc


def get_item(api: str, library: str, key: str):
    return get_json(f"{api_base(api, library)}/items/{key}")


def get_children(api: str, library: str, key: str):
    payload = get_json(f"{api_base(api, library)}/items/{key}/children")
    return payload if isinstance(payload, list) else []


def collect_annotations(api: str, library: str, item_key: str):
    annotations: list[dict] = []
    for child in get_children(api, library, item_key):
        data = child.get("data") or {}
        child_key = child.get("key")
        if data.get("itemType") == "annotation":
            annotations.append(data)
        elif data.get("itemType") == "attachment" and child_key:
            for grandchild in get_children(api, library, child_key):
                grandchild_data = grandchild.get("data") or {}
                if grandchild_data.get("itemType") == "annotation":
                    annotations.append(grandchild_data)

    seen = set()
    unique = []
    for annotation in annotations:
        marker = annotation.get("key") or (
            (annotation.get("annotationText") or "")[:80],
            annotation.get("annotationPageLabel", ""),
        )
        if marker in seen:
            continue
        seen.add(marker)
        unique.append(annotation)

    unique.sort(
        key=lambda a: (
            a.get("annotationSortIndex") or "",
            a.get("annotationPageLabel") or "",
            a.get("key") or "",
        )
    )
    return unique


# ---------------------------------------------------------------------------
# Rendu
# ---------------------------------------------------------------------------


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def last_modified(item_data: dict, annotations: list[dict]) -> str:
    values = [item_data.get("dateModified")]
    values += [annotation.get("dateModified") for annotation in annotations]
    present = [value for value in values if isinstance(value, str) and value]
    return max(present) if present else now_iso()


def yaml_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def safe_filename(value: str) -> str:
    cleaned = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", value).strip()
    return cleaned or "paper"


def color_name(value: str | None) -> str:
    return COLORS.get((value or "").lower(), value or "unknown")


def note_path_for(citekey: str) -> Path:
    return NOTES / f"{safe_filename(citekey)}.md"


def render_note(
    item_data: dict,
    annotations: list[dict],
    citekey: str,
    item_key: str,
    fallback_title: str = "",
) -> str:
    title = item_data.get("title") or fallback_title or citekey
    synced = last_modified(item_data, annotations)
    lines = [
        "---",
        f"zotero_key: {item_key}",
        f"citekey: {citekey}",
        f"title: {yaml_string(title)}",
        f"synced: {synced}",
        f"annotation_count: {len(annotations)}",
        "---",
        f"# Annotations — {title}",
        "",
    ]

    for annotation in annotations:
        text = (annotation.get("annotationText") or "").strip()
        comment = (annotation.get("annotationComment") or "").strip()
        if not text and not comment:
            continue
        page = annotation.get("annotationPageLabel") or "?"
        lines.append(f"> [!quote] p. {page} · {color_name(annotation.get('annotationColor'))}")
        if text:
            for text_line in text.splitlines():
                lines.append(f"> {text_line}")
        if comment:
            lines.append(">")
            lines.append("> **Commentaire :**")
            for comment_line in comment.splitlines():
                lines.append(f"> {comment_line}")
        lines.append("")

    lines.append(
        "<!-- Généré par scripts/zotero_sync.py depuis Zotero. "
        "Ne pas éditer à la main : les modifications seront écrasées au prochain sync. -->"
    )
    return "\n".join(lines).rstrip() + "\n"


def resolve_citekey(card: dict, item_data: dict) -> str:
    zotero = card.get("zotero") or {}
    citekey = zotero.get("citekey") or card.get("citekey") or ""
    if not citekey:
        extra = item_data.get("extra") or ""
        match = re.search(r"Citation Key:\s*(\S+)", extra)
        if match:
            citekey = match.group(1)
    if not citekey:
        raise ZoteroError(
            f"{card.get('id') or '?'} : pas de citekey. Renseigne zotero.citekey."
        )
    return citekey


# ---------------------------------------------------------------------------
# Fichiers
# ---------------------------------------------------------------------------


def load_cards():
    cards = []
    for path in sorted(CARDS.glob("*.md")):
        if path.name.startswith("_"):
            continue
        data, _ = parse_frontmatter(path.read_text(encoding="utf-8"))
        if data:
            cards.append((path, data))
    return cards


def load_lock() -> dict:
    if LOCK.exists():
        try:
            payload = json.loads(LOCK.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ZoteroError(f"{LOCK} invalide : {exc}") from exc
        if not isinstance(payload, dict):
            raise ZoteroError(f"{LOCK} doit contenir un objet JSON")
        payload.setdefault("version", 1)
        payload.setdefault("items", {})
        return payload
    return {"version": 1, "items": {}}


def write_if_changed(path: Path, content: str) -> bool:
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(content, encoding="utf-8")
    temporary.replace(path)
    return True


def save_lock(lock: dict) -> None:
    lock["version"] = 1
    write_if_changed(
        LOCK,
        json.dumps(lock, indent=2, ensure_ascii=False) + "\n",
    )


# ---------------------------------------------------------------------------
# Commandes
# ---------------------------------------------------------------------------


def sync_card(path: Path, card: dict, api: str, lock: dict) -> bool:
    zotero = card.get("zotero") or {}
    key = zotero.get("key")
    if not key:
        print(f"skip {path.name}: pas de zotero.key")
        return False

    library = zotero.get("library") or "user"
    item = get_item(api, library, key)
    item_data = item.get("data") or {}
    annotations = collect_annotations(api, library, key)
    citekey = resolve_citekey(card, item_data)

    note = render_note(
        item_data,
        annotations,
        citekey,
        key,
        fallback_title=card.get("title") or "",
    )
    note_path = note_path_for(citekey)
    changed = write_if_changed(note_path, note)
    digest = hashlib.sha256(note.encode("utf-8")).hexdigest()

    card_id = card.get("id") or path.stem
    lock["items"][card_id] = {
        "library": library,
        "key": key,
        "citekey": citekey,
        "annotations": str(note_path.relative_to(REPO)).replace("\\", "/"),
        "annotations_sha256": digest,
        "annotation_count": len(annotations),
        "synced": last_modified(item_data, annotations),
    }

    state = "updated" if changed else "unchanged"
    print(
        f"{state} {note_path.relative_to(REPO)} "
        f"({len(annotations)} annotation(s), item {key})"
    )
    return changed


def command_all(api: str, lock: dict) -> int:
    cards = load_cards()
    selected = [(path, card) for path, card in cards if (card.get("zotero") or {}).get("key")]
    if not selected:
        print("Aucune fiche avec zotero.key.")
        return 0

    for path, card in selected:
        sync_card(path, card, api, lock)

    save_lock(lock)
    print(f"{len(selected)} fiche(s) synchronisée(s).")
    return 0


def command_one(api: str, lock: dict, card_id: str) -> int:
    matches = []
    for path, card in load_cards():
        zotero = card.get("zotero") or {}
        candidates = {
            card.get("id"),
            card.get("citekey"),
            zotero.get("citekey"),
            path.stem,
        }
        if card_id in candidates:
            matches.append((path, card))
    if not matches:
        raise ZoteroError(f"Aucune fiche ne correspond à {card_id!r}")
    if len(matches) > 1:
        print(f"Attention : {len(matches)} fiches correspondent, je prends la première.")
    path, card = matches[0]
    sync_card(path, card, api, lock)
    save_lock(lock)
    return 0


def command_check(api: str, lock: dict, offline: bool) -> int:
    errors: list[str] = []
    warnings: list[str] = []
    cards = load_cards()

    if not cards:
        warnings.append("Aucune fiche dans library/cards/.")

    for path, card in cards:
        card_id = card.get("id") or path.stem
        status = card.get("status") or "inbox"
        zotero = card.get("zotero") or {}
        key = zotero.get("key")

        if status != "inbox" and not key:
            errors.append(f"{card_id}: status={status} mais pas de zotero.key")
            continue
        if not key:
            continue

        citekey = zotero.get("citekey") or card.get("citekey") or ""
        annotations = None

        if not offline:
            library = zotero.get("library") or "user"
            try:
                item = get_item(api, library, key)
                item_data = item.get("data") or {}
                citekey = resolve_citekey(card, item_data)
                annotations = collect_annotations(api, library, key)
            except ZoteroError as exc:
                errors.append(f"{card_id}: {exc}")
                continue

        if not citekey:
            errors.append(f"{card_id}: pas de citekey")
            continue

        note_path = note_path_for(citekey)
        if not note_path.exists():
            errors.append(
                f"{card_id}: note manquante {note_path.relative_to(REPO)} — lance --all"
            )
            continue

        digest = hashlib.sha256(note_path.read_text(encoding="utf-8")).hexdigest()
        entry = (lock.get("items") or {}).get(card_id)
        if not entry:
            errors.append(f"{card_id}: absent de library/zotero.lock.json — lance --all")
        else:
            if entry.get("annotations_sha256") != digest:
                errors.append(
                    f"{card_id}: note modifiée depuis le dernier sync — relance --all"
                )
            if annotations is not None and entry.get("annotation_count") != len(annotations):
                warnings.append(
                    f"{card_id}: {len(annotations)} annotation(s) dans Zotero "
                    f"vs {entry.get('annotation_count')} dans le lock — relance --all"
                )

    for warning in warnings:
        print(f"WARN  {warning}")
    for error in errors:
        print(f"ERROR {error}", file=sys.stderr)

    if errors:
        print(f"{len(errors)} erreur(s), {len(warnings)} avertissement(s).", file=sys.stderr)
        return 1
    print(f"OK — {len(cards)} fiche(s) vérifiée(s), {len(warnings)} avertissement(s).")
    return 0


def self_test() -> int:
    sample = """---
id: arxiv:1234.5678
citekey: test2026
title: "A # B"
zotero:
  library: user
  key: ABCD1234
  citekey: test2026
annotations: library/notes/test2026.md
status: read # commentaire
---
body
"""
    data, body = parse_frontmatter(sample)
    assert data["id"] == "arxiv:1234.5678"
    assert data["title"] == "A # B"
    assert data["zotero"]["key"] == "ABCD1234"
    assert data["status"] == "read"
    assert body.strip() == "body"

    note = render_note(
        {"title": "A # B"},
        [
            {
                "annotationText": "hello\nworld",
                "annotationComment": "ok",
                "annotationPageLabel": "3",
                "annotationColor": "#ffd400",
            }
        ],
        "test2026",
        "ABCD1234",
    )
    assert "annotation_count: 1" in note
    assert "> hello" in note
    assert "> world" in note
    assert "p. 3" in note
    assert "yellow" in note
    assert safe_filename('a:b/c') == "a_b_c"

    blocks = """---
changes:
  - rules/a.md
  - evals/b.py
tags: [x, y]
---
"""
    block_data, _ = parse_frontmatter(blocks)
    assert block_data["changes"] == ["rules/a.md", "evals/b.py"]
    assert block_data["tags"] == ["x", "y"]

    print("self-test OK")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Exporte les annotations Zotero vers library/notes/.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--all", action="store_true", help="synchronise toutes les fiches avec zotero.key")
    group.add_argument("--id", help="synchronise une fiche par id, citekey ou clé Zotero")
    group.add_argument("--check", action="store_true", help="vérifie les fiches et les notes (CI)")
    group.add_argument("--self-test", action="store_true", help="test interne sans Zotero")
    parser.add_argument("--offline", action="store_true", help="avec --check : ne contacte pas Zotero")
    parser.add_argument("--api", default=DEFAULT_API, help=f"base de l'API locale (défaut {DEFAULT_API})")
    args = parser.parse_args()

    try:
        if args.self_test:
            return self_test()
        lock = load_lock()
        if args.check:
            return command_check(args.api, lock, args.offline)
        if args.all:
            if args.offline:
                raise ZoteroError("--offline n'a de sens qu'avec --check")
            return command_all(args.api, lock)
        return command_one(args.api, lock, args.id)
    except ZoteroError as exc:
        print(f"ERREUR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""research_tree.py — arbre de recherche fiche ↔ recherche ↔ hypothèse ↔ technique ↔ changement.

Usage :
  python scripts/research_tree.py                 # vue globale sur stdout
  python scripts/research_tree.py --view kuro     # vue Kuro seule
  python scripts/research_tree.py --write         # écrit RESEARCH_TREE.md
  python scripts/research_tree.py --check         # CI : liens + arXiv cités
  python scripts/research_tree.py --check --offline
  python scripts/research_tree.py --self-test

Le modèle est un DAG stocké en données (fiches, ledger, registre) et rendu
en arbre par recherche. Zéro dépendance : stdlib uniquement.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO = SCRIPT_DIR.parent
CARDS = REPO / "library" / "cards"
TECHNIQUES = REPO / "library" / "techniques.yaml"
RESEARCH_MAP = REPO / "RESEARCH_MAP.md"
RESEARCHES = REPO / "recherches"
KURO = REPO.parent / "kuro-rules"
KURO_RULES = KURO / "rules"
OUT = REPO / "RESEARCH_TREE.md"

if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from zotero_sync import parse_frontmatter, parse_scalar, strip_comment  # noqa: E402

ARXIV_RE = re.compile(r"arXiv[:\s]*(\d{4}\.\d{4,5})(?:v\d+)?", re.IGNORECASE)
STATUSES = {"inbox", "read", "extracted", "testing", "validated", "adopted", "rejected", "deferred"}
TECH_STATUSES = {"idea", "testing", "adopted", "rejected", "deferred"}


def setup_console() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


# ---------------------------------------------------------------------------
# Chargement
# ---------------------------------------------------------------------------


def load_cards() -> list[dict]:
    cards = []
    for path in sorted(CARDS.glob("*.md")):
        if path.name.startswith("_"):
            continue
        data, _ = parse_frontmatter(path.read_text(encoding="utf-8"))
        if not data:
            continue
        data["id"] = data.get("id") or path.stem
        data["_path"] = path
        cards.append(data)
    return cards


def parse_research_map(text: str) -> dict[str, dict]:
    rows: dict[str, dict] = {}
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [cell.strip().strip("`") for cell in line.strip("|").split("|")]
        if len(cells) < 4 or not re.fullmatch(r"\d{3}", cells[0]):
            continue
        rows[cells[1]] = {
            "number": cells[0],
            "slug": cells[1],
            "title": cells[2],
            "status": cells[3],
        }
    return rows


def load_researches() -> dict[str, dict]:
    if not RESEARCH_MAP.exists():
        return {}
    return parse_research_map(RESEARCH_MAP.read_text(encoding="utf-8"))


def load_hypotheses(slug: str) -> dict[str, dict]:
    folder = RESEARCHES / slug / "hypotheses"
    ledger = folder / "ledger.json"
    if ledger.exists():
        try:
            payload = json.loads(ledger.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return {}
        items = payload.get("hypotheses") or {}
        if isinstance(items, dict):
            return items
        return {item.get("id", f"H{index:03d}"): item for index, item in enumerate(items, 1)}

    readme = folder / "README.md"
    if not readme.exists():
        return {}
    found: dict[str, dict] = {}
    for line in readme.read_text(encoding="utf-8").splitlines():
        match = re.match(
            r"^\s*-\s*\[[ xX]\]\s*\*\*([A-Z]?\d{3}[a-z0-9-]*)\*\*\s*[:：]\s*(.+)$",
            line,
        )
        if match:
            found[match.group(1)] = {"question": match.group(2).strip(), "status": "?"}
    return found


def parse_techniques(text: str) -> dict[str, dict]:
    techniques: dict[str, dict] = {}
    current: dict | None = None
    for raw in text.splitlines():
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("- "):
            current = {}
            stripped = stripped[2:].strip()
        elif current is None:
            continue
        if ":" not in stripped:
            continue
        key, _, value = stripped.partition(":")
        key = key.strip()
        value = strip_comment(value.strip())
        if current is not None:
            parsed = parse_scalar(value) if value != "" else {}
            current[key] = parsed
            if key == "id" and isinstance(parsed, str) and parsed:
                techniques[parsed] = current
    return techniques


def load_techniques() -> dict[str, dict]:
    if not TECHNIQUES.exists():
        return {}
    return parse_techniques(TECHNIQUES.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# Modèle
# ---------------------------------------------------------------------------


def hypothesis_index(researches: dict[str, dict]) -> dict[str, tuple[str, dict]]:
    index: dict[str, tuple[str, dict]] = {}
    for slug in researches:
        for hypothesis_id, payload in load_hypotheses(slug).items():
            index.setdefault(hypothesis_id, (slug, payload))
    return index


def linked_cards(cards: list[dict], slug: str) -> list[dict]:
    return [card for card in cards if slug in (card.get("researches") or [])]


def card_techniques(card: dict) -> list[str]:
    return list(card.get("techniques") or [])


# ---------------------------------------------------------------------------
# Rendu
# ---------------------------------------------------------------------------


def render_tree(cards: list[dict], researches: dict[str, dict], techniques: dict[str, dict], view: str) -> str:
    selected = [
        card
        for card in cards
        if view == "global" or card.get("program") in ("kuro", "both")
    ]

    slugs = {slug for card in selected for slug in (card.get("researches") or [])}
    if view == "global":
        slugs |= set(researches)

    lines = [
        "# Research Tree",
        "",
        "Généré par `scripts/research_tree.py --write`. Ne pas éditer à la main.",
        "",
        "Modèle : DAG `papier → technique → changement → éval → décision`, rendu par recherche.",
        "",
    ]

    if not slugs:
        lines.append("_Aucune recherche liée._")
        return "\n".join(lines).rstrip() + "\n"

    ordered = sorted(slugs, key=lambda slug: (researches.get(slug, {}).get("number", "999"), slug))
    for slug in ordered:
        info = researches.get(slug, {})
        number = info.get("number", "?")
        lines.append(f"## {number} — {slug}")
        lines.append("")
        if info.get("title"):
            lines.append(f"_{info['title']}_")
            lines.append("")
        if info.get("status"):
            lines.append(f"Statut : {info['status']}")
            lines.append("")

        research_cards = linked_cards(selected, slug)

        lines.append("### Papiers")
        if research_cards:
            for card in sorted(research_cards, key=lambda c: str(c.get("id", ""))):
                status = card.get("status") or "inbox"
                title = card.get("title") or card.get("citekey") or "?"
                citekey = (card.get("zotero") or {}).get("citekey") or card.get("citekey") or ""
                suffix = f" (`{citekey}`)" if citekey else ""
                used = ", ".join(card_techniques(card)) or "aucune"
                lines.append(f"- `{status}` {card['id']} — {title}{suffix}")
                lines.append(f"  - techniques : {used}")
                if card.get("hypotheses"):
                    lines.append(f"  - hypothèses : {', '.join(card['hypotheses'])}")
        else:
            lines.append("- _aucun_")
        lines.append("")

        hypotheses = load_hypotheses(slug)
        lines.append("### Hypothèses")
        if hypotheses:
            for hypothesis_id, payload in hypotheses.items():
                status = payload.get("status", "?")
                question = payload.get("question", "")
                linked = [
                    str(card.get("id"))
                    for card in research_cards
                    if hypothesis_id in (card.get("hypotheses") or [])
                ]
                lines.append(f"- `{status}` {hypothesis_id} — {question}")
                lines.append(f"  - papiers : {', '.join(linked) or 'aucun'}")
        else:
            lines.append("- _aucune_")
        lines.append("")

        registered = [
            technique
            for technique in techniques.values()
            if slug in (technique.get("researches") or [])
        ]
        cited = {
            tid
            for card in research_cards
            for tid in (card.get("techniques") or [])
        }
        known = {technique.get("id") for technique in registered}
        lines.append("### Techniques")
        if registered or cited:
            for technique in registered:
                status = technique.get("status", "?")
                name = technique.get("name", technique.get("id", "?"))
                source = technique.get("source", "?")
                lines.append(f"- `{status}` {technique.get('id')} — {name} ← {source}")
            for missing in sorted(cited - known):
                lines.append(f"- `?` {missing} — non enregistrée dans `library/techniques.yaml`")
        else:
            lines.append("- _aucune_")
        lines.append("")

        changes: dict[str, set[str]] = {}
        for card in research_cards:
            for change in card.get("changes") or []:
                changes.setdefault(change, set()).add(str(card.get("id")))
        for technique in registered:
            for change in technique.get("changes") or []:
                changes.setdefault(change, set()).add(str(technique.get("id")))
        lines.append("### Changements")
        if changes:
            for change in sorted(changes):
                sources = ", ".join(sorted(changes[change]))
                lines.append(f"- `{change}` ← {sources}")
        else:
            lines.append("- _aucun_")
        lines.append("")

    orphans = [card for card in selected if not (card.get("researches") or [])]
    if orphans:
        lines.append("## Non rattachés")
        lines.append("")
        for card in sorted(orphans, key=lambda c: str(c.get("id", ""))):
            lines.append(
                f"- `{card.get('status') or 'inbox'}` {card['id']} — "
                f"{card.get('title') or card.get('citekey') or '?'}"
            )
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


# ---------------------------------------------------------------------------
# Check
# ---------------------------------------------------------------------------


def command_check(cards: list[dict], researches: dict[str, dict], techniques: dict[str, dict]) -> int:
    errors: list[str] = []
    warnings: list[str] = []
    seen: dict[str, str] = {}
    hypotheses = hypothesis_index(researches)

    for card in cards:
        card_id = str(card["id"])
        path: Path = card["_path"]

        if card_id in seen:
            errors.append(f"{path.name}: id dupliqué {card_id} (déjà {seen[card_id]})")
        seen[card_id] = path.name

        if card_id.startswith("arxiv:"):
            expected = f"arxiv-{card_id.split(':', 1)[1]}.md"
            if path.name != expected:
                errors.append(f"{path.name}: id={card_id} → fichier attendu {expected}")

        status = card.get("status") or "inbox"
        if status not in STATUSES:
            errors.append(f"{card_id}: status inconnu {status!r}")
        if status != "inbox" and not (card.get("researches") or card.get("techniques")):
            errors.append(f"{card_id}: status={status} sans researches ni techniques")

        for slug in card.get("researches") or []:
            if slug not in researches:
                errors.append(f"{card_id}: recherche inconnue {slug!r} (absente de RESEARCH_MAP.md)")

        for hypothesis_id in card.get("hypotheses") or []:
            if hypothesis_id not in hypotheses:
                errors.append(f"{card_id}: hypothèse inconnue {hypothesis_id!r}")

        for technique_id in card.get("techniques") or []:
            if technique_id not in techniques:
                errors.append(f"{card_id}: technique non enregistrée {technique_id!r}")

        for change in card.get("changes") or []:
            if not (KURO / change).exists() and not (REPO / change).exists():
                errors.append(f"{card_id}: changement introuvable {change!r}")

    for technique_id, technique in techniques.items():
        status = technique.get("status", "")
        if status and status not in TECH_STATUSES:
            errors.append(f"{technique_id}: status technique inconnu {status!r}")
        source = technique.get("source")
        if source and source not in seen:
            errors.append(f"{technique_id}: source {source!r} n'a pas de fiche")
        for slug in technique.get("researches") or []:
            if slug not in researches:
                errors.append(f"{technique_id}: recherche inconnue {slug!r}")
        for hypothesis_id in technique.get("hypotheses") or []:
            if hypothesis_id not in hypotheses:
                errors.append(f"{technique_id}: hypothèse inconnue {hypothesis_id!r}")
        for change in technique.get("changes") or []:
            if not (KURO / change).exists() and not (REPO / change).exists():
                errors.append(f"{technique_id}: changement introuvable {change!r}")
        used = any(technique_id in (card.get("techniques") or []) for card in cards)
        if not used:
            warnings.append(f"{technique_id}: technique enregistrée mais citée par aucune fiche")

    citations: dict[str, set[str]] = {}
    if KURO_RULES.exists():
        for rule_file in sorted(KURO_RULES.glob("*.md")):
            text = rule_file.read_text(encoding="utf-8", errors="replace")
            for match in ARXIV_RE.finditer(text):
                citations.setdefault(f"arxiv:{match.group(1)}", set()).add(rule_file.name)
    else:
        warnings.append(f"kuro-rules introuvable ({KURO}) — check des arXiv cités ignoré")

    for arxiv_id, rule_files in sorted(citations.items()):
        card = next((c for c in cards if c["id"] == arxiv_id), None)
        if card is None:
            errors.append(
                f"{arxiv_id}: cité dans {', '.join(sorted(rule_files))} mais aucune fiche "
                f"library/cards/arxiv-{arxiv_id.split(':', 1)[1]}.md"
            )
        elif (card.get("status") or "inbox") == "inbox":
            warnings.append(
                f"{arxiv_id}: cité dans {', '.join(sorted(rule_files))} mais status=inbox "
                "(fiche non lue)"
            )

    for warning in warnings:
        print(f"WARN  {warning}")
    for error in errors:
        print(f"ERROR {error}", file=sys.stderr)

    if errors:
        print(f"{len(errors)} erreur(s), {len(warnings)} avertissement(s).", file=sys.stderr)
        return 1
    print(f"OK — {len(cards)} fiche(s), {len(techniques)} technique(s), {len(citations)} arXiv cité(s).")
    return 0


# ---------------------------------------------------------------------------
# Self-test
# ---------------------------------------------------------------------------


def self_test() -> int:
    sample_map = """
| N | Slug | Titre | Statut | Dossier | Papiers |
|---|---|---|---|---|---|
| 001 | memoire-araignee | Mémoire | active | `recherches/001-memoire-araignee/` | draft |
| 005 | kuro-harness | Kuro | active | `x` | aucun |
"""
    rows = parse_research_map(sample_map)
    assert rows["memoire-araignee"]["number"] == "001"
    assert rows["kuro-harness"]["status"] == "active"

    sample_techniques = """
version: 1
techniques:
  - id: T001-frozen-evaluator
    name: Évaluateur figé
    source: arxiv:2610.26770
    researches: [005-kuro-harness]
    changes: [rules/a.md, evals/b.py]
    status: adopted
  - id: T002-pareto
    name: Pareto
    status: testing
"""
    registry = parse_techniques(sample_techniques)
    assert registry["T001-frozen-evaluator"]["source"] == "arxiv:2610.26770"
    assert registry["T001-frozen-evaluator"]["researches"] == ["005-kuro-harness"]
    assert registry["T002-pareto"]["status"] == "testing"

    found = {f"arxiv:{m.group(1)}" for m in ARXIV_RE.finditer("cf. arXiv:2610.26770 et (arXiv:2610.29458)")}
    assert found == {"arxiv:2610.26770", "arxiv:2610.29458"}

    tree = render_tree(
        [
            {
                "id": "arxiv:2610.26770",
                "title": "HarnessPro",
                "status": "inbox",
                "researches": ["005-kuro-harness"],
                "techniques": ["T001-frozen-evaluator"],
                "hypotheses": ["K004-eval-judges"],
                "zotero": {"citekey": "harnesspro2026"},
                "_path": Path("arxiv-2610.26770.md"),
            }
        ],
        {"005-kuro-harness": {"number": "005", "title": "Kuro", "status": "active"}},
        registry,
        "kuro",
    )
    assert "## 005 — kuro-harness" in tree
    assert "HarnessPro" in tree
    assert "T001-frozen-evaluator" in tree

    print("self-test OK")
    return 0


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main() -> int:
    setup_console()
    parser = argparse.ArgumentParser(description="Arbre de recherche du labo.")
    parser.add_argument("--view", choices=("global", "kuro"), default="global")
    parser.add_argument("--write", action="store_true", help="écrit RESEARCH_TREE.md")
    parser.add_argument("--check", action="store_true", help="vérifie les liens et les arXiv cités (CI)")
    parser.add_argument("--self-test", action="store_true", help="test interne")
    args = parser.parse_args()

    if args.self_test:
        return self_test()

    cards = load_cards()
    researches = load_researches()
    techniques = load_techniques()

    if args.check:
        return command_check(cards, researches, techniques)

    tree = render_tree(cards, researches, techniques, args.view)
    if args.write:
        target = OUT if args.view == "global" else RESEARCHES / "005-kuro-harness" / "TREE.md"
        previous = target.read_text(encoding="utf-8") if target.exists() else None
        if previous == tree:
            print(f"unchanged {target.relative_to(REPO)}")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(tree, encoding="utf-8")
            print(f"updated {target.relative_to(REPO)}")
    else:
        print(tree, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Garde-fous d'Horcruxe Labs (R12/R13b/R62/R116/R127).

Lit `guardrails.toml` et vérifie :
  - le nombre de recherches et l'unicité du front ;
  - les dossiers déclarés vs les dossiers réels ;
  - les fichiers interdits suivis par git (plans, PDFs, secrets, finances) ;
  - les papiers qui n'ont pas d'artefact de preuve (`evidence.json`) ;
  - les dates de revue et les critères d'arrêt ;
  - la taille du repo.

Usage :
  python scripts/check_guardrails.py [--root .] [--strict] [--json] [--local]

Codes de sortie : 0 = OK, 1 = violation, 2 = configuration illisible.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import subprocess
import sys
import tomllib
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path
from typing import Any


VALID_STATUS = {"front", "queued", "paused", "archived"}


@dataclass(frozen=True)
class Issue:
    level: str  # "fail" | "warn"
    code: str
    message: str


def load_config(root: Path) -> dict[str, Any]:
    with (root / "guardrails.toml").open("rb") as fh:
        return tomllib.load(fh)


def research_folders(root: Path) -> list[Path]:
    base = root / "recherches"
    if not base.is_dir():
        return []
    return sorted(
        p
        for p in base.iterdir()
        if p.is_dir() and len(p.name) > 4 and p.name[:3].isdigit() and p.name[3] == "-"
    )


def git_tracked(root: Path) -> list[str]:
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z"],
            capture_output=True,
            check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return []
    return [p for p in proc.stdout.decode("utf-8", "replace").split("\0") if p]


def matches(path: str, pattern: str) -> bool:
    """Glob adapté aux règles du labo (`**/prod/**`, `*.pdf`, `PLAN.md`)."""
    if pattern.startswith("**/") and pattern.endswith("/**"):
        needle = pattern[3:-3]
        return f"/{needle}/" in f"/{path}/"
    if pattern.endswith("/**"):
        prefix = pattern[:-2]
        return path == prefix[:-1] or path.startswith(prefix)
    if "/" not in pattern:
        return fnmatch.fnmatch(Path(path).name, pattern)
    return fnmatch.fnmatch(path, pattern)


def _parse_date(value: Any, code: str, issues: list[Issue]) -> date | None:
    if not value:
        issues.append(Issue("fail", code, "date manquante"))
        return None
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        issues.append(Issue("fail", code, f"date invalide : {value}"))
        return None


def check_config(cfg: dict[str, Any]) -> list[Issue]:
    issues: list[Issue] = []
    if cfg.get("version") != 1:
        issues.append(Issue("fail", "config.version", "version absente ou != 1"))
    if not isinstance(cfg.get("scope"), dict):
        issues.append(Issue("fail", "config.scope", "section [scope] manquante"))
    if not isinstance(cfg.get("paths"), dict):
        issues.append(Issue("fail", "config.paths", "section [paths] manquante"))
    research = cfg.get("research")
    if not isinstance(research, list) or not research:
        issues.append(Issue("fail", "config.research", "aucune [[research]] déclarée"))
    return issues


def check_research(
    root: Path, cfg: dict[str, Any], today: date | None = None
) -> list[Issue]:
    today = today or date.today()
    issues: list[Issue] = []
    folders = research_folders(root)
    scope = cfg.get("scope", {})
    max_research = int(scope.get("max_research", 5))
    max_fronts = int(scope.get("max_active_fronts", 1))

    if len(folders) > max_research:
        issues.append(
            Issue(
                "fail",
                "scope.max_research",
                f"{len(folders)} dossiers de recherche (max {max_research})",
            )
        )

    entries = cfg.get("research", []) or []
    ids = [str(e.get("id", "")) for e in entries]
    if len(ids) != len(set(ids)):
        issues.append(Issue("fail", "research.duplicate_id", "ids dupliqués"))
    slugs = [str(e.get("slug", "")) for e in entries]
    if len(slugs) != len(set(slugs)):
        issues.append(Issue("fail", "research.duplicate_slug", "slugs dupliqués"))

    for entry in entries:
        status = entry.get("status")
        if status not in VALID_STATUS:
            issues.append(
                Issue(
                    "fail",
                    "research.status",
                    f"{entry.get('id')} : statut inconnu {status!r}",
                )
            )

    fronts = [e for e in entries if e.get("status") == "front"]
    if len(fronts) > max_fronts:
        issues.append(
            Issue(
                "fail",
                "scope.max_active_fronts",
                f"{len(fronts)} fronts actifs (max {max_fronts})",
            )
        )

    folder_by_id = {p.name.split("-", 1)[0]: p for p in folders}
    entry_ids = {str(e.get("id")) for e in entries}
    for fid, folder in folder_by_id.items():
        if fid not in entry_ids:
            issues.append(
                Issue(
                    "fail",
                    "research.unregistered",
                    f"{folder.name} n'a pas d'entrée dans guardrails.toml",
                )
            )

    for entry in entries:
        eid = str(entry.get("id"))
        folder = folder_by_id.get(eid)
        if folder is None:
            issues.append(
                Issue(
                    "fail",
                    "research.missing_folder",
                    f"{eid} n'a pas de dossier recherches/{eid}-...",
                )
            )
            continue
        expected = f"{eid}-{entry.get('slug')}"
        if folder.name != expected:
            issues.append(
                Issue(
                    "fail",
                    "research.slug_mismatch",
                    f"{folder.name} != {expected}",
                )
            )

        status = entry.get("status")
        if status == "front":
            if not str(entry.get("next_step", "")).strip():
                issues.append(
                    Issue("fail", "research.next_step", f"{eid} : next_step manquant")
                )
            if not str(entry.get("kill_if", "")).strip():
                issues.append(
                    Issue("fail", "research.kill_if", f"{eid} : kill_if manquant")
                )
            kill_by = _parse_date(entry.get("kill_by"), "research.kill_by", issues)
            if kill_by and today > kill_by:
                issues.append(
                    Issue(
                        "fail",
                        "research.kill_by",
                        f"{eid} : critère d'arrêt dépassé ({kill_by})",
                    )
                )
            review = _parse_date(
                entry.get("next_review"), "research.next_review", issues
            )
            if review and review < today:
                issues.append(
                    Issue(
                        "warn",
                        "research.next_review",
                        f"{eid} : revue en retard ({review})",
                    )
                )
        elif status == "queued":
            if not str(entry.get("next_step", "")).strip():
                issues.append(
                    Issue("fail", "research.next_step", f"{eid} : next_step manquant")
                )
            review = _parse_date(entry.get("review_by"), "research.review_by", issues)
            if review and review < today:
                issues.append(
                    Issue(
                        "warn",
                        "research.review_by",
                        f"{eid} : revue en retard ({review})",
                    )
                )
        elif status == "paused":
            if not str(entry.get("reason", "")).strip():
                issues.append(
                    Issue("fail", "research.reason", f"{eid} : reason manquante")
                )

    return issues


def check_paths(
    root: Path, cfg: dict[str, Any], tracked: list[str], local: bool = False
) -> list[Issue]:
    issues: list[Issue] = []
    paths_cfg = cfg.get("paths", {})
    patterns = paths_cfg.get("forbidden_tracked", []) or []
    for path in tracked:
        for pattern in patterns:
            if matches(path, pattern):
                issues.append(
                    Issue(
                        "fail",
                        "paths.forbidden_tracked",
                        f"{path} (motif {pattern})",
                    )
                )
                break

    required = list(paths_cfg.get("required_public", []) or [])
    if local:
        required += list(paths_cfg.get("required_local", []) or [])
    for name in required:
        if not (root / name).exists():
            issues.append(
                Issue("fail", "paths.required", f"fichier manquant : {name}")
            )
    return issues


def check_papers(root: Path) -> list[Issue]:
    issues: list[Issue] = []
    base = root / "recherches"
    if not base.is_dir():
        return issues

    for paper in sorted(base.glob("*/papers/draft-*")):
        if not paper.is_dir():
            continue
        has_paper = (paper / "paper.md").exists() or any(paper.glob("v[0-9]*"))
        if not has_paper:
            continue  # outline seulement : pas encore de papier

        evidence = paper / "evidence.json"
        if not evidence.exists():
            issues.append(
                Issue(
                    "fail",
                    "papers.evidence",
                    f"{paper.relative_to(root)} : evidence.json manquant",
                )
            )
            continue

        try:
            data = json.loads(evidence.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            issues.append(
                Issue(
                    "fail",
                    "papers.evidence",
                    f"{paper.relative_to(root)} : JSON invalide ({exc})",
                )
            )
            continue

        artifacts = data.get("artifacts") if isinstance(data, dict) else None
        if not isinstance(artifacts, list) or not artifacts:
            issues.append(
                Issue(
                    "fail",
                    "papers.evidence",
                    f"{paper.relative_to(root)} : aucun artefact listé",
                )
            )
            continue

        for rel in artifacts:
            target = (paper / str(rel)).resolve()
            if not target.exists():
                issues.append(
                    Issue(
                        "fail",
                        "papers.evidence",
                        f"{paper.relative_to(root)} : artefact manquant : {rel}",
                    )
                )
    return issues


def check_size(
    root: Path, cfg: dict[str, Any], tracked: list[str]
) -> list[Issue]:
    max_mb = float(cfg.get("scope", {}).get("max_repo_mb", 10))
    total = 0
    for rel in tracked:
        try:
            total += (root / rel).stat().st_size
        except OSError:
            continue
    if total > max_mb * 1024 * 1024:
        return [
            Issue(
                "fail",
                "scope.max_repo_mb",
                f"{total / 1024 / 1024:.1f} MB (max {max_mb} MB)",
            )
        ]
    return []


def run_checks(
    root: Path, local: bool = False, today: date | None = None
) -> list[Issue]:
    cfg = load_config(root)
    issues: list[Issue] = []
    issues += check_config(cfg)
    issues += check_research(root, cfg, today=today)
    tracked = git_tracked(root)
    issues += check_paths(root, cfg, tracked, local=local)
    issues += check_papers(root)
    issues += check_size(root, cfg, tracked)
    return issues


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Garde-fous Horcruxe Labs")
    parser.add_argument("--root", default=".")
    parser.add_argument("--strict", action="store_true", help="les warns échouent")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--local", action="store_true", help="exige les fichiers locaux")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    try:
        issues = run_checks(root, local=args.local)
    except FileNotFoundError:
        print("[FAIL] config: guardrails.toml introuvable", file=sys.stderr)
        return 2
    except tomllib.TOMLDecodeError as exc:
        print(f"[FAIL] config: TOML invalide ({exc})", file=sys.stderr)
        return 2

    fails = [
        i for i in issues if i.level == "fail" or (args.strict and i.level == "warn")
    ]
    if args.json:
        print(
            json.dumps(
                {"ok": not fails, "issues": [asdict(i) for i in issues]},
                indent=2,
                ensure_ascii=False,
            )
        )
    else:
        for issue in issues:
            print(f"[{issue.level.upper()}] {issue.code}: {issue.message}")
        print(
            f"{'OK' if not fails else 'ECHEC'} : "
            f"{len(fails)} fail, {len(issues) - len(fails)} warn"
        )
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())

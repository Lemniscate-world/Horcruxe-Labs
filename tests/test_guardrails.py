from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_guardrails as g  # noqa: E402

TODAY = date(2026, 12, 7)


def write_lab(
    root: Path,
    count: int = 1,
    fronts: int = 1,
    max_research: int = 5,
    kill_by: str = "2099-01-01",
) -> None:
    lines = [
        "version = 1",
        "[scope]",
        f"max_research = {max_research}",
        "max_active_fronts = 1",
        "max_repo_mb = 10",
        "[paths]",
        'forbidden_tracked = ["PLAN.md", "*.pdf"]',
        "required_public = []",
        "required_local = []",
    ]
    for i in range(count):
        status = "front" if i < fronts else "queued"
        lines += [
            "[[research]]",
            f'id = "{i + 1:03d}"',
            f'slug = "r{i + 1}"',
            f'title = "R{i + 1}"',
            f'status = "{status}"',
            'question = "q"',
            'next_step = "next"',
            'next_review = "2099-01-01"',
            f'kill_by = "{kill_by}"',
            'kill_if = "stop"',
            'review_by = "2099-01-01"',
            'reason = "wait"',
        ]
        (root / "recherches" / f"{i + 1:03d}-r{i + 1}").mkdir(
            parents=True, exist_ok=True
        )
    (root / "guardrails.toml").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


def fails(issues: list[g.Issue]) -> list[g.Issue]:
    return [i for i in issues if i.level == "fail"]


def test_valid_lab_passes(tmp_path: Path) -> None:
    write_lab(tmp_path)
    assert not fails(g.run_checks(tmp_path, today=TODAY))


def test_too_many_research(tmp_path: Path) -> None:
    write_lab(tmp_path, count=6, max_research=5)
    issues = g.run_checks(tmp_path, today=TODAY)
    assert any(i.code == "scope.max_research" for i in issues)


def test_two_fronts(tmp_path: Path) -> None:
    write_lab(tmp_path, count=2, fronts=2)
    issues = g.run_checks(tmp_path, today=TODAY)
    assert any(i.code == "scope.max_active_fronts" for i in issues)


def test_forbidden_tracked_plan(tmp_path: Path) -> None:
    write_lab(tmp_path)
    issues = g.check_paths(tmp_path, g.load_config(tmp_path), ["PLAN.md"])
    assert any(i.code == "paths.forbidden_tracked" for i in issues)


def test_forbidden_tracked_pdf(tmp_path: Path) -> None:
    write_lab(tmp_path)
    issues = g.check_paths(
        tmp_path, g.load_config(tmp_path), ["library/pdf/paper.pdf"]
    )
    assert any(i.code == "paths.forbidden_tracked" for i in issues)


def test_paper_without_evidence(tmp_path: Path) -> None:
    write_lab(tmp_path)
    paper = tmp_path / "recherches" / "001-r1" / "papers" / "draft-x"
    paper.mkdir(parents=True)
    (paper / "paper.md").write_text("x", encoding="utf-8")
    issues = g.check_papers(tmp_path)
    assert any(i.code == "papers.evidence" for i in issues)


def test_paper_with_evidence(tmp_path: Path) -> None:
    write_lab(tmp_path)
    paper = tmp_path / "recherches" / "001-r1" / "papers" / "draft-x"
    paper.mkdir(parents=True)
    (paper / "paper.md").write_text("x", encoding="utf-8")
    (paper / "bench.json").write_text("{}", encoding="utf-8")
    (paper / "evidence.json").write_text(
        json.dumps({"artifacts": ["bench.json"]}), encoding="utf-8"
    )
    assert not fails(g.check_papers(tmp_path))


def test_missing_artifact(tmp_path: Path) -> None:
    write_lab(tmp_path)
    paper = tmp_path / "recherches" / "001-r1" / "papers" / "draft-x"
    paper.mkdir(parents=True)
    (paper / "paper.md").write_text("x", encoding="utf-8")
    (paper / "evidence.json").write_text(
        json.dumps({"artifacts": ["missing.json"]}), encoding="utf-8"
    )
    issues = g.check_papers(tmp_path)
    assert any(i.code == "papers.evidence" for i in issues)


def test_overdue_kill(tmp_path: Path) -> None:
    write_lab(tmp_path, kill_by="2020-01-01")
    issues = g.run_checks(tmp_path, today=TODAY)
    assert any(i.code == "research.kill_by" for i in issues)


def test_unregistered_folder(tmp_path: Path) -> None:
    write_lab(tmp_path)
    (tmp_path / "recherches" / "002-extra").mkdir()
    issues = g.run_checks(tmp_path, today=TODAY)
    assert any(i.code == "research.unregistered" for i in issues)


def test_missing_folder(tmp_path: Path) -> None:
    write_lab(tmp_path)
    cfg_path = tmp_path / "guardrails.toml"
    cfg_path.write_text(
        cfg_path.read_text(encoding="utf-8")
        + '\n[[research]]\nid = "099"\nslug = "ghost"\ntitle = "Ghost"\n'
        'status = "paused"\nreason = "test"\n',
        encoding="utf-8",
    )
    issues = g.run_checks(tmp_path, today=TODAY)
    assert any(i.code == "research.missing_folder" for i in issues)

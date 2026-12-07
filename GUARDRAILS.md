# Garde-fous — Horcruxe Labs

`PLAN.md` dit **quoi faire**. `guardrails.toml` dit ce qui est **interdit** et
ce qui doit être **prouvé**. Le second est exécutable : `scripts/check_guardrails.py`
le vérifie, et le CI échoue si une règle `fail` casse.

## Pourquoi

Le labo a dérivé : les 7 « toiles » ont été traitées comme 7 sujets, le papier
s'est centré sur le cache au lieu de la toile, et les non-objectifs sont restés
dans un fichier Markdown. Ici, les non-objectifs sont des règles machine.

## Ce qui est vérifié

| Règle | Code | Effet |
|---|---|---|
| 5 recherches maximum | `scope.max_research` | fail |
| 1 seul front actif | `scope.max_active_fronts` | fail |
| Chaque dossier a une entrée | `research.unregistered` | fail |
| Chaque entrée a un dossier | `research.missing_folder` | fail |
| Front : `next_step` + `kill_if` + `kill_by` | `research.*` | fail |
| Critère d'arrêt dépassé | `research.kill_by` | fail |
| Revue en retard | `research.next_review` | warn |
| Fichiers interdits suivis par git | `paths.forbidden_tracked` | fail |
| Papier sans `evidence.json` | `papers.evidence` | fail |
| Artefact de preuve absent | `papers.evidence` | fail |
| Repo > 10 Mo | `scope.max_repo_mb` | fail |

## Statuts

- **`front`** : l'unique recherche avec du code. Elle doit avoir un
  `next_step`, un `kill_if` et un `kill_by`.
- **`queued`** : active en notes, attend son tour. Elle doit avoir un
  `next_step` et un `review_by`.
- **`paused`** : pas de prochain pas ; `reason` obligatoire.
- **`archived`** : fermée.

## Ce qui n'est pas vérifié

Le checker ne juge pas la qualité scientifique. Il vérifie qu'un papier a
**au moins un artefact** (bench JSON, code, preuve machine) listé dans
`evidence.json`. La vérité des chiffres reste la responsabilité de l'auteur.

## Changer une règle

1. Modifier `guardrails.toml`.
2. Lancer `python scripts/check_guardrails.py --strict`.
3. Justifier le changement dans une note datée de la recherche (ou dans
   `PLAN.md` s'il est structurel).
4. Commiter le TOML et la note ensemble.

## Commandes

```bash
python scripts/check_guardrails.py
python scripts/check_guardrails.py --strict
python scripts/check_guardrails.py --json
python -m pytest tests/test_guardrails.py -q
```

## CI

`.github/workflows/research-guardrails.yml` : push, PR, lundi 6 h, manuel.
`--strict` + tests.

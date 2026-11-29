# Code — 005 Kuro Harness

Aucun code ici. Le banc est dans `../../kuro-rules/evals/` (provenance, pas de fork).

- `kuro-rules/evals/eval_rules.py` — évaluateur figé
- `kuro-rules/evals/frozen_eval.lock.json` — lock + baseline `h0`
- `kuro-rules/evals/harness_bench.py` — 3 configs orthogonales
- `kuro-rules/scripts/evolve_rules.py` — Pareto + coreset
- `kuro-rules/packs/AGENTS_{lite,medium,heavy}.md` — packs

Chaque run doit être lié par : `run_id`, `commit`, `lock_hash`, `pass_rate`, `tokens`, `configs`.

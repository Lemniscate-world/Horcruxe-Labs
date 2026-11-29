---
id: arxiv:2610.29458
citekey: harnessscaling2026
title: "Harness Scaling"
authors: []
year: 2026
venue: "arXiv"
url: "https://arxiv.org/abs/2610.29458"
program: kuro
researches: [005-kuro-harness]
hypotheses: [K003-routing-contexte]
techniques: [T004-cross-harness-oa18, T005-blackbox-configs, T006-rollout-replay]
changes:
  - rules/rule_125_harness_evolution.md
  - evals/harness_bench.py
  - evals/harness_rollout.py
zotero:
  library: user
  key: ""
  citekey: harnessscaling2026
  synced: ""
annotations: ""
pdf:
  status: missing
  url: "https://arxiv.org/pdf/2610.29458"
  local: ""
  sha256: ""
eval:
  bench: ""
  lock: ""
  baseline_h0: null
  pass_rate: null
  tokens_delta: ""
  configs: []
  run: ""
status: inbox
summary: ""
added: 2026-11-20
---
## Pourquoi cette fiche

Citée dans `rule_125_harness_evolution.md` (Harness Scaling) mais sans fiche ni item Zotero.
À lire, annoter dans Zotero, puis passer `status: read`.

## Contribution en une phrase

À compléter après lecture.

## Technique extraite

- `T004-cross-harness-oa18` — design orthogonal OA(18, 3⁵, 2) pour tester une règle sur plusieurs configs.
- `T005-blackbox-configs` — 3 harnesses externes jamais vus (`claude_code`, `gemini_cli`, `cursor`).
- `T006-rollout-replay` — rollouts de trajectoires en append-only, jugés par l'évaluateur figé.

## Ce qu'on en vole

À confirmer par lecture. La règle R125 en retient : un harness entraîné sur un seul wrapper surapprend au wrapper ; gate `harness_bench --check` (Pass@1 < 60 % = rejet) ; ≥ 3 configs orthogonales avant merge.

## Ce qui la falsifierait ici

Si le gate cross-harness ne prédit pas les échecs observés en production, la technique est à revoir. À tester via K003 et les rapports `harness_bench_report.json`.

## Notes

Créer l'item Zotero avec la citation key `harnessscaling2026`, puis renseigner `zotero.key`.

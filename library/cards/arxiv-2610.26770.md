---
id: arxiv:2610.26770
citekey: harnesspro2026
title: "HarnessPro"
authors: []
year: 2026
venue: "arXiv"
url: "https://arxiv.org/abs/2610.26770"
program: kuro
researches: [005-kuro-harness]
hypotheses: [K004-eval-judges]
techniques: [T001-frozen-evaluator, T002-pareto-selection, T003-dpp-coreset]
changes:
  - rules/rule_125_harness_evolution.md
  - evals/eval_rules.py
  - scripts/evolve_rules.py
zotero:
  library: user
  key: ""
  citekey: harnesspro2026
  synced: ""
annotations: ""
pdf:
  status: missing
  url: "https://arxiv.org/pdf/2610.26770"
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

Citée dans `rule_125_harness_evolution.md` (HarnessPro) mais sans fiche ni item Zotero.
À lire, annoter dans Zotero, puis passer `status: read`.

## Contribution en une phrase

À compléter après lecture.

## Technique extraite

- `T001-frozen-evaluator` — évaluateur figé, jamais modifié par la boucle d'évolution.
- `T002-pareto-selection` — sélection Pareto performance/coût, pas un “meilleur” unique.
- `T003-dpp-coreset` — coreset divers (DPP) pour l'analyse des règles/sessions.

## Ce qu'on en vole

À confirmer par lecture. La règle R125 en retient : évaluateur figé, plancher de perf `PR(h) >= PR(h0)`, front Pareto, menu lite/medium/heavy.

## Ce qui la falsifierait ici

Un judge LLM seul qui retrouve ≥ 90 % des échecs de l'évaluateur exécutable rendrait l'évaluateur figé moins nécessaire. À tester via K004.

## Notes

Créer l'item Zotero avec la citation key `harnesspro2026`, puis renseigner `zotero.key`.

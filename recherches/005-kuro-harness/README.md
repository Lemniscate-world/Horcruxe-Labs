# 005 — Kuro Harness

## Question programme

Quelles techniques issues de la littérature améliorent le harness Kuro — pass rate, coût en tokens, généralisation cross-harness — sans régression ?

## Frontière

- **Ici (Horcruxe Labs)** : registre, fiches papiers, techniques, hypothèses, synthèses, décisions.
- **kuro-rules** : le banc. `evals/eval_rules.py` (évaluateur figé), `evals/harness_bench.py` (3 configs), `scripts/evolve_rules.py` (Pareto), `packs/`.
- **Aucun fork** de kuro-rules ici. Les runs sont liés par ID, commit et rapport.
- **Papiers externes** : `library/cards/`, pas dans ce dossier.

## Pourquoi 005

Le labo 001-004 produit des recherches scientifiques. Kuro est le harness qui conditionne toutes les sessions : il mérite une recherche à part entière, avec un bench falsifiable (R125) et des techniques réutilisables.

## Hypothèses

Voir `hypotheses/README.md` et `hypotheses/ledger.json` (K001-K005).

## Statut

T0 — cadre posé. Aucune expérience avant :

1. `python evals/eval_rules.py` (exit 0)
2. `python evals/harness_bench.py --check` (gate 3 configs)

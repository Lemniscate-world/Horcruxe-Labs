# Baselines — 002

Pas de bench numérique v1. Baseline = dérivations standard (manuels) + contre-exemples classiques. Runs futurs dans `runs/` avec protocole daté.

## T5 — Matrice de validité (protocole)

Pas un bench de latence : un bench de **règles**.

- Lignes : 5 dérivations canoniques + 8 contre-exemples.
- Colonnes : NSA hyperréelle, NSA axiomatique (SPOT/SCOT), SDG, Fermat reals.
- Chaque cellule : `oui` / `non` / `unknown` + source (papier, théorème, ou preuve courte).
- Aucune cellule inventée : `unknown` est une réponse valide.
- Sortie : `benchmarks/rule-matrix.md` ; si un fragment s'exécute, JSON dans `runs/` avec seed et version.

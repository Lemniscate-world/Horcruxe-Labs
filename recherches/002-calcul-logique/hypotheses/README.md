# Hypothèses — 002

Ledger : `hypotheses/ledger.json` (créé 2026-11-29 via `common/hypothesis_engine.py`).

- **H001-fermat-derivations** : un fragment nilpotent classique (style Fermat reals) dérive-t-il les 5 dérivées canoniques sans epsilon-delta ? Métrique : 5/5 dérivations correctes.
- **H002-contre-exemples** : les 8 contre-exemples fondateurs sont-ils indépendants sur l'axiomatique minimale ? Métrique : 8/8 indépendants, preuve machine.
- **H003-lean** : le fragment Fermat reals se mécanise-t-il en Lean 4 sans axiome ajouté ? Métrique : 0 `sorry`, 0 axiome custom, 5 dérivations + 8 contre-exemples compilent.

Commandes (noter l'ordre : `--recherche` avant la sous-commande) :

```bash
python common/hypothesis_engine.py --recherche 002-calcul-logique add --id H00X --question "..." --metric "..."
python common/hypothesis_engine.py --recherche 002-calcul-logique run --id H00X --bench "..." --result "..."
python common/hypothesis_engine.py --recherche 002-calcul-logique decide --id H00X --decision merge
```

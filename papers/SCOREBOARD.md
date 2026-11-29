# Scoreboard LABO — toutes recherches, par chiffres

## 001-memoire-araignee
- `draft-001-spider-hot-cache/bench-v2.json` N=2000 : {'n': 2000, 'seed': 42, 'sqlite_limit50': {'mean': 0.124, 'p50': 0.08}, 'cache_fair50': {'mean': 0.093, 'p50': 0.075}, 'cache_fullscan': {'mean': 2.106, 'p50': 1.697}, 'parity_fair': '60/60'}

| Hypothèse | Question | Statut | Runs |
|---|---|---|---|
| H001-math-notation | Notation math reduit tokens sans perdre rappel ? | a-tester | 0 |
| H003-graph-weaver | Graphe cross-domain ameliore rappel ? | merge (2/2 DUR vs 0/2 BM25) | 2 |
| H004-structures | Triples types + composition graphe battent texte seul en rappel cross-domain ? | a-tester | 0 |

_Mis à jour par scripts/scoreboard.py. Pas de rang sans JSON._
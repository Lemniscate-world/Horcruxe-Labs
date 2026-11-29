# Hypothèses — 004 Codebase As Math

Format : 1 hypothèse = 1 ligne falsifiable (métrique + seuil + terrain).

- [ ] H001-codebase-espace : Un codebase Python se modélise comme graphe typé (noeuds=déclarations, arêtes=CALLS/DATA_FLOWS) extrait via codebase-memory ; l'extraction couvre >90% des fonctions de `recherches/004` sans doublon. Terrain : Horcruxe Labs. Falsifié si couverture <90% ou >10% faux positifs manuels.
- [ ] H002-invariant-refactor : Il existe un invariant (ex: nombre d'arêtes inter-modules / fan-in médian) conservé à ±10% par un rename/move pur. Falsifié si aucun invariant stable sur 3 refactors rejoués.
- [ ] H003-metrique-borne : `transitive_loop_depth >= 3 OU linear_scan_in_loop >= 1` borne le coût pire-cas mesuré au bench (corrélation rang >0.7 sur 20 fonctions). Falsifié si corrélation <0.5.
- [ ] H004-code-preuve : 5 fonctions de `common/` s'expriment comme propositions typées avec pré/post-conditions vérifiables par harness (pas forcément Lean). Falsifié si >2/5 inexprimables sans changer le code.
- [ ] H005-unification : fan-in + complexité cognitive prédit la densité de bugs (commits fix) avec AUC >0.65 sur l'historique Horcruxe Labs. Falsifié si AUC ≤0.55. C'est l'énoncé qui ferait le papier.

Règle : 1 hypothèse = 1 worktree orx plus tard. Aucune expérience avant T4.

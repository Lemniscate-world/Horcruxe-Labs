# Hypothèses — 005 Kuro Harness

Format : 1 hypothèse = 1 ligne falsifiable (métrique + seuil + terrain).
IDs `K00X` pour ne pas collisionner avec les `H00X` du labo.

- [ ] **K001-compression-regles** : compresser les règles (retirer le redondant, raccourcir les exemples) réduit les tokens injectés d'au moins 15 % sans baisser le pass rate sous `h0`. Falsifié si `pass_rate < h0` ou si les tokens ne baissent pas de 15 %.
- [ ] **K002-memoire-retrieval** : un retrieval hybride (BM25 + vecteurs + graphe) retrouve les règles/faits pertinents mieux que le pack complet, à pass rate égal. Falsifié si `rappel@k < baseline` ou `pass_rate < h0`.
- [ ] **K003-routing-contexte** : router les règles par type de tâche (lite/medium/heavy) bat le pack uniforme sur le front perf/coût. Falsifié si aucun point non-dominé.
- [ ] **K004-eval-judges** : un judge LLM seul rate ≥ 30 % des échecs détectés par l'évaluateur exécutable. Falsifié si le judge retrouve ≥ 90 % des échecs.
- [ ] **K005-tool-orchestration** : une politique d'outils explicite (allowlist + fallback) réduit les appels inutiles sans baisser le pass rate. Falsifié si `pass_rate < h0` ou si aucune réduction mesurable.

Règle : aucune hypothèse ne passe `validated` sans run, `lock_hash`, baseline `h0` et 3 configs.

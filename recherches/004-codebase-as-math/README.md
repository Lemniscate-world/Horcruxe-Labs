# 004 — Codebase As Math / Code As Math

Question : peut-on fonder une théorie unifiée où (1) un codebase est un objet mathématique mesurable et (2) le code est une notation mathématique exécutable — avec définitions, invariants et exemples vérifiables ?

Hypothèse : un codebase se modélise comme graphe typé de dépendances (statements + edges CALLS/DATA_FLOWS) muni d'invariants (complexité, couplage, blast radius) ; chaque fonction est simultanément une proposition typée (Curry-Howard) ; l'union des deux vues donne un espace falsifiable où une métrique prédit un comportement (ex: transitive_loop_depth → coût, fan-in → risque de régression).

## État (2026-09-22, création)

- Source : demande directe — pas d'import Epingle, pas de repo prod.
- Part de zéro théorique (choix utilisateur) : pas de code solution avant synthèse T4 (R81).
- Base empirique disponible mais non exploitée en T1-T4 : `codebase-memory` graph local (CALLS, DATA_FLOWS, complexité cyclomatique/cognitive) servira de terrain de mesure en T5-T6.

## Ce qu'on fait ici (et pas ailleurs)

1. Terminology scan R81 (fait le 2026-09-22) : variantes "code as mathematics formal methods, Curry-Howard correspondence, mining software repositories graph, program semantics category theory" → `notes/2026-09-22-terminologie.md`.
2. Landmarks T2 : Curry-Howard (Howard 1980 / Wadler 2015), MSR fondateurs, TheoremGraph/LeanGraph comme pont informel→formel.
3. Frontier 2022-2026 T3 : Vero (repo-level verified synthesis, 43 repos Lean), TheoremGraph (11.7M théorèmes, 388k noeuds Lean), Specula (TLA+ agentique, 249 bugs), Typed CoT (Curry-Howard pour LLM reasoning).
4. Synthèse `notes/synthese.md` + décision GO/PIVOT/ARCHIVE (T4). Pas de T5 avant T4.
5. Si GO : axiomatique minimale + 5 exemples mesurés sur Horcruxe Labs lui-même + contre-exemples. Bench fair via `common/bench_harness.py`.
6. Papier seulement si angle nouveau (R81) : `papers/draft-004-codebase-as-math/`.

Voir `ROADMAP.md` et `notes/00-vision.md`.

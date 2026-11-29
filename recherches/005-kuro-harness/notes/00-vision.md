# 00 — Vision

Kuro n'est pas un produit comme les autres : c'est le harness qui fait tourner les autres. Une amélioration de règle se paie en tokens sur chaque session ; une mauvaise règle se paie en régressions silencieuses.

La littérature sur les harness agents (context engineering, routing, mémoire, évaluation) est dense et souvent contradictoire. Le rôle de 005 est de transformer ces papiers en **techniques testables** :

- une technique a un nom, des entrées/sorties et des hypothèses ;
- elle est testée par l'évaluateur figé, pas par un judge LLM ;
- elle n'est adoptée que si elle tient le front de Pareto perf/coût sur 3 configs.

Le labo ne modifie pas kuro-rules directement. Il produit des candidats, des mesures et des décisions ; kuro-rules garde le banc et le code.

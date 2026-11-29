# 00-vision — 004 Codebase As Math

## Pourquoi ce labo et pas un repo prod

Recherche pure, publiable, isolée du code prod (Epingle Laboratoire, R105).
Aucune promesse produit. Si ça échoue, on archive avec la leçon.
Terrain de mesure dogfoodé : Horcruxe Labs lui-même, sans polluer les autres recherches.

## Question centrale

Un codebase est-il un objet mathématique à part entière — muni de définitions,
d'invariants et de théorèmes — et le code est-il simultanément une écriture
mathématique exécutable, de sorte que les deux vues s'unifient en une seule théorie ?

Formulation courte : **Codebase As Math (structure) + Code As Math (notation) = une théorie.**

## Les deux faces (choix utilisateur : théorie unifiée)

1. **Codebase As Math (structure)** : le repo est un graphe typé
   (déclarations = noeuds, CALLS/DATA_FLOWS = arêtes) avec métriques
   (complexité, fan-in/fan-out, transitive_loop_depth, blast radius).
   On cherche des invariants : ce qui se conserve par refactor, ce qui prédit le risque.

2. **Code As Math (notation)** : chaque fonction typée est une proposition,
   chaque exécution est une preuve (Curry-Howard). On cherche des équivalences
   formelles code <-> formules vérifiables mécaniquement (Lean/Coq ou harness léger).

3. **Unification** : le graphe (1) est l'espace où vivent les preuves (2).
   Une métrique de (1) doit borner un comportement de (2), sinon la théorie est vide.

## Non-objectifs (v1)

- Réécrire la sémantique des langages ou la théorie des catégories. On emprunte, on n'invente pas.
- Outil universel multi-langage. On vise 1 langage, 1 repo (Horcruxe Labs / Python), 5 exemples.
- Débat philosophique sans formalisme. Toute claim → définition + exemple mesuré + contre-exemple.

## Premier test de fécondité (T4)

Si après synthèse on ne peut nommer ni un énoncé précis (ex: "fan-in > N implique
probabilité de régression > p sur ce repo") ni un contre-exemple qui le falsifierait,
on archive ou on pivote vers un seul des deux axes.

## Succès visé (choix utilisateur : papier formalisation)

Draft papier avec : définitions minimales, 2-3 invariants énoncés comme théorèmes,
5 exemples vérifiables sur Horcruxe Labs, limites explicites. Pas de papier sans écart nouveau (R81).

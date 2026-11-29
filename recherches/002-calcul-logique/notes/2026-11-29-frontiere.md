# T3 — Frontière 2022-2026 (R81) — 2026-11-29

But : ce qui a bougé récemment, ce qui est déjà mécanisé, ce qui reste ouvert. Les arXiv IDs sont vérifiés via l'API arXiv le 2026-11-29.

## 1. Mécanisation : la vague Lean

| Référence | Date | Résultat | Caveat |
|---|---|---|---|
| Riccardo Brasca & Gabriella Clemente, *Synthetic Differential Geometry in Lean*, arXiv:2603.17457 (v3 2026-10-19) | 2026-03 | Axiome de Kock–Lawvere, dérivée synthétique, règle de Leibniz, chaîne, puissances, dérivées partielles, **théorème de Taylor** multivarié autour d'un voisinage infinitésimal. « Most of our proofs are in fact new. » | Preprint ; code `riccardobrasca/SDG` actif (2026-11-20). Logique constructive assumée. |
| `wi11dey/nonstandard` (Lean 4) | 2024 | NSA générique en Lean 4 : `*ℝ`, `*ℚ`, `*ℕ`, opérateur `*(...)` polymorphe, tactique `transfer_principle`, **aucun axiome ajouté**. | Projet petit (0 star) ; s'appuie sur les hyperréels de mathlib. |
| `alok/lectures-on-the-hyperreals` (Lean 4) | 2026-11 | Autoformalisation complète (kernel-vérifiée, sans `sorry`, sans axiome custom) du livre de Goldblatt, chapitres 1-19. | Autoformalisation récente, non peer-reviewed ; qualité mathématique à vérifier. |
| `bollu/diffgeo` (Coq) ; `konn/sdg-agda`, `TOTBWF/agda-sgd` (Agda) | 2024-2025 | Fragments de SDG en Coq/Agda. | Projets de taille modeste, pas de comparaison uniforme. |

**Lecture** : la mécanisation de la SDG est désormais un fait (Lean 2026). La mécanisation de la NSA existe aussi (mathlib hyperréels + tactique de transfert). Le créneau « SDG en Lean » est pris ; le créneau « Fermat reals en Lean » semble libre.

## 2. Infinitésimaux effectifs : SPOT/SCOT

| Référence | Date | Résultat | Caveat |
|---|---|---|---|
| Karel Hrbacek & Mikhail Katz, *Infinitesimal analysis without the Axiom of Choice*, arXiv:2009.04980 | 2020 | Théorie SPOT, conservative sur ZF ; SCOT conservative sur ZF+ADC. Réfute l'objection « les infinitésimaux coûtent l'axiome du choix ». | Théorie axiomatique, pas de mécanisation trouvée. |
| Hrbacek & Katz, *Effective infinitesimals in R*, arXiv:2305.09672 | 2023 | Survey des fondements effectifs ; applications. | Article de synthèse, pas de nouvel objet calculatoire. |
| Hrbacek & Katz, *Peano and Osgood theorems via effective infinitesimals*, arXiv:2311.01374 | 2023 | Preuves « choiceless » de Peano et Osgood ; caractérisation des solutions par perturbations infinitésimales. | Résultats de mathématiques, pas de didactique. |

**Lecture** : c'est la réponse la plus propre à « fonder le calcul sur la logique » : une théorie conservative sur ZF, sans choix, où les infinitésimaux sont des objets du langage. Mais rien n'est mécanisé, et la présentation reste difficile pour un non-logicien.

## 3. Nilpotents classiques : Fermat reals

| Référence | Date | Résultat | Caveat |
|---|---|---|---|
| Paolo Giordano, *Fermat Reals — Nilpotent Infinitesimals and Infinite Dimensional Spaces*, arXiv:0907.1872 | 2009 | Anneau de réels étendus avec nilpotents d'ordre fini, en logique classique, sans background de logique. | Anneau avec zéro diviseurs, pas un corps ; peu repris hors de son école. |
| Giordano & Kunzinger, *Topological and algebraic structures on the ring of Fermat reals*, arXiv:1104.1492 | 2011 | Topologies, idéaux, racines d'infinitésimaux ; mention d'une implémentation informatique. | Détails techniques ; pas de formalisation proof assistant. |
| Giordano & Wu, *Calculus in the ring of Fermat reals Part I: Integral calculus*, arXiv:1503.05965 | 2015 | Calcul intégral, primitives, intégrales multiples dans le cadre des Fermat spaces. | Partie I seulement ; pas de suite trouvée. |

**Lecture** : c'est le cadre qui correspond le mieux à l'intuition de départ (« des infinitésimaux qu'on manipule sans apprendre la logique »). Mais il n'a pas été mécanisé, et sa communauté est petite. C'est à la fois un risque et un créneau.

## 4. Piste paraconsistante (à surveiller, pas à utiliser)

| Référence | Date | Résultat | Caveat |
|---|---|---|---|
| Anggha Nugraha, *A Constructive Field of Infinitesimals: Chunk and Permeate Approach*, arXiv:2607.08206 (v3 2026-07-21) | 2026 | Construit un corps totalement ordonné `R^{Z<}` avec des suites réelles et une convolution de Cauchy ; utilise la stratégie paraconsistante « Chunk and Permeate » pour isoler les contradictions ; hiérarchie de continuité `(k,n)` ; borne de calculabilité. | Préprint non peer-reviewed ; claims très forts (corps + infinitésimaux + classique/constructif) ; à vérifier avant toute citation comme base. |

**Lecture** : si c'est correct, c'est une réponse élégante au conflit « corps vs nilpotents ». Mais un préprint isolé ne remplace pas un landmark. À mettre dans la veille, pas dans les axiomes.

## 5. Didactique et histoire

| Référence | Date | Résultat | Caveat |
|---|---|---|---|
| Katz & Polev, *From Pythagoreans and Weierstrassians to true infinitesimal calculus*, arXiv:1701.05187 | 2017 | Cours comparant définitions infinitésimales et epsilon-delta ; sondage : les étudiants préfèrent les définitions infinitésimales. | Sondage local, pas un RCT. |
| Bair, Blaszczyk, Ely, Katz, Kuhlemann, *Procedures of Leibnizian infinitesimal calculus*, arXiv:2011.12628 | 2020 | Compare Leibniz à SIA et à Robinson ; défend que Robinson/SPOT rend le mieux les procédures leibniziennes. | Débat d'historiens ; pas de résultat calculatoire. |
| Glivický, *Metaphors in teaching infinity*, arXiv:1812.06943 | 2018 | Métaphores et exemples pour enseigner l'infini, les limites et les modèles non standard. | Matériel didactique, pas d'évaluation contrôlée. |
| Fite & Bartlett, *Total and Partial Differentials as Algebraically Manipulable Entities*, arXiv:2210.07958 | 2022 | Rend les différentiels manipulables algébriquement ; simplifie l'enseignement du calcul. | Approche notationnelle, pas de mécanisation. |
| O'Connor, *An Introduction to Smooth Infinitesimal Analysis*, arXiv:0805.3307 | 2008 | Introduction pédagogique à la SIA avec nilpotents. | Vieux mais encore la meilleure porte d'entrée. |
| Ishii, *Automatic Differentiation With Higher Infinitesimals*, arXiv:2106.14153 | 2021 | Interprète l'AD en termes de `C∞`-rings et d'algèbres de Weil ; AD d'ordre supérieur. | Lien AD/calcul infinitésimal, pas fondement. |

## 6. Problèmes ouverts (au 2026-11-29)

1. **Pas de comparaison mécanisée uniforme** : les mêmes 5 dérivations ne sont pas prouvées dans les quatre cadres avec le même assistant et le même jeu de tests.
2. **Fermat reals non formalisés** : aucune trace de formalisation Lean/Coq/Isabelle trouvée. C'est le trou le plus net.
3. **SPOT/SCOT non formalisés** : théorie logique mûre, mais pas de développement machine.
4. **Pas de RCT didactique** : seulement des sondages et des manuels.
5. **Paraconsistant immature** : un préprint, pas de réplication.
6. **Newton non formalisé** : pas de système de preuve « fluxions » ; l'historiographie domine.
7. **AD d'ordre supérieur vs dual numbers** : pas de benchmark de coût/qualité sur des cas réels.

## Conséquence pour 002

La frontière n'est pas « peut-on ? » mais « lequel, pour qui, et avec quelle preuve machine ? ». Le créneau le plus net et le plus borné est :

> **Un fragment mécanisé de calcul infinitésimal nilpotent en logique classique (style Fermat reals), avec un catalogue de contre-exemples et une matrice de validité comparant NSA / SDG / Fermat / SPOT.**

C'est ce que propose `synthese.md`.

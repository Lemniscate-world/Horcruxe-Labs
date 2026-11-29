# T2 — Landmarks (R81) — 2026-11-29

But : les 2-3 papiers qui fondent le champ, plus le contexte nécessaire pour comprendre les choix. Citations OpenAlex au 2026-11-29.

## Les fondateurs

| # | Référence | Année | Apport en une phrase | Citations |
|---|---|---|---|---|
| L1 | Abraham Robinson, *Non-Standard Analysis* (North-Holland) ; préprint « Non-standard analysis », 1961 | 1966 | Crée un corps d'hyperréels `*R` contenant de vrais infinitésimaux, avec un principe de transfert : toute phrase du premier ordre vraie dans `R` reste vraie dans `*R`. | 376 (notice 1961) |
| L2 | Anders Kock, *Synthetic Differential Geometry* (CUP) | 1981 / 2006 | Développe le calcul dans un anneau `R` contenant des nilpotents `d² = 0`, via l'axiome de Kock–Lawvere : toute fonction sur `D` y est affine. Pas de limites, mais logique intuitionniste. | 225 |
| L3 | John L. Bell, *A Primer of Infinitesimal Analysis* (CUP) | 1998 / 2008 | Rend la SDG enseignable : calcul différentiel et intégral avec des nilpotents, sans epsilon-delta, dans un cadre toposique. | 169 |

## Les deux voies « sans logique » ou « sans choix »

| # | Référence | Année | Apport en une phrase | Citations |
|---|---|---|---|---|
| L4 | Edward Nelson, « Internal Set Theory: A New Approach to Nonstandard Analysis », *Bull. AMS* | 1977 | Axiomatise les infinitésimaux dans ZFC via un prédicat « standard » ; les infinitésimaux deviennent utilisables sans construire d'ultrafiltre. | 732 |
| L5 | Edward Nelson, *Radically Elementary Probability Theory* | 1987 | Montre qu'on peut faire des probabilités avec des infinitésimaux de façon « radicalement élémentaire », sans mesure abstraite lourde. | 235 |
| L6 | H. Jerome Keisler, *Elementary Calculus: An Infinitesimal Approach* | 1976 / 1986 | Manuel d'enseignement du calcul avec hyperréels : preuve que la voie infinitésimale est pédagogiquement viable. | 84 |
| L7 | Paolo Giordano, « The ring of Fermat reals » / *Fermat Reals* | 2009-2010 | Construit un anneau de réels étendus avec nilpotents d'ordre fini, **en logique classique**, sans background de logique ; les infinitésimaux ont un sens intuitif. | 31 (2010) ; 17 (préprint 2009) |

## Les jalons de mécanisation

| # | Référence | Année | Apport en une phrase | Citations |
|---|---|---|---|---|
| L8 | Jacques Fleuriot & Lawrence Paulson, « Mechanizing Nonstandard Real Analysis », *LMS J. Comput. Math.* | 2000 | Première mécanisation sérieuse de l'analyse non standard dans Isabelle/HOL ; inspire encore les implémentations Lean. | 14 |
| L9 | Karel Hrbacek & Mikhail Katz, « Infinitesimal analysis without the Axiom of Choice » ; « Effective infinitesimals in R » | 2020-2023 | Théories SPOT/SCOT, conservatives sur ZF/ZF+ADC : l'analyse infinitésimale ne demande pas plus de choix que l'analyse classique. | n/a (récent) |

## Ce que ces landmarks règlent

1. **L'existence** : les infinitésimaux ne sont pas une fiction inconsistante ; il y a au moins quatre constructions rigoureuses.
2. **La logique** : on peut choisir classique (Robinson, Nelson, Giordano) ou intuitionniste (Lawvere–Kock–Bell).
3. **Le coût** : hyperréels = ultrafiltres/choix si on construit ; SDG = logique intuitionniste ; Fermat = anneau avec zéro diviseurs ; SPOT/SCOT = langage enrichi mais conservatif sur ZF.
4. **L'enseignement** : Keisler et Bell montrent que c'est enseignable ; Katz & Polev (2017) rapportent même une préférence étudiante pour les définitions infinitésimales.

## Ce que ces landmarks ne règlent pas

- **Quel cadre est le meilleur pour qui** : aucun papier ne donne une matrice de décision unique (ingénieur, lycéen, proof assistant, probabiliste).
- **La mécanisation complète** : SDG vient d'être formalisée en Lean (2026) ; les Fermat reals n'ont pas de formalisation trouvée ; SPOT/SCOT non plus.
- **Les contre-exemples** : ils sont dispersés dans les livres, pas rassemblés comme spécification testable.
- **Newton** : aucun de ces cadres n'est littéralement le calcul des fluxions ; Newton est une motivation historique, pas une base formelle.

## Conséquence

Le champ est mûr sur l'existence et la rigueur. La contribution possible du labo n'est pas « inventer un calcul infinitésimal » — c'est déjà fait quatre fois — mais **comparer, tester et mécaniser** ces cadres sur un même jeu de dérivations et de contre-exemples. Voir `2026-11-29-frontiere.md` puis `synthese.md`.

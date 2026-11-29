# T4 — Synthèse et décision — 2026-11-29

## 1. Réponse courte

La question de départ — « peut-on fonder un calcul infinitésimal sur la logique et Newton, sans epsilon-delta ? » — est **tranchée oui** par la littérature, et ce depuis longtemps. Il existe au moins quatre fondements rigoureux, avec des compromis différents. Donc :

- **GO sur « inventer un calcul alternatif » : non.** Ce serait une reconstruction de l'existant.
- **PIVOT sur un angle précis : oui.** Comparer, tester et mécaniser ces cadres sur un même jeu de dérivations et de contre-exemples.
- **ARCHIVE : non.** On peut nommer des énoncés précis et des contre-exemples falsifiables, donc le critère d'archivage de `00-vision.md` n'est pas atteint.

## 2. Les quatre cadres, en une table

| Cadre | Infinitésimaux | Logique | Structure | Choix | Mécanisé ? | Coût d'entrée |
|---|---|---|---|---|---|---|
| **NSA hyperréelle** (Robinson 1966, Keisler 1976) | hyperréels `*R`, partie standard | classique | corps | ultrafiltre/AC si construit | oui : Isabelle (Fleuriot–Paulson), Lean (mathlib `ℝ*`) | modèle-théorie |
| **NSA axiomatique** (Nelson 1977, Hrbacek–Katz SPOT/SCOT) | prédicat « standard », transfert restreint | classique | corps | **non** : conservatif sur ZF/ZF+ADC | non trouvé | langage enrichi |
| **SDG / SIA** (Lawvere, Kock, Bell) | nilpotents `d² = 0`, axiome de Kock–Lawvere | **intuitionniste** | pas un corps au sens interne | non | oui : Lean 2026, Coq, Agda | topos / logique constructive |
| **Fermat reals** (Giordano 2009-2015) | nilpotents d'ordre fini | **classique** | anneau avec zéro diviseurs | non | **non trouvé** | algèbre non standard |

**Lecture** : il n'y a pas de gagnant unique. Chaque cadre paie un prix différent :
- NSA hyperréelle : le prix est l'ultrafiltre (ou le langage enrichi).
- SDG : le prix est la logique intuitionniste.
- Fermat : le prix est de perdre le corps (zéro diviseurs).
- SPOT/SCOT : le prix est un langage logique non standard, mais aucun choix supplémentaire.

## 3. Les 5 dérivations canoniques

Les cinq dérivations usuelles sont prouvables dans les quatre cadres, mais pas avec le même sens :

| Dérivation | NSA hyperréelle | SDG | Fermat reals | SPOT/SCOT |
|---|---|---|---|---|
| `(x²)' = 2x` | oui | oui | oui | oui |
| `(sin x)' = cos x` | oui (transfert) | oui (fonctions lisses) | oui (quasi-standard smooth) | oui |
| `(exp x)' = exp x` | oui | oui | oui | oui |
| `(fg)' = f'g + fg'` | oui | oui | oui | oui |
| `(f∘g)' = (f'∘g)·g'` | oui | oui | oui | oui |

Ce qui change, ce sont les **règles du jeu** :

| Règle | NSA hyperréelle | SDG | Fermat reals | SPOT/SCOT |
|---|---|---|---|---|
| Tiers exclu | oui | **non** | oui | oui |
| Corps (tout non nul inversible) | oui | **non** | **non** | oui |
| Ordre total compatible avec `+` et `×` | oui | non décidable | **non compatible** | oui |
| Transfert | oui (formules internes) | non | non | oui (restreint) |
| Axiome du choix | ultrafiltre | non | non | **non** |

## 4. Catalogue de contre-exemples fondateurs

C'est le cœur du PIVOT : chaque contre-exemple tue une intuition naïve. La matrice T5 dira quel cadre le gère, et à quel prix.

### C1 — `R` n'a aucun nilpotent non nul
**Claim naïf** : « on prend `d ∈ R`, `d ≠ 0`, `d² = 0` ».
**Faux** : `R` est un corps, donc intègre : `d² = 0 ⇒ d = 0`.
**Conséquence** : il faut une extension (hyperréels) ou un anneau non intègre (Fermat) ou un topos (SDG).

### C2 — Un anneau avec nilpotent n'est pas un corps
**Claim naïf** : « on ajoute `d² = 0` et on garde la division ».
**Faux** : si `d ≠ 0` et `d·u = 1`, alors `d = d²·u = 0`, contradiction. Donc `d` n'est pas inversible.
**Conséquence** : Fermat reals sont un anneau, pas un corps ; SDG renonce au corps au sens interne.

### C3 — Aucun ordre total compatible avec `+` et `×` ne contient un nilpotent non nul
**Claim naïf** : « `d` est un infinitésimal positif, donc `0 < d` ».
**Faux** : si `d > 0`, alors `d² > 0`, mais `d² = 0` ; si `d < 0`, alors `d² > 0` ; si `d = 0`, trivial. Aucun cas.
**Conséquence** : l'ordre « intuitif » des infinitésimaux ne peut pas être un ordre de corps. Fermat reals ont un ordre total, mais pas compatible avec la multiplication ; SDG n'a pas d'ordre décidable.

### C4 — `d² = 0` n'implique pas `d·e = 0`
**Claim naïf** : « tous les infinitésimaux sont d'ordre 1, donc leur produit est nul ».
**Faux** : dans SDG, `D = {d | d² = 0}` n'est pas un idéal ; `d·e` est un infinitésimal d'ordre 2, pas forcément nul. Dans Fermat reals, les ordres s'additionnent : `ord(d·e) = ord(d) + ord(e)`.
**Conséquence** : l'algèbre naïve `d·e = 0` est fausse ; il faut une théorie des ordres.

### C5 — La partie standard n'est pas un homomorphisme partout
**Claim naïf** : « `st(xy) = st(x)·st(y)` toujours ».
**Faux** : `st(ε · (1/ε)) = st(1) = 1`, mais `st(1/ε)` n'est pas défini (infini). On ne peut appliquer `st` qu'aux éléments finis.
**Conséquence** : les règles de calcul avec `st` doivent être gardées ; c'est une source classique d'erreurs.

### C6 — Le transfert ne s'applique qu'aux formules internes
**Claim naïf** : « toute propriété vraie dans `R` est vraie dans `*R` ».
**Faux** : « tout sous-ensemble borné non vide a une borne supérieure » est vrai dans `R`, mais faux pour les sous-ensembles **externes** de `*R` (par exemple l'ensemble des infinitésimaux).
**Conséquence** : il faut distinguer interne/externe ; c'est le prix de la puissance du transfert.

### C7 — SDG + « tout non nul est inversible » est incohérent
**Claim naïf** : « on peut ajouter le tiers exclu et garder les nilpotents ».
**Faux** : soit `d ∈ D`, `d ≠ 0`. L'axiome « tout non nul est inversible » donnerait `d·u = 1`, donc `d = d²·u = 0`, contradiction. Donc l'axiome force `d = 0` pour tout `d ∈ D`, i.e. `D = {0}`, ce qui contredit Kock–Lawvere (il existe des fonctions non constantes sur `D`).
**Conséquence** : SDG exige vraiment une logique intuitionniste ; on ne peut pas « classicaliser » à moindres frais.

### C8 — `|x|` n'est pas dérivable en 0
**Claim naïf** : « toute fonction continue est dérivable avec les infinitésimaux ».
**Faux** : dans NSA, `(|0+h| - |0|)/h` vaut `1` si `h > 0` et `-1` si `h < 0` ; pas de partie standard unique. Dans Fermat, `|x|` n'est pas quasi-standard smooth en 0. Dans SDG, la valeur absolue n'est pas lisse en 0.
**Conséquence** : les infinitésimaux ne suppriment pas les hypothèses de régularité ; ils les reformulent.

### C9 — `1/0` n'est pas réparé par les infinitésimaux
**Claim naïf** : « avec `ε`, on peut diviser par zéro ».
**Faux** : dans NSA, `1/ε` est infini, pas un réel ; dans Fermat, `1/d` n'est pas défini (zéro diviseur) ; dans SDG, `d` n'est pas inversible. On peut diviser par un infinitésimal **non nul**, pas par zéro.
**Conséquence** : la division par un infinitésimal est un acte contrôlé, pas une extension magique.

## 5. Décision : PIVOT

**Programme retenu** : *Un fragment mécanisé de calcul infinitésimal nilpotent en logique classique (style Fermat reals), avec catalogue de contre-exemples et matrice de validité comparant NSA / SDG / Fermat / SPOT.*

### T5 — Catalogue et matrice (2 semaines, borné)
- Écrire `notes/2026-12-XX-contre-exemples.md` : les 8 contre-exemples ci-dessus, chacun avec claim naïf, contre-exemple, cadre, source, énoncé machine-checkable.
- Écrire `benchmarks/rule-matrix.md` : 5 dérivations × 4 cadres, chaque cellule justifiée par une citation ou une preuve courte.
- **Kill criterion** : si une cellule ne peut pas être justifiée, la marquer `unknown` et réduire le périmètre. Pas de cellule inventée.

### T6 — Fragment mécanisé (4-6 semaines)
- Lean 4 (ou Coq) : anneau avec nilpotents, 5 dérivations, 8 contre-exemples comme théorèmes.
- Réutiliser mathlib ; ne pas réécrire l'analyse.
- **Kill criterion** : si les 5 dérivations ne compilent pas en 6 semaines, descendre au noyau propositionnel + 5 dérivations, ou passer en survey.

### T7 — Papier (seulement si nouveauté)
- Résultat nouveau exigé : par exemple « les 8 contre-exemples sont indépendants sur l'axiomatique minimale » ou « le fragment Fermat est conservatif sur la théorie des anneaux réels » (pas RCF : RCF exclut les nilpotents).
- Sinon : note de synthèse/enseignement, pas un papier de fondation.
- **Kill criterion** : si T5-T6 ne produisent qu'une liste de faits connus, ne pas soumettre.

## 6. Énoncés falsifiables (critère de `00-vision.md`)

| # | Énoncé | Comment le falsifier |
|---|---|---|
| E1 | Il existe une théorie classique `T` des anneaux réels avec nilpotents (sans axiome de corps) qui prouve les 5 dérivations et rejette les 8 contre-exemples. | Trouver un contre-exemple que `T` prouve, ou une dérivation que `T` ne prouve pas. |
| E2 | Le fragment Fermat est mécanisable en Lean 4 sans axiome ajouté et sans `sorry`. | La formalisation exige un axiome, ou ne compile pas. |
| E3 | La SDG en Lean (2026) ne couvre pas les Fermat reals : pas de transfert, pas de zéro diviseurs. | Un développement Lean qui implémente les deux dans le même cadre. |

**Attention** : `T` ne peut pas être conservative sur RCF. RCF prouve qu'il n'y a pas de nilpotent non nul ; ajouter `d ≠ 0, d² = 0` rend `T` incohérente avec RCF. La base visée est la théorie des anneaux réels / R-algèbres, pas RCF.

## 7. Ce que le labo ne fera pas

- Pas de reconstruction de l'analyse entière ; 5 dérivations + 8 contre-exemples suffisent.
- Pas de débat philosophique sans formalisme ; toute claim → définition + exemple.
- Pas de revendication « nouveau » sans revue bibliographique datée dans `references/`.
- Pas de dépendance à un préprint isolé (Nugraha 2026) comme axiome ; veille seulement.

## 8. Prochaine action

Écrire `notes/2026-12-06-contre-exemples.md` avec les 8 contre-exemples, puis remplir `benchmarks/rule-matrix.md`. Ensuite seulement, décider T6 (Lean/Coq) sur la base de la matrice, pas sur l'enthousiasme.

## Sources

- `notes/2026-11-29-terminologie.md`
- `notes/2026-11-29-landmarks.md`
- `notes/2026-11-29-frontiere.md`
- `references/README.md`

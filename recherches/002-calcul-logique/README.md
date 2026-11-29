# 002 — Calcul Logique

Question : peut-on fonder un calcul infinitésimal alternatif sur la logique et le calcul de Newton, sans passer par les limites epsilon-delta de Cauchy-Weierstrass ?

Hypothèse : une formalisation logique des fluxions newtoniennes (nsa-like ou synthétique) donne un système calculatoire cohérent et enseignable, avec règles de dérivation vérifiables mécaniquement.

## État (2026-09-21, import Epingle λ-Section-12 Hypatia)

- Source : `kuro-rules/Epingle_Projets.md` — `Logical Calculus 0% Recherche`.
- Pas de repo prod `~/Documents/Logical Calculus/` — volontaire : recherche pure → labo, pas de dossier prod (R105 monorepo hub).
- Part de zéro : aucune provenance russel-agent, aucun code.

## État (2026-11-29) — T1-T4 faits, PIVOT

- T1-T3 : terminology scan, landmarks, frontière → `notes/2026-11-29-terminologie.md`, `2026-11-29-landmarks.md`, `2026-11-29-frontiere.md`.
- T4 : `notes/synthese.md`. Verdict : la question « peut-on fonder un calcul sans epsilon-delta ? » est déjà résolue quatre fois (NSA hyperréelle, NSA axiomatique SPOT/SCOT, SDG, Fermat reals). Pas de GO sur une nouvelle fondation.
- PIVOT : catalogue de 8 contre-exemples + matrice 5 dérivations × 4 cadres + fragment mécanisé Fermat reals en Lean/Coq.
- Prochain : T5 (2 semaines), puis T6 seulement si la matrice tient.

## Ce qu'on fait ici (et pas ailleurs)

1. Comparer les quatre cadres sur les mêmes 5 dérivations et 8 contre-exemples.
2. Mécaniser le fragment Fermat reals (logique classique, nilpotents) — trou identifié dans la littérature.
3. Papier seulement si T5-T6 produisent un énoncé nouveau (R81) : `papers/draft-002-calcul-logique/`.

Voir `ROADMAP.md`, `notes/synthese.md` et `references/README.md`.

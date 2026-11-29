# References — 002 Calcul Logique

Format : `Auteur Année — Titre — 1 phrase apport`. Vérifié via API arXiv / OpenAlex / GitHub le 2026-11-29.

## Fondateurs

- **Robinson 1966** — *Non-Standard Analysis* (North-Holland ; préprint 1961) — hyperréels + transfert ; 376 citations OpenAlex.
- **Kock 1981/2006** — *Synthetic Differential Geometry* (CUP) — nilpotents `d²=0`, axiome de Kock–Lawvere ; 225 citations.
- **Bell 1998/2008** — *A Primer of Infinitesimal Analysis* (CUP) — SDG enseignable, calcul sans limites ; 169 citations.
- **Nelson 1977** — *Internal Set Theory: A New Approach to Nonstandard Analysis* (Bull. AMS) — NSA axiomatique dans ZFC ; 732 citations.
- **Nelson 1987** — *Radically Elementary Probability Theory* (AM-117) — probabilités infinitésimales élémentaires ; 235 citations.
- **Keisler 1976/1986** — *Elementary Calculus: An Infinitesimal Approach* — manuel d'enseignement hyperréel ; 84 citations.
- **Giordano 2009/2010** — *Fermat Reals* ; « The ring of Fermat reals » — nilpotents en logique classique, sans background de logique ; 17 / 31 citations.

## Mécanisation

- **Fleuriot & Paulson 2000** — « Mechanizing Nonstandard Real Analysis », *LMS J. Comput. Math.* 3, 140-190 — première mécanisation sérieuse en Isabelle/HOL ; 14 citations.
- **Hrbacek & Katz 2020** — « Infinitesimal analysis without the Axiom of Choice », arXiv:2009.04980 — SPOT conservative sur ZF, SCOT sur ZF+ADC.
- **Hrbacek & Katz 2023** — « Effective infinitesimals in R », arXiv:2305.09672 — survey des fondements effectifs.
- **Hrbacek & Katz 2023** — « Peano and Osgood theorems via effective infinitesimals », arXiv:2311.01374 — preuves choiceless.
- **Brasca & Clemente 2026** — « Synthetic Differential Geometry in Lean », arXiv:2603.17457 (v3 2026-10-19) — Kock–Lawvere, dérivée, Taylor multivarié en Lean/mathlib ; code `riccardobrasca/SDG`.
- **`wi11dey/nonstandard`** (2024) — NSA générique en Lean 4, tactique `transfer_principle`, aucun axiome ajouté.
- **`alok/lectures-on-the-hyperreals`** (2026-11) — autoformalisation Lean 4 de Goldblatt, chapitres 1-19 ; non peer-reviewed.
- **`bollu/diffgeo`** (Coq), **`konn/sdg-agda`**, **`TOTBWF/agda-sgd`** (Agda) — fragments SDG.

## Frontière et histoire

- **Nugraha 2026** — « A Constructive Field of Infinitesimals: Chunk and Permeate Approach », arXiv:2607.08206 (v3) — corps paraconsistant, à surveiller ; préprint non validé.
- **Menni 2024** — « Bi-directional models of `radically synthetic' differential geometry », arXiv:2405.17748 — modèles pré-cohésifs.
- **Bár 2024** — « Towards a geometric theory of integration », arXiv:2403.05707 — intégration en SDG.
- **Ishii 2021** — « Automatic Differentiation With Higher Infinitesimals », arXiv:2106.14153 — AD et `C∞`-rings.
- **Katz & Polev 2017** — « From Pythagoreans and Weierstrassians to true infinitesimal calculus », arXiv:1701.05187 — didactique comparée.
- **Bair et al. 2020** — « Procedures of Leibnizian infinitesimal calculus », arXiv:2011.12628 — Leibniz vs SIA vs Robinson.
- **Glivický 2018** — « Metaphors in teaching infinity », arXiv:1812.06943 — métaphores pédagogiques.
- **Fite & Bartlett 2022** — « Total and Partial Differentials as Algebraically Manipulable Entities », arXiv:2210.07958 — différentiels manipulables.
- **O'Connor 2008** — « An Introduction to Smooth Infinitesimal Analysis », arXiv:0805.3307 — porte d'entrée pédagogique.
- **Vernaeve 2025** — « Generalized functions with infinitesimals », arXiv:2510.16484 — survey distributions/NSA.

## Non retenus comme fondations

- **Sergeyev / grossone** — arithmétique non standard marginale ; statut contesté.
- **Préprints isolés non répliqués** — veille seulement, jamais comme axiome.

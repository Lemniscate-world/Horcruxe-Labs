# T1 — Terminology scan R81 — 004 Codebase As Math — 2026-09-22

Protocole : R81 Step 1 (15 min), boucle `orx discover` (keyword + embedding + openalex).
Fenêtre : landmarks toutes dates + frontier 2022-2026.

## 5 variantes testées

1. `code as mathematics formal methods` (keyword, large — bruité mais a révélé Specula + Code-as-Harness)
2. `codebase as mathematical object unified theory code proofs graphs` (embedding — a révélé TheoremGraph + Sheaf-KG + MSR-graph)
3. `software codebase mathematical modeling category theory program semantics` (openalex — hors-sujet LLM généraliste, à écarter)
4. `Curry-Howard correspondence` (keyword — précis, axe Code-As-Math)
5. `mining software repositories graph` (keyword — précis, axe Codebase-As-Math)
6. Bonus : `programs as proofs executable mathematics Curry Howard` (embedding) + `Curry-Howard correspondence proofs as programs` (openalex)

## Vocabulaire que le domaine utilise vraiment

- Axe notation : **Curry-Howard correspondence / propositions-as-types**, realizability, Gentzen-Mints-Zucker duality, Hoare logic, TLA+ specifications, Lean/Coq formalization.
- Axe structure : **Mining Software Repositories (MSR)**, call graphs / dependency graphs, knowledge graphs + sheaf semantics, architectural smells / technical debt, code stylometry.
- Pont récent : **statement-level dependency graph** (TheoremGraph), **repository-level verified synthesis** (Vero), **verified code generation** (proof+code), **autoformalization** (Atlas/AutoformBot).

## Landmarks candidats (T2 à lire : abstrait + conclusion + figures)

1. Howard 1980 / Wadler 2015 "Propositions as Types" — fondation Code-As-Math (à ficher depuis OpenAlex/citation, pas sur arXiv).
2. Meleiro & Mariano 2019 "Formalizing the Curry-Howard Correspondence" ([arXiv 1912.10961](https://www.alphaxiv.org/abs/1912.10961)) — formalisme p-institutions, généralisation.
3. Schoenbaum 2016 "A Generalization of the Curry-Howard Correspondence" ([arXiv 1612.02816](https://www.alphaxiv.org/abs/1612.02816)) — équivalence lambda-calculs ↔ catégories cartésiennes closes.

## Frontière 2022-2026 (T3 à lire, 5 retenus)

1. TheoremGraph (2026-06) — graphe unifié informel→formel : 11.7M environnements théorèmes, 18.3M dépendances, LeanGraph 388k noeuds / 11.3M arêtes typées, 47k matches inter-graphe. ([alphaXiv 2606.25363](https://www.alphaxiv.org/abs/2606.25363))
2. Vero (2026-08) — premier bench synthèse code+preuve au niveau repo : 43 repos Lean 4 multi-modules, meilleur agent 27/43, 0 spec close sur les plus durs. ([alphaXiv 2608.13522](https://www.alphaxiv.org/abs/2608.13522))
3. Specula (2026-07) — specs TLA+ agentiques push-button sur 48 projets système, 249 bugs dont profonds. ([alphaXiv 2607.25333](https://www.alphaxiv.org/abs/2607.25333))
4. Typed Chain-of-Thought (2025-10) — Curry-Howard pour vérifier le reasoning LLM : trace fidèle = programme bien typé. ([alphaXiv 2510.01069](https://www.alphaxiv.org/abs/2510.01069))
5. Romero-Arjona et al. (2026-04) "Rise of LMs in MSR" — survey 177 papiers, taxonomie usages LM en MSR. ([alphaXiv 2604.00787](https://www.alphaxiv.org/abs/2604.00787))
6. Réserve : "From Line Knowledge Digraphs to Sheaf Semantics" (2026-03, catégorique, topos de faisceaux sur graphe) ([alphaXiv 2603.05685](https://www.alphaxiv.org/abs/2603.05685)) ; "Graph Construction for Imperative Programs" (2026-04, pipeline AST+embeddings multi-langage) ([alphaXiv 2604.26578](https://www.alphaxiv.org/abs/2604.26578)).

## Open problems visibles dès T1

- Aucun papier ne pose l'unification structure+notation comme objet unique : Vero mesure le repo mais sans invariants mathématiques énoncés ; Curry-Howard prouve la fonction mais sans espace-codebase.
- TheoremGraph est le plus proche d'un "codebase mathématique" mais côté maths, pas côté software.
- Gap actionnable : définir invariants de codebase (conservés par refactor) + borner un comportement d'exécution — falsifiable sur 1 repo.

## Décision T1

Vocabulaire stabilisé en 2 axes + 1 pont. Passer en T2 (lire 3 landmarks) puis T3 (lire 5 frontier ci-dessus). Ne pas coder avant T4.

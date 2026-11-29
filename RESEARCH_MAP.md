# RESEARCH_MAP

| N | Slug | Titre | Statut | Dossier | Papiers |
|---|------|-------|--------|---------|---------|
| 001 | memoire-araignee | Mémoire Araignée — Hot RAM cache + Watchers (La Forme Araignée) | active — Toiles 1-4 faites, 5-7 à faire | `recherches/001-memoire-araignee/` | draft-001 outline + bench v2 |
| 002 | calcul-logique | Calcul Logique — fondements infinitésimaux alternatifs (Newton/logique) | active — T1-T4 faits 2026-11-29 ; PIVOT mécanisation + catalogue de contre-exemples | `recherches/002-calcul-logique/` | synthèse + outline draft-002 (pivot) |
| 003 | linguistique-mathematique | Linguistique Mathématique — langage via Shannon/probabilités | active — T1 à faire (import Epingle Hypatia 2026-09-21) | `recherches/003-linguistique-mathematique/` | outline draft-003 seule |
| 004 | codebase-as-math | Codebase As Math / Code As Math — théorie unifiée (codebase-objet + code-notation) | active — T0+T1 faits 2026-09-22, T2 à faire | `recherches/004-codebase-as-math/` | outline draft-004 à venir |
| 005 | kuro-harness | Kuro Harness — techniques de la littérature pour améliorer le harness | active — T0 fait, T1 à faire | `recherches/005-kuro-harness/` | aucun draft |

## 001 — mémoire-araignée en bref

- Origine : `russel-agent/memory/spider_cache.py:1`, `russel-agent/tests/test_spider_cache.py:1`, `russel-agent/tools/memory_tools.py:189`, `russel-agent/core/dashboard.py:243`, `russel-agent/PLAN.md:84`
- Toile 1 : SpiderCache RAM. Fair (N=2000) : p50 0.076 ms vs 0.082 ms SQLite, parité 60/60. Le 10-25x (1.9 ms vs 15-50 ms) = cas réel avec embeddings, non reproduit en synthétique.
- Toile 2 : SpiderWatcher auto-refresh (watchdog + polling fallback)
- Toile 3 : IdleWatcher (warmup background après 60s inactivité)
- Toile 4 : Weaver cross-domain fait (`code/weaver.py`) — H003 2/2 en DUR synonymes vs 0/2 BM25
- Toile 5-7 : LRU Hot Cache 2.0, Mmap Layer, Spider cron — à faire ici

## 005 — kuro-harness en bref

- Origine : kuro-rules (`evals/eval_rules.py`, `evals/harness_bench.py`, `rule_125_harness_evolution.md`)
- Question : quelles techniques de la littérature améliorent le harness Kuro sans régression ?
- Bench : évaluateur figé + 3 configs orthogonales + front de Pareto
- Frontière : le labo tient le registre ; kuro-rules tient le banc et le code.
- Aucun fork de kuro-rules : les runs sont liés par ID, commit et rapport.

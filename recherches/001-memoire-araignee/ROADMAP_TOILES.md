# Roadmap — Les Toiles

Source : `russel-agent/PLAN.md:84-98`

- [x] Toile 1 — SpiderCache : cache RAM des principes L2, `search()` BM25+cosine+score+decay. Chiffre labo fair (N=2000, `bench-v2.json`) : p50 0.076 ms vs 0.082 ms SQLite, parité 60/60. L'annonce 1.9 ms vs 15-50 ms (10-25x) est le cas réel avec embeddings, non reproduite en synthétique (voir `papers/draft-001-spider-hot-cache/bench-2026-09-20.md`).
- [x] Toile 2 — SpiderWatcher : watch `l2_distilled.db`, auto-refresh, cooldown 5s, watchdog + fallback polling
- [x] Toile 3 — IdleWatcher : détecte inactivité (event_bus), callback background (warmup embeddings), cooldown, 60s seuil dashboard
- [x] Toile 4 — Weaver : `code/weaver.py`, liens cross-domaines (overlap lexical + triples). H003 : 2/2 paires en facile (BM25 2/2) et 2/2 en DUR synonymes vs 0/2 BM25 (`benchmarks/runs/H003.json`).
- [ ] Toile 5 — Hot Cache 2.0 : LRU évolutif (garder N plus utilisés)
- [ ] Toile 6 — Mmap Layer : embeddings en `numpy.memmap` pour réduire RSS
- [ ] Toile 7 — Spider cron : refresh planifié 10-30 min dans scheduler

Ordre conseillé ici : Toile 4 faite → papier draft-001 (outline + bench v2) → Toiles 5/6 (perf) → Toile 7 (ops).

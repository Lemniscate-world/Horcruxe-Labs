# Code — Mémoire Araignée (labo)

Provenance : copies exactes du 2026-09-20 depuis russel-agent, pour travailler ici sans casser l'original.

- `spider_cache.py` ← `C:\Users\Utilisateur\Documents\russel-agent\memory\spider_cache.py`
- `../tests/test_spider_cache.py` ← `C:\Users\Utilisateur\Documents\russel-agent\tests\test_spider_cache.py`

Dépendances minimales : `numpy`, `pytest`, optionnel `sentence-transformers` (fallback sans embedding), optionnel `watchdog`.

Lancer tests (depuis ce dossier) :
```
python -m pytest ../tests/test_spider_cache.py -v
```

Fichiers labo :

- `bench_latency.py` — bench V1 honnête (embeddings réels, N=500).
- `bench_v2.py` — bench fair (mêmes 50 candidats, embed mocké, N=2000).
- `bench_h003.py` — bench Weaver (corpus facile + DUR synonymes/distracteurs).
- `weaver.py` — Toile 4, liens cross-domaines (overlap lexical + triples). Créé ici, pas copié de russel-agent.
- `visualize_embeddings.py` — figure PCA des embeddings.

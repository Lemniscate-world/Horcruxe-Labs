# Library — papiers externes

Source unique des papiers que le labo lit et teste. **Une fiche par papier.**
Zotero gère les PDFs et les annotations ; la fiche gère le verdict, les liens et les techniques.

## Pourquoi une library séparée de `papers/`

- `papers/` = **nos** papiers (drafts, publiés, figures, `refs.bib`).
- `library/` = **les papiers des autres** (fiches, annotations exportées, techniques, verdicts).

Mélanger les deux fait croire que le labo a publié ce qu'il n'a fait que lire.

## Zotero est le gestionnaire de PDFs

- Zotero 7+ + **Better BibTeX** pour les citation keys stables.
- Chaque papier = **un item Zotero** avec une citation key (`vaswani2017attention`).
- Les PDFs et les annotations restent dans Zotero, **pas dans git**.
- La fiche stocke `zotero.key`, `zotero.citekey` et le chemin de la note d'annotations.
- `scripts/zotero_sync.py` exporte les annotations en Markdown dans `library/notes/<citekey>.md` et met à jour `library/zotero.lock.json`.
- `--check` vérifie que chaque fiche pointe vers un item Zotero et que la note d'annotations est à jour.
- Zotero doit tourner pour le sync. Le repo reste lisible sans Zotero : les notes exportées sont commitées.

### Fallback hors Zotero

Certains documents ne sont pas dans Zotero (rapport, dataset, PDF sans métadonnées).
Dans ce cas seulement :

- PDF local dans `library/pdf/` (gitignoré).
- Entrée dans `library/pdfs.lock.json` (URL, SHA-256, taille).
- `pdf.status: local` dans la fiche.

**Ne jamais commiter un PDF tiers.** Seuls les PDFs produits par le labo (CC-BY-4.0) peuvent être commités.

## Structure

```text
library/
  README.md
  cards/
    _TEMPLATE.md
    arxiv-1706.03762.md
  notes/                 # annotations Zotero exportées, commitées
    _TEMPLATE.md
    vaswani2017attention.md
  pdf/                   # fallback local, gitignored
  pdfs.lock.json         # manifest du fallback
  zotero.lock.json       # items Zotero + hashes des notes
```

## Cycle de vie d'un papier

```text
inbox → read → extracted → testing → validated → adopted | rejected | deferred
```

- `inbox` : vu, pas encore lu. Non citable.
- `read` : abstract + figures + conclusion + une phrase de contribution.
- `extracted` : technique ou hypothèse extraite, avec test de falsification.
- `testing` : run d'évaluation lancé (labo ou Kuro).
- `validated` : reproduit (labo) ou eval passée (Kuro).
- `adopted` : intégré dans le code, une règle, un pack ou un papier.
- `rejected` : raison écrite — c'est de la connaissance négative.
- `deferred` : parqué, avec une date de reprise.

## Règles d'association

- `program: lab | kuro | both`
- `researches: [005-kuro-harness]`
- `hypotheses: [K001-compression-regles]`
- `techniques: [T001-frozen-evaluator]`
- `changes: [rules/rule_125_harness_evolution.md]`

Un papier sans `researches` ni `techniques` reste `inbox` : il n'est pas “associé” au labo.

## Synthèses

- `kuro-rules/RESEARCH_MEMORY/` garde les synthèses R81 (`kuro-<topic>-<date>.md`) et les drafts.
- La fiche est atomique ; la synthèse est narrative. La fiche pointe vers la synthèse via `summary:`.
- Ne pas dupliquer les fiches dans `RESEARCH_MEMORY`.

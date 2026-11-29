# Zotero — PDFs et annotations

Zotero est le gestionnaire de PDFs du labo. Le repo garde les **fiches** et les **annotations exportées**, jamais les PDFs.

## 1. Installation

1. Zotero 7+ : https://www.zotero.org/download/
2. **Better BibTeX** (citation keys stables) : https://retorque.re/zotero-better-bibtex/
3. Optionnel : **Zotero Integration** pour Obsidian (export d'annotations avec template).

## 2. Activer l'API locale

Zotero → Settings → Advanced → cocher :

> Allow other applications on this computer to communicate with Zotero

L'API est alors sur `http://localhost:23119/api/`, en **lecture seule**.
Zotero doit être ouvert pour que l'API réponde.

Test rapide :

```bash
curl -H "Zotero-Allowed-Request: true" \
  "http://localhost:23119/api/users/0/items?limit=1"
```

Si `403 Forbidden` : la case n'est pas cochée, ou Zotero n'est pas lancé.

## 3. Convention de citation

- Une collection Zotero par programme : `Horcruxe Labs`, `Kuro`.
- Better BibTeX : citation key au format `auteur2026mot` (ex. `vaswani2017attention`).
- Épingler la clé (`Pin`) pour qu'elle ne change pas.
- La fiche dans `library/cards/` reprend la même `citekey`.

## 4. API utile pour le sync

```text
GET /api/users/0/items/<itemKey>              # métadonnées de l'item
GET /api/users/0/items/<itemKey>/children     # attachments, notes, annotations
GET /api/groups/<groupID>/items/<itemKey>     # bibliothèque de groupe
```

Les annotations sont des **enfants de l'attachment PDF**, pas de l'item parent.
Le script descend donc : item → attachments PDF → enfants de l'attachment → annotations.

Champs utiles d'une annotation :

```json
{
  "itemType": "annotation",
  "annotationType": "highlight",
  "annotationText": "texte surligné",
  "annotationComment": "mon commentaire",
  "annotationPageLabel": "12",
  "annotationColor": "#ffd400",
  "annotationSortIndex": "00012",
  "parentItem": "ATTACHMENT1"
}
```

## 5. Export des annotations

Deux options, même format de sortie.

### A. Script (recommandé, reproductible)

```bash
python scripts/zotero_sync.py --all
python scripts/zotero_sync.py --id arxiv:1706.03762
python scripts/zotero_sync.py --check
```

Le script :

1. lit les fiches `library/cards/*.md` ;
2. résout `zotero.library` + `zotero.key` via l'API locale ;
3. récupère les annotations des PDF attachments ;
4. écrit `library/notes/<citekey>.md` ;
5. met à jour `library/zotero.lock.json` (hash de la note, date de sync) ;
6. laisse `zotero.synced` dans la fiche à titre indicatif (le lock est la référence).

`--check` sort en erreur si :

- un item Zotero n'existe plus ;
- une note d'annotations manque ;
- le hash de la note ne correspond plus au lock ;
- une fiche `status: read+` n'a pas de `zotero.key`.

### B. Plugin Obsidian (manuel)

Zotero Integration → Import notes → template. Le template doit produire le même frontmatter que `library/notes/_TEMPLATE.md`.
Utile pour annoter dans Obsidian, mais le script reste la référence pour la CI.

## 6. Format de la note d'annotations

Voir `library/notes/_TEMPLATE.md`. Une annotation = une blockquote avec page + couleur, puis le commentaire.

```markdown
> [!quote] p. 7 · yellow
> "The frozen evaluator is never modified by the evolution loop."
>
> **Commentaire :** c'est exactement le point qui manquait à notre pipeline.
```

## 7. Ce qui reste dans le repo

| Élément | Où | Commité ? |
|---|---|---|
| PDF | Zotero | non |
| Annotations brutes | Zotero | non |
| Note d'annotations exportée | `library/notes/<citekey>.md` | oui |
| Fiche + verdict | `library/cards/<id>.md` | oui |
| Citation keys | `library/zotero.lock.json` + fiches | oui |
| Fallback PDF hors Zotero | `library/pdf/` | non |

## 8. Pièges

- **Clé d'item vs citation key** : la clé Zotero (`ABCD1234`) est stable dans une bibliothèque ; la citation key est lisible et stable si épinglée. Utiliser les deux.
- **Bibliothèque de groupe** : `zotero.library: group:<id>`, pas `user`.
- **PDF absent** : l'item peut exister sans attachment. Le sync note `annotation_count: 0`, ce n'est pas une erreur.
- **Annotations sur snapshot web/EPUB** : ce sont aussi des enfants d'attachment ; le script les prend.
- **Ne pas exposer le port 23119** : l'API locale est non authentifiée en lecture.
- **Ne pas committer les PDFs** : même avec Zotero, le repo ne doit contenir que des notes et des fiches.

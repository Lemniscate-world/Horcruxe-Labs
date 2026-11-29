# Hypothèses — 003

- H001 : surprisal unigramme/bigramme prédit le temps de lecture sur corpus public (corrélation > baseline longueur). Métrique : r de Pearson, p < 0.05.
- H002 : entropie du contexte borne l'erreur d'un petit LM sur tâche ciblée. Métrique : ECE / perplexité.

Ledger via `common/hypothesis_engine.py --recherche 003-linguistique-mathematique`.

# Rule matrix — 002 Calcul Logique (squelette T5, 2026-11-29)

Statut : **squelette**. Chaque cellule doit être remplie en T5 avec `oui` / `non` / `unknown` **et** une source (papier, théorème, ou preuve courte). Aucune cellule ne doit être inventée.

Cadres : NSA hyperréelle (Robinson/Keisler), SPOT/SCOT (Hrbacek–Katz), SDG (Lawvere/Kock/Bell), Fermat reals (Giordano).

## A. Les 5 dérivations canoniques

| Dérivation | NSA hyperréelle | SPOT/SCOT | SDG | Fermat reals | Source / note |
|---|---|---|---|---|---|
| `(x²)' = 2x` | unknown | unknown | unknown | unknown | |
| `(sin x)' = cos x` | unknown | unknown | unknown | unknown | |
| `(exp x)' = exp x` | unknown | unknown | unknown | unknown | |
| `(fg)' = f'g + fg'` | unknown | unknown | unknown | unknown | |
| `(f∘g)' = (f'∘g)·g'` | unknown | unknown | unknown | unknown | |

## B. Les 8 contre-exemples fondateurs

| # | Contre-exemple | NSA hyperréelle | SPOT/SCOT | SDG | Fermat reals | Source / note |
|---|---|---|---|---|---|---|
| C1 | `R` n'a aucun nilpotent non nul | unknown | unknown | unknown | unknown | |
| C2 | Un anneau avec nilpotent n'est pas un corps | unknown | unknown | unknown | unknown | |
| C3 | Aucun ordre total compatible avec `+` et `×` ne contient un nilpotent non nul | unknown | unknown | unknown | unknown | |
| C4 | `d² = 0` n'implique pas `d·e = 0` | unknown | unknown | unknown | unknown | |
| C5 | La partie standard n'est pas un homomorphisme partout | unknown | unknown | unknown | unknown | |
| C6 | Le transfert ne s'applique qu'aux formules internes | unknown | unknown | unknown | unknown | |
| C7 | SDG + « tout non nul est inversible » est incohérent | unknown | unknown | unknown | unknown | |
| C8 | `\|x\|` n'est pas dérivable en 0 | unknown | unknown | unknown | unknown | |
| C9 | `1/0` n'est pas réparé par les infinitésimaux | unknown | unknown | unknown | unknown | |

## C. Règles structurelles

| Règle | NSA hyperréelle | SPOT/SCOT | SDG | Fermat reals | Source / note |
|---|---|---|---|---|---|
| Tiers exclu | unknown | unknown | unknown | unknown | |
| Corps (tout non nul inversible) | unknown | unknown | unknown | unknown | |
| Ordre total compatible avec `+` et `×` | unknown | unknown | unknown | unknown | |
| Transfert | unknown | unknown | unknown | unknown | |
| Axiome du choix | unknown | unknown | unknown | unknown | |
| Mécanisation (Lean/Coq/Isabelle) | unknown | unknown | unknown | unknown | |

## D. Règle de remplissage

1. Une cellule = une ligne de `notes/2026-12-06-contre-exemples.md` ou une référence de `references/README.md`.
2. `unknown` est préféré à une affirmation non sourcée.
3. Si un cadre ne s'applique pas (ex. `st` en SDG), écrire `n/a` + raison.
4. Mettre à jour `hypotheses/ledger.json` (H002) quand la matrice est complète.

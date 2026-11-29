# T1 — Terminology scan (R81) — 2026-11-29

But : trouver le vocabulaire exact du champ, pour ne pas réinventer « calcul logique » sous un nom qui n'existe pas.

## Variantes testées

| Requête | Vocabulaire réel | Ce que ça couvre | Verdict |
|---|---|---|---|
| `nonstandard analysis` | hyperréels, principe de transfert, partie standard, ultrafiltre | Robinson 1966 ; Nelson IST 1977 ; Hrbacek–Katz SPOT/SCOT 2020-2023 | Le cadre le plus mature. Classique, mais la construction par ultrafiltres est non constructive ; les théories axiomatiques corrigent ça. |
| `synthetic differential geometry` / `smooth infinitesimal analysis` | nilpotents `d² = 0`, axiome de Kock–Lawvere, topos, logique intuitionniste | Lawvere 1980 ; Kock 1981/2006 ; Bell 1998/2008 | Le plus géométrique et le plus élégant. Prix : on quitte la logique classique. |
| `constructive / effective infinitesimals` | SPOT, SCOT, « effective infinitesimals », NSA calculable | Hrbacek–Katz 2020-2023 ; Sanders/Xu | La piste la plus proche de « logique + calcul » : conservatif sur ZF, sans axiome du choix. |
| `Fermat reals` | anneau de réels étendus, nilpotents d'ordre fini, zéro diviseurs, logique classique | Giordano 2009-2015 | Répond directement à « sans background de logique ». Mais ce n'est pas un corps. |
| `Newton's fluxions` / `method of first and last ratios` | quantités évanouissantes, ratio ultime | Newton 1665-1704 ; Berkeley 1734 | Historique. Ce n'est pas un système formel moderne ; toute reconstruction passe par NSA/SDG/Fermat. |
| `adequality` | `adaequalitas` | Fermat, précurseur du calcul différentiel | Historique, utile pour la généalogie, pas pour fonder. |
| `paraconsistent infinitesimals` / `Chunk and Permeate` | contradictions locales, chunks, permeation | Nugraha 2026 (préprint) | Récent et intéressant, mais non validé par la communauté. À traiter comme hypothèse, pas comme base. |
| `grossone` | arithmétique de Sergeyev | fringe | Ne pas utiliser comme fondation : peu repris, statut contesté. |

## Ce que le champ appelle le problème

Le terme « calcul logique » n'est pas un terme du champ. Les termes qui portent sont :

1. **Fondements de l'analyse infinitésimale** (`foundations of infinitesimal analysis`) — le problème général.
2. **Analyse non standard** (`nonstandard analysis`) — la voie hyperréelle.
3. **Géométrie différentielle synthétique** (`synthetic differential geometry`) — la voie nilpotente intuitionniste.
4. **Réels de Fermat** (`Fermat reals`) — la voie nilpotente classique.
5. **Infinitésimaux effectifs** (`effective infinitesimals`) — la voie logique conservative sur ZF.

## Conséquence pour 002

- La question « peut-on fonder le calcul sur la logique et Newton sans epsilon-delta ? » est déjà tranchée **oui**, plusieurs fois, par des cadres différents.
- Le bon objet de comparaison n'est donc pas « notre calcul vs Cauchy », mais **quatre cadres existants** : NSA axiomatique (SPOT/SCOT), SDG (Kock–Lawvere), Fermat reals (classique), NSA hyperréelle (Robinson/Keisler).
- Le mot d'ordre du champ est **`infinitesimal analysis`**, pas « logical calculus ». À utiliser dans les recherches bibliographiques suivantes.
- Le créneau encore ouvert n'est pas l'existence d'un fondement, mais **la comparaison mécanisée et le catalogue de contre-exemples** (voir `synthese.md`).

## Sources consultées

- arXiv API : requêtes `synthetic differential geometry`, `nonstandard analysis`, `Fermat reals`, `smooth infinitesimal analysis`, `infinitesimal proof assistant` (2026-11-29).
- OpenAlex : titres Robinson, Kock, Bell, Giordano.
- GitHub : `riccardobrasca/SDG`, `wi11dey/nonstandard`, `alok/lectures-on-the-hyperreals`, `bollu/diffgeo`, `konn/sdg-agda`.

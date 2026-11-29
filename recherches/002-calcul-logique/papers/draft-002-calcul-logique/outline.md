# Outline — draft-002 calcul logique

Titre provisoire : *Same derivative, four foundations: a counterexample-first comparison of infinitesimal calculi*

1. Problème : le calcul sans epsilon-delta est présenté comme une alternative ; en réalité quatre cadres existent, avec des compromis différents. Quel cadre pour quel usage ?
2. État de l'art : NSA hyperréelle (Robinson, Keisler), NSA axiomatique (Nelson, SPOT/SCOT), SDG (Lawvere, Kock, Bell), Fermat reals (Giordano). Mécanisation : Isabelle, Lean 2026, Coq, Agda.
3. Méthode : les mêmes 5 dérivations canoniques + 8 contre-exemples fondateurs ; matrice de validité (tiers exclu, corps, ordre, choix, transfert) ; fragment mécanisé Fermat reals en Lean/Coq.
4. Résultats attendus : une matrice complète avec cellules `unknown` explicites ; un fragment machine-checked ; éventuellement un théorème d'indépendance des contre-exemples.
5. Limites : pas de RCT didactique ; Fermat reals peu repris ; le préprint paraconsistant n'est pas une base.
6. Travaux futurs : test d'enseignement contrôlé ; extension AD/ordre supérieur ; comparaison avec les hyperréels de mathlib.

Statut : outline — T4 = PIVOT (2026-11-29). Écrire seulement si T5-T6 produisent un énoncé nouveau (R81/R108), pas si le résultat est un simple survey.

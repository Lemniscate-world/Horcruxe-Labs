# Session Summary - 2026-11-29 (Correction 001 + exploration 002)

**Editor**: opencode
**Branch**: 001-araignee
**Duration**: ~1h

## RESUME IN 30 SECONDS
Recherche 001 remise d'aplomb : Toile 4 Weaver documentée (H003 2/2 DUR vs 0/2 BM25), roadmap/RESEARCH_MAP à jour, claim « 10-25x » requalifiée en fair (0.076 ms vs 0.082 ms, parité 60/60). Recherche 002 Calcul Logique : T1-T4 faits ; la question initiale est déjà résolue par la littérature (NSA, SPOT/SCOT, SDG, Fermat reals), donc PIVOT vers catalogue de contre-exemples + matrice + fragment Lean. Prochaine action : écrire le catalogue T5.

## EXACT CURSOR POSITION
**File**: `recherches/002-calcul-logique/notes/synthese.md`
**Section**: T5 — Catalogue et matrice
**What was in progress**: décision T4 = PIVOT écrite ; le catalogue des 8 contre-exemples est esquissé mais pas encore extrait dans un fichier dédié.
**Line context**: « Écrire `notes/2026-12-06-contre-exemples.md` avec les 8 contre-exemples, puis remplir `benchmarks/rule-matrix.md`. »

## FIRST COMMAND TO RUN
```
cd ~/Documents/"Horcruxe Labs" && git status --short && python common/hypothesis_engine.py --recherche 002-calcul-logique list
```
**Expected output**: les fichiers 001/002 modifiés + le ledger 002 avec H001-H003 en `a-tester`.
**If it fails**: vérifier que le venv Python est actif et que `common/hypothesis_engine.py` existe.

## DECISION LOG
| Decision | Chosen | Rejected Options | Reason |
|----------|--------|------------------|--------|
| Claim 001 | Bench fair + requalification du 10-25x | Garder le chiffre marketing | `bench-v2.json` N=2000 : 0.076 vs 0.082 ms ; le 10-25x vient du cas réel embeddings |
| Toile 4 | Marquée faite | La laisser « à faire » | `code/weaver.py` + H003 mergé (2/2 DUR) |
| 002 fondation | PIVOT | GO « nouvelle fondation » / ARCHIVE | Quatre cadres existent déjà ; l'angle neuf est la comparaison mécanisée + contre-exemples |
| 002 preuve | Lean 4 pour Fermat reals | Coq / papier seul | Trou identifié : pas de formalisation Fermat reals ; Lean est l'écosystème le plus actif |

## ARCHITECTURE SNAPSHOT
```
recherches/001-memoire-araignee/
  ROADMAP_TOILES.md          # Toiles 1-4 [x], 5-7 [ ]
  code/weaver.py             # STABLE
  benchmarks/runs/H003.json  # 2/2 DUR vs 0/2 BM25
recherches/002-calcul-logique/
  notes/2026-11-29-*.md      # T1-T3, NEW
  notes/synthese.md          # T4 + PIVOT, NEW
  references/README.md       # biblio datée, NEW
  hypotheses/ledger.json     # H001-H003, NEW
```

## DANGER ZONES
| File/Function | Why dangerous | What to do instead |
|---|---|---|
| `papers/SCOREBOARD.md` | Mis à jour à la main ; le script `scoreboard.py` peut écraser | Relancer le script puis vérifier H003 |
| `notes/synthese.md` | Contient la décision PIVOT ; ne pas la lire comme un GO | Lire T5/T6 et les kill criteria |
| `hypotheses/ledger.json` 002 | H001-H003 sont `a-tester`, pas prouvées | Ne pas citer comme résultats |

## OPEN QUESTIONS
1. Le fragment Fermat reals est-il formalisable en Lean 4 sans axiome ajouté, ou faut-il une théorie des ordres nilpotents plus lourde ?
2. Les 8 contre-exemples sont-ils indépendants, ou certains se déduisent-ils les uns des autres ?
3. Faut-il inclure le préprint paraconsistant (Nugraha 2026) dans la matrice, ou le garder en veille ?

## ENVIRONMENT STATE
**Branch**: 001-araignee (remote oui, 1 commit devant main)
**Python**: venv non vérifié ; `common/hypothesis_engine.py` fonctionne
**Missing dependencies**: aucune pour les notes ; Lean 4 non installé/vérifié
**Known env issues**: encodage console Windows (cp1252) sur certains README 002
**Last test run result**: non exécuté (changements docs uniquement)

## PROGRESS & VALIDATION
**Progress**: 001 ~55 % (Toiles 1-4, draft outline) ; 002 ~30 % (T1-T4, pivot)
**Validation gate**: L1 (revue littérature + notes), pas de bench ni de preuve machine
**VALIDATION_PASSED**: NO - locked (aucun papier, aucun fragment mécanisé)

## COMPACT SUMMARY (for human reading, 150 words max)

### Francais
Deux choses aujourd'hui. (1) Correction de la recherche 001 : la Toile 4 Weaver est bien faite (H003 2/2 en DUR vs 0/2 BM25), la roadmap et le RESEARCH_MAP sont à jour, et le chiffre « 10-25x » est requalifié : en bench fair N=2000, le cache est à 0.076 ms vs 0.082 ms SQLite, parité 60/60 ; le 10-25x ne vaut que pour le cas réel avec embeddings. (2) Recherche 002 Calcul Logique : T1-T4 faits. Verdict : la question « fonder le calcul sans epsilon-delta » est déjà résolue quatre fois (NSA hyperréelle, SPOT/SCOT, SDG, Fermat reals). Décision : PIVOT vers un catalogue de 8 contre-exemples + matrice 5 dérivations × 4 cadres, puis un fragment Fermat reals mécanisé en Lean. Prochain : écrire le catalogue T5.

### English
Two things today. (1) Research 001 fixed: Toile 4 Weaver is done (H003 2/2 on the hard set vs 0/2 BM25), roadmap and RESEARCH_MAP are current, and the "10-25x" claim is qualified: on the fair N=2000 bench, the cache runs at 0.076 ms vs 0.082 ms SQLite with 60/60 parity; 10-25x only holds for the real embedding case. (2) Research 002 Logical Calculus: T1-T4 done. Verdict: "found calculus without epsilon-delta" is already solved four times (hyperreal NSA, SPOT/SCOT, SDG, Fermat reals). Decision: PIVOT to a catalogue of 8 counterexamples + a 5-derivation × 4-framework matrix, then a Fermat-real fragment mechanized in Lean. Next: write the T5 catalogue.

---

# Session Summary - 2026-09-20 (Onboarding Kuro : labo visible, Toiles 1-3 faites)

**Editor**: opencode
**Branch**: master (aucun commit avant ce jour)
**Duration**: ~20min

## RESUME IN 30 SECONDS
Onboarding du labo dans Kuro : premier commit + ce resume pour que le daemon indexe le projet (statut Actif, 40 %). Recherche 001 SpiderCache : Toile 1 (cache RAM <1ms, 10-25x vs SQLite), Toile 2 (SpiderWatcher auto-refresh), Toile 3 (IdleWatcher warmup 60s) terminees dans russel-agent, a porter ici en version labo propre et publiable. Reste : Toiles 4-7 (Weaver cross-domain, LRU Hot Cache 2.0, Mmap Layer, Spider cron) + draft-001.

## EXACT CURSOR POSITION
**File**: recherches/001-memoire-araignee/ROADMAP_TOILES.md — Toile 4 Weaver cross-domain (non commencee)
**What was in progress**: structuration labo (README, RESEARCH_MAP, templates). Code labo non commence.
**Line context**: Toiles 1-3 = portage depuis russel-agent, Toiles 4-7 = nouveau ici.

## FIRST COMMAND TO RUN
```
cd ~\Documents\"Horcruxe Labs" && git log --oneline -5
```
**Expected output**: commit initial + onboarding visibles
**If it fails**: verifier que le depot a bien un remote ou reste local volontairement.

## DECISION LOG
| Decision | Chosen | Rejected Options | Reason |
|----------|--------------|------------------|--------|
| Version labo isolee | Code propre sous recherches/001/code | Modifier russel-agent | README regle 2 : labo publiable, jamais de modif russel-agent depuis ici |
| Tracking Kuro | SESSION_SUMMARY + commit | Rester invisible | Sans resume, le daemon ignore le repo (cause des projets sautes) |

## PROGRESS & VALIDATION
**Progress**: ~40% (Toiles 1-3 prouvees dans russel-agent, portage + 4-7 restants)
**Validation gate**: L1 (relecture notes + code d'origine)
**VALIDATION_PASSED**: NO - locked (draft-001 non publie)

## COMPACT SUMMARY (for human reading, 150 words max)

### Francais
Horcruxe Labs est mon labo de recherches personnelles : une recherche = un dossier isole avec code, notes, tests et papiers. La recherche 001 porte SpiderCache, un cache memoire en toile d'araignee : Toile 1 (RAM <1ms), Toile 2 (watchers auto-refresh), Toile 3 (warmup apres inactivite), prouvees dans russel-agent. Reste a les porter en version labo propre puis construire les Toiles 4 a 7 et publier le papier draft-001. Ce resume onboard le labo dans Kuro pour tracking, picks Oracle et idees Radar.

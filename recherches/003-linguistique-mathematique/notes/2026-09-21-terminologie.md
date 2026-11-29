# T1 — Terminology scan R81 — 003 Linguistique Mathématique (2026-10-04)

Date scan : 2026-10-04. Question : quelle part de la structure/difficulté linguistique est prédite par l'optimisation information-théorique seule ?
Statut : T1 fait, T2 à faire (fiches 1 phrase Shannon 48/51, Hale/Levy).

## 1. Termes (définitions opératoires)

- **Surprisal** : `s(w_i) = -log P(w_i | w_<i, C)`. Coût de traitement ∝ surprisal (Hale 2001, Levy 2008). Métrique H001.
- **Entropie H(X) = -Σ p log p** : incertitude moyenne. **Entropie rate** : `H = lim -1/m log P(w_1..m)` (Shannon-McMillan-Breiman, stationnarité + ergodicité requises).
- **Cross-entropie CE** : incertitude d'un modèle q vs vraie distribution p. Un LM entraîné minimise CE / NLL. Borne sup de H.
- **Perplexité PP = 2^H** : nb moyen de successeurs équiprobables. Baseline n-gramme : PP basse = mieux, mais corrélation tâche aval lâche.
- **Entropie contextuelle E[s]** : surprisal attendu du mot suivant. Effet faible mais stable cross-lingue sur temps de lecture.
- **Calibration / ECE** : écart confiance vs exactitude.Métrique H002 avec perplexité.
- **UID (Uniform Information Density)** : hypothèse voisine — les locuteurs lissent la densité d'information (réduction phonétique, ordre des mots). Non testée ici en T1, candidate T4.

Termes écartés (hors v1) : grammaire innée, sémantique formelle complète, tokenisation optimale comme objet principal.

## 2. Sources fondatrices (landmarks à ficher en T2)

- Shannon 1948 — A Mathematical Theory of Communication. BSTJ 27:379-423, 623-656. Source : Harvard PDF / IEEE Xplore. Définit H, redondance ~50% anglais, théorèmes capacité/compression. À lire : sections entropie source discrète.
- Shannon 1951 — Prediction and entropy of printed English. Jeu de devinette → borne entropie ~1 bit/char à N~100. Référence CACM 2022 qui résume bien.
- Hale 2001 — A probabilistic Earley parser as psycholinguistic model (NAACL). Surprisal = coût de désambiguïsation / réallocation masse proba.
- Levy 2008 — Expectation-based syntactic comprehension. Cognition 106:1126-1177. Formalise surprisal comme reranking cost + bottleneck causal. Justifie `difficulté ∝ -log P`.
- Smith & Levy 2008/2013 — Optimal processing times in reading. Effet log sur 6 ordres de grandeur de proba. Base du test linéarité H001.

## 3. Frontière 2022-2026 (ce qui change T5/T6)

- Arora, Meister, Cotterell 2022 — Estimating the Entropy of Linguistic Distributions (ACL). Replication 2 études info-théo : tailles d'effet surestimées par mauvais estimateurs d'entropie. Leçon : ne pas estimer H naïvement, recommandation par type distribution/dispo données. Critique pour notre bench.
- Oh & Schuler 2023 (TACL 11:336-350, arXiv:2212.12131) — Why larger Transformer surprisal fits worse. Relation log-linéaire positive perplexité ↔ fit temps lecture (GPT-Neo 5 + OPT 8, 2 datasets). Gros modèles sous-prédisent noms/entités (mémorisation), sur-prédisent mots fonctionnels. Prudence : perplexité basse ≠ humain-like.
- Oh et al. 2024 (arXiv:2402.02255) — Frequency explains inverse correlation. La fréquence explique l'écart : gros modèles trop bons sur mots rares, temps humains plus longs. Contexte limité améliore fit (Kuribayashi 2022).
- Pimentel et al. 2023 (arXiv:2307.03667) — Testing predictions in 11 Languages (MECO eye-tracking). 3 prédictions vérifiées partout : surprisal → RT, entropie contextuelle → RT (faible), lien linéaire. Le plus robuste cross-lingue à ce jour. Appuie H001 multilingue, mais effet entropie faible.
- Liu, Škrjanec, Demberg 2024 (ACL long 519) — Temperature-scaling améliore fit jusqu'à +89% ΔLL. Calibration s'améliore avec taille, donc mauvais fit ≠ mauvaise calibration. Gain surtout mots multi-tokens.
- Bialek et al. 2026 (arXiv:2512.24969) — LLMs and entropy of English. H conditionnelle continue de baisser jusqu'à N~1e4 chars, pas de plateau à N~100 comme Shannon. Dépendances longues. Limite : estimation via LLM, pas vérité terrain.
- Limites récentes : Oh et al. 2025 (arXiv:2506.11338) surprisal gros Transformers prédit moins bien fMRI ; Paape et al. 2026 LLM surprisal is not enough (désambiguïsation) ; ScienceDirect 2025 On the limits of LLM surprisal (N400/P600). Convergence : surprisal reste prédicteur, mais insuffisant seul pour syntaxe fine / rare words.
- Frank et al. 2015 / Michaelov & Bergen 2020 — surprisal RNN corrèle N400, sensible au cloze, mais échoue sur relatedness sémantique pure. Pour H002 si on touche EEG : rester sur comportemental d'abord.

## 4. Corpus publics petits candidats (non commités, URL+hash en bench)

- MECO (Siegelman et al. 2022) — eye-tracking multilingue même contenu. Idéal H001 cross-lingue, mais accès à vérifier + poids.
- Provo Corpus — eye-tracking + normes prédictibilité. Léger, adapté proto <1 jour.
- Dundee / Natural Stories (Smith & Levy) — self-paced + eye-tracking anglais. Baseline historique linéarité.
- OANC (Open American National Corpus) — 11.5M écrit + 3M oral, utilisé papier 2026 entropie LLM vs naturel. Trop gros pour v1, citer seulement.
- Règle labo : télécharger à la volée dans script, seed fixé, `runs/YYYY-MM-DD-*.json`, jamais commité.

## 5. Implications pour H001/H002 (test <1 jour ?)

- H001 (surprisal n-gramme → temps lecture, r Pearson, p<0.05) : faisable en <1 jour sur Provo/Natural Stories sample avec baseline longueur+fréquence. Baseline exigée par Oh 2023/2024 : contrôler fréquence, sinon effet artefact. Test linéaire (GAM) recommandé (Pimentel 2023).
- H002 (entropie contexte borne erreur petit LM, ECE/perplexité) : nécessite petit LM + calibration (cf. Braverman 2020, Liu 2024). Plus lourd, reporter après H001. Risque estimateur (Arora 2022) : prévoir 2 estimateurs.
- Décision T4 pré-cadrée : si H001 proto ne bat pas baseline longueur+fréquence sur petit sample, pivot (ex. UID réduction phonétique) ou archive. Pas de T5 sans ce signal.

## 6. Prochain (T2)

Fiches 1 phrase : Shannon 48, Shannon 51, Hale 2001, Levy 2008 + 2 frontier (Oh & Schuler 2023, Pimentel 2023). Puis T3 : tokenisation/scaling laws info-théo.
Sources : recherche web 2026-10-04 via agent-reach/Exa, vérifiées aux URLs citées ci-dessus.

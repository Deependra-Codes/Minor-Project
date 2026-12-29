# Minor Project — IIIT Ranchi CSE

Guide: Dr. Bharat Singh (Asst. Prof., CSE). Guide keywords: medicinal plant identification,
medicinal leaf classification, feature selection + ML, dynamic intrusion detection.

## LOCKED TARGET
Topic: network intrusion detection on the official UNSW-NB15 split; feature selection + ML; label-free adaptation to traffic shift.
Findings (results/, cross-fitted over two random test halves; means are over split seeds 42-44): 93.60% 10-class accuracy ceiling (identical flows, different labels;
Analysis 91%, Backdoor 90% have twins); macro-F1 ceiling bracket 0.785-0.788. XGBoost baseline: binary detection 98.2%, FAR 26.2%; 10-class macro-F1 0.505, FAR 24.3%. XGBoost picked on a training hold-out (10-class macro-F1 0.620, next 0.607).
False alarms: 99.98% sit on sttl 62/254, which carry 99.8% of test attacks and 51.8% of test normals (23.9% in train). Same model on those normals: FAR 31.2% out-of-fold in train, 50.5% on test, so normal traffic changed, not only the mix. EM reaches 61-64% attack share (true 55.1%).
RECOMMENDED: the corrector on 39 features (no TTL), 2,000 labels, mean of seeds 42-44: binary macro-F1 0.962, FAR 3.1%, detection 95.8%, AUC 0.993; 10-class macro-F1 0.596, FAR 4.7%. With 42 features: 0.965, 2.7%, 95.9%, 0.994; 10-class 0.600, 3.5%. But rewriting attack sttl to 31 after labelling cuts the 42-feature corrector to 0.2% detection; the 39-feature one is immune.
Same-label rivals on UNSW-NB15 (binary macro-F1): random labels alone 0.943, refit at label weight 50 + offset 0.949, corrector 0.965. NSL-KDD, no re-tuning: trained model 0.795; at 2,000 labels corrector 0.973 = random labels alone 0.973; at 540 labels 0.956 vs 0.949. Say this openly.
Limits: without TTL and ct_ counters macro-F1 is 0.934 (FAR 3.8%, detection 91.1%). 10-class F1 per class (39 features): against XGBoost, Exploits and Reconnaissance fall by up to 0.005; against the earlier pipeline (seed 42), Backdoor 0.107 -> 0.056 and DoS 0.456 -> 0.403. The corrector's design was frozen on training simulations before its first test score; the 39-feature choice came later, for security.
Earlier pipeline (calibration + group EM + class bias + 1,000 labels per half, 2,000 in all): 10-class macro-F1 0.577 (0.575-0.579), FAR 19.7% (17.2-22.4); binary FAR 15.5% at detection 97.3%. No labels: binary FAR 16.0% at detection 96.1%, 10-class macro-F1 0.547.
In that pipeline only analyst labels improve the detector: binary AUC 0.983 -> 0.987, FAR at baseline detection 26.2% -> 18.9%. Label-free steps only move the threshold (26.9% at baseline detection). 39 no-TTL final, seed 42: binary FAR 14.3% at 96.9%, 10-class macro-F1 0.564.
TTL: rewriting attack sttl to 31 drops XGBoost detection 98.2% -> 0.23%; TTL-free detection 97.9%, immune. Known artefact (Flood et al. 2024). Only 11 sttl values occur in training; the sweep has 8 levels.
Zero-day (HistGB, leave-one-attack-out): 8 of 9 >= 90%, at up to 26.4% FAR; AUC against same-TTL normals 0.78-0.997 (Fuzzers lowest); without TTL 7 of 9. 10 mutual-information features ~ all 42 for 10-class only.
Method: XGBoost + BCTS calibration on out-of-fold train + EM per tree-leaf group (8, from train labels) + class bias on reweighted out-of-fold train + analyst feedback (5x200 flows per half, query rule and weight chosen by simulation in train).
Corrector (`ids/corrector.py`, checks in `ids/checks.py`): trained detector fixed + shallow XGBoost fitted only on labelled flows, base score as margin; 10 rounds x 100 flows per half nearest the boundary, no identical flow twice.
Code: `ids/` (rules in AGENTS.md). Gate: `ruff check . && ruff format --check . && pytest -q`. Full run: `python -m ids.run` (~50 min), then `python scripts/slide_content.py`.
Data: data/UNSW_NB15_{training,testing}-set.csv, gitignored, MD5s in README. Official site, Zenodo, HF, Kaggle blocked here; GitHub mirrors work.
Deliverables: results/ (numbers + figures), docs/ppt-content.md (slide text only, no design; every number from results/), docs/assets/ (slide figures).

Paper sources: ScienceDirect, IEEE Xplore, MDPI.

## Default mode
Use `caveman` for chat replies, `ponytail` for code, and superpowers `test-driven-development`,
`systematic-debugging`, `verification-before-completion` for all code work. All in `.claude/skills/`.

## Token rules
- PDFs go in `papers/` (gitignored: publisher copyright). Never read a PDF whole into context.
- Extract once: `pdftotext -layout papers/X.pdf papers/txt/X.txt`, then grep/read only needed parts.
- Write one short summary per paper in `notes/X.md` (problem, dataset, method, features, accuracy, gaps).
- Later sessions read `notes/`, not PDFs.

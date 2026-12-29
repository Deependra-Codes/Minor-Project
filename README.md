# Network Intrusion Detection with Feature Selection (UNSW-NB15)

Minor project, CSE, IIIT Ranchi. Guide: Dr. Bharat Singh.

An intrusion detector trained on one day of traffic and tested on another meets a different traffic mix. This repo measures how much that costs on the **official** UNSW-NB15 split, fixes part of it without reading a test label, cuts false alarms further with a small analyst-feedback loop, measures the ceiling no model can pass, and shows that one header byte (the source TTL) decides most verdicts. Six classifiers, three feature-selection methods, label-free adaptation, analyst feedback, a zero-day test, a TTL-evasion test.

**Stack:** Python ≥ 3.10 · pandas · scikit-learn · XGBoost · matplotlib. No GPU.

---

## Run it

**1. Get the data.** Put the two official partition files in `data/`. Source: the [UNSW-NB15 page](https://research.unsw.edu.au/projects/unsw-nb15-dataset) (folder *Training and Testing Sets*). The copies used here came from GitHub mirrors. Trust the MD5, not the name: some mirrors swap the two file names, and many hold only Git LFS pointers.

| File | Rows | MD5 |
|---|---:|---|
| `UNSW_NB15_training-set.csv` | 175,341 | `e55caabaa6cd4a8f1c06a227bcfababc` |
| `UNSW_NB15_testing-set.csv` | 82,332 | `e0beea40262e46168cdb81476dbc27b4` |
| `KDDTrain+.txt` (optional) | 125,973 | `f5592a95d1d1428348dfa6ca9652a800` |
| `KDDTest+.txt` (optional) | 22,544 | `7c6d1b1af246690766394920d6b4c751` |

**2. Install and run** (about 50 minutes on a 10-core laptop). Needs Python 3.10 or newer. On macOS XGBoost also needs OpenMP: `brew install libomp`. `requirements.lock` holds the exact versions behind the committed `results/`:

```bash
pip install -r requirements.lock
pip install -e ".[dev]"
python -m ids.run --data data --out results
```

The first lines printed are the class counts. They must match:

| | Normal | Generic | Exploits | Fuzzers | DoS | Reconnaissance | Analysis | Backdoor | Shellcode | Worms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| train | 56,000 | 40,000 | 33,393 | 18,184 | 12,264 | 10,491 | 2,000 | 1,746 | 1,133 | 130 |
| test | 37,000 | 18,871 | 11,132 | 6,062 | 4,089 | 3,496 | 677 | 583 | 378 | 44 |

**3. Regenerate the slide text** (every number comes from `results/`):

```bash
python scripts/slide_content.py
```

---

## What it writes

| File | Contents |
|---|---|
| `results/improvement.csv` | The headline ladder for both tasks and both feature sets, cross-fitted so every test flow is scored by a pipeline that never read it |
| `results/bootstrap.csv` | Paired, class-stratified, family-wise intervals of each headline gain |
| `results/ladder_seeds.csv` | The ladder across three cross-fit split seeds, with and without ratio features |
| `results/corrector.csv` | The corrector learned from analyst labels alone: both tasks, with and without TTL, three split seeds |
| `results/corrector_rivals.csv` | The corrector against methods given the same labels, on UNSW-NB15 and NSL-KDD |
| `results/label_control.csv` | Control: keeping the detector or not, against chosen or random labels |
| `results/corrector_stress.csv` | Attempts to break it: shuffled labels, copied flows, TTL rewrite, no connection counters, fewer labels |
| `results/em_estimates.csv` | Each label-free estimate of the attack share, beside the true one |
| `results/group_sensitivity.csv` | The group prior shift for 1 to 16 groups |
| `results/model_choice.csv`, `feedback_choice.csv` | The model and the feedback settings, chosen on the training file alone |
| `results/ranking_stability.csv` | Nogueira stability of each ranking's top features across training subsamples |
| `results/feedback_curve.csv` | Scores after each round of 200 analyst labels, always on the same flows |
| `results/results.csv` | Every model on all features, and the feature-selection sweep |
| `results/ceiling.csv` | Best accuracy any model can reach, the macro-F1 bracket, and each class's best possible F1 |
| `results/per_class_f1_*.csv` | Per-class F1 of every model, for the error budget against the ceilings |
| `results/evasion.csv`, `ttl_sweep.csv` | Detection after rewriting the source TTL of every attack flow (rule values, and every value 0–255) |
| `results/ttl_free.csv`, `recall_ttl_free.csv` | The detector with all 42 features vs the 39 without TTL |
| `results/substitution.csv` | Detection after forging one feature (or the worst one plus another) to a typical normal value |
| `results/ttl_attribution.csv` | Why the false alarms happen: top pro-attack feature per false alarm, and whether 39 features still see the TTL |
| `results/zero_day.csv` | Each attack type held out of training: detection, false alarms, and the AUC against normal flows on the same TTL, with and without TTL features |
| `results/recall_gain_*.csv`, `per_class_recall_*.csv` | Per-class recall |
| `results/ranking_*.csv` | Feature order chosen by each selection method |
| `results/*.png` | Confusion matrices, per-class recall gain, selection curves, feedback, zero-day, conflict and TTL-sweep charts |

---

## Layout

```
ids/          data, models, adapt, ceiling, plots → metrics, selection → evasion, feedback → experiments, ladder → run
tests/        pytest on synthetic UNSW-shaped data, plus the import-boundary test
docs/         ppt-content.md (slide text and speaker notes) · assets/ (slide figures)
scripts/      slide_figures.py redraws docs/assets/ · slide_charts.py draws slide-sized charts into docs/assets/slides/ · slide_content.py fills docs/ppt-content.md from results/
notes/        summaries of the IDS papers the guide shared
```

## Before committing

```bash
ruff check . && ruff format --check . && pytest -q
```

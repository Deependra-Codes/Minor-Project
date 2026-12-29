# Slide Content: Minor Project Presentation

Content only. Each slide lists the exact text, the figure to place, and speaker notes. Layout, colours and fonts are left to whoever designs the deck.

Every number here comes from `results/*.csv`, produced by `python -m ids.run` on the official UNSW-NB15 split. Figures are in `results/` and `docs/assets/`.

---

## Slide 1: Title

- **Title:** Shift-Aware Network Intrusion Detection
- **Subtitle:** Feature selection, robustness to a one-byte evasion, and adaptation to traffic shift on the official UNSW-NB15 split
- Minor Project · Department of Computer Science & Engineering · IIIT Ranchi
- Guide: Dr. Bharat Singh, Assistant Professor
- Presented by: Deependra Singh (2023UG1029)

**Speaker notes:** Our project asks why intrusion detectors that look accurate still flood analysts with false alarms, and how much of that can be fixed. We answer it on UNSW-NB15, using its official train/test split.

---

## Slide 2: The problem in two numbers

- **Title:** Accurate on paper, noisy in practice
- **Big number 1:** 98.2% of attacks caught by a strong XGBoost detector
- **Big number 2:** 26.2% of normal traffic wrongly flagged as attack by the same detector
- **Line:** Missing all 44 Worms attacks in the test set costs only 0.05% accuracy, so accuracy hides rare attacks

**Speaker notes:** The detector catches almost every attack, but it also flags roughly one normal flow in four. In a real network, that buries the analyst in alerts. The second point is why we never report accuracy alone.

---

## Slide 3: Research questions

- **Title:** Five questions
- **RQ1:** Which of the 42 flow features does a detector need, and which can an attacker forge?
- **RQ2:** Why does a strong model still fail on the official test set?
- **RQ3:** How much can be recovered without a single test label?
- **RQ4:** How much does a small amount of analyst feedback add?
- **RQ5:** Can the detector catch an attack type it has never seen?

**Speaker notes:** RQ1 is the feature-selection question. RQ2 is diagnosis. RQ3 and RQ4 are the fixes. RQ5 tests the dynamic side of intrusion detection: attacks the model was never trained on.

---

## Slide 4: Dataset

- **Title:** UNSW-NB15: modern attacks, an official train/test split
- **Points:**
  - 175,341 training flows · 82,332 test flows · 42 features per flow
  - 9 attack types + Normal; Worms has only 130 training flows
  - Attacks are 68.1% of the training file but 55.1% of the test file
  - Built at the UNSW Canberra Cyber Range Lab (Moustafa & Slay, 2015)
- **Figure:** `docs/assets/class_distribution.png`

**Speaker notes:** The class mix changes between the two files. That change is a central theme of the project: a deployed detector always meets a different traffic mix than the one it was trained on.

---

## Slide 5: Literature review

- **Title:** Feature selection helps, but rare attacks remain unsolved

| Study | Approach | Reported result |
|---|---|---|
| Kasongo & Sun, 2020 (J. Big Data) | XGBoost feature importance + DT, ANN, kNN, LR, SVM | Decision Tree binary accuracy 88.13% → 90.85% |
| Yin et al., 2023 (J. Big Data) | Information gain + RF filter, then RFE with an MLP | 42 → 23 features; multiclass accuracy 82.25% → 84.24% |
| Sarhan et al., 2021 (arXiv) | Per-class evaluation of NIDS feature sets | Worms detected 5.26% of the time (F1 0.09); Backdoor F1 0.08 |
| Nguyen & Park, 2025 (Electronics) | Graph neural network with continual learning | 96.4% accuracy on UNSW-NB15 |

**Speaker notes:** These studies use different preprocessing and evaluation protocols, so their numbers are not directly comparable with ours. They show two things: feature selection helps, and rare classes like Worms and Backdoor stay nearly undetected.

---

## Slide 6: Research gap

- **Title:** What the studies we reviewed leave open
- **Gap 1:** Some pool the two official files and re-split them at random, which inflates scores
- **Gap 2:** Accuracy and weighted F1 hide the rare attack classes
- **Gap 3:** None separates model error from limits in the data itself
- **Gap 4:** None adapts the detector to the shifted traffic mix at test time
- **Gap 5:** Feature sets are judged on accuracy, never on whether an attacker can forge them

**Speaker notes:** Our contribution follows these gaps: the official protocol, per-class reporting, a measured ceiling, and two adaptation steps.

---

## Slide 7: Methodology

- **Title:** One pipeline, scored on flows it never read
- **Figure:** `docs/assets/pipeline.png`
- **Steps:**
  1. Load the official CSVs; drop the row id; encode protocol, service and state
  2. Choose the model on a 20% hold-out of the training file: XGBoost (10-class macro-F1 0.620, next HistGB-balanced 0.607)
  3. Keep 5-fold out-of-fold predictions and calibrate them: one temperature, one bias per class
  4. Group prior shift: a shallow tree on training labels defines 8 groups, and EM estimates each group's attack share from unlabelled test flows
  5. Rare-class bias: one offset per class, tuned on out-of-fold predictions reweighted to the estimated traffic mix
  6. Analyst feedback: 5 rounds of 200 flows, with query rule and weight chosen by simulation inside the training file
  7. Cross-fit scoring: the test file is cut into two random halves, and each half is scored by a pipeline that took its labels and traffic estimate from the other half

**Speaker notes:** Steps 2 to 5 use no test label: step 4 reads only unlabelled flows from the other half, as a deployed detector reads earlier traffic. Step 6 is the one place a person helps, and we count every label. Step 7 means no flow is scored by anything that read it, and every variant is scored on all 82,332 test flows.

---

## Slide 8: Experimental setup

- **Title:** Setup and metrics
- **Models:** Logistic Regression, Decision Tree, Random Forest, Histogram Gradient Boosting (plain and class-balanced), XGBoost
- **Feature selection:** ANOVA F-test, mutual information, Random-Forest importance; top 5, 10, 15, 20, 30 and all 42 features
- **Tasks:** binary (attack vs normal) and 10-class
- **Metrics:**
  - Detection rate = TP / (TP + FN): the share of attacks caught
  - False-alarm rate = FP / (FP + TN): the share of normal flows flagged
  - Macro-F1 = mean of the per-class F1 scores: every class counts equally
  - AUC, and false alarms at the baseline's detection rate: these separate a better detector from a moved threshold
- **Reproducibility:** fixed seed 42 · 3 cross-fit splits · paired bootstrap · exact library versions in `requirements.lock` · one command · a pytest suite · CPU only

**Speaker notes:** Attack is the positive class. We report macro-F1 because it gives Worms the same weight as Normal.

---

## Slide 9: Finding 1: a hard ceiling

- **Title:** Some attacks cannot be told apart from these features
- **Big number:** 93.60%: the highest 10-class accuracy any model can reach on the test file
- **Points:**
  - Many test flows are feature-for-feature identical to flows of another class
  - Share of each class's test flows with such a twin: Analysis 91% · Backdoor 90% · DoS 69% · Exploits 29% · Worms 2%
  - Where twins carry different labels, recall for one class can only rise at the expense of another
  - Worms is different: rare, but almost never identical to another class
- **Figure:** `results/conflict.png`

**Speaker notes:** We computed the best possible classifier: it answers each group of identical flows with the group's majority label. Even that classifier tops out at 93.60% accuracy. Its macro-F1 is only 0.765, because it maximises accuracy, not macro-F1: the best macro-F1 any classifier can reach lies between 0.785 and 0.788. Binary detection has no such limit: its ceiling is 99.99%.

---

## Slide 10: Finding 1b: the error budget

- **Title:** The data caps two classes; the rest is ours to win
- **Table (best possible F1 per class vs XGBoost, all 42 features, full test file):**

| Class | Best possible F1 | XGBoost F1 | Gap |
| --- | ---: | ---: | ---: |
| Analysis | 0.262 | 0.075 | 0.188 |
| Backdoor | 0.271 | 0.034 | 0.237 |
| DoS | 0.679 | 0.205 | 0.474 |
| Exploits | 0.845 | 0.710 | 0.135 |
| Fuzzers | 0.885 | 0.376 | 0.509 |
| Reconnaissance | 0.948 | 0.866 | 0.083 |
| Worms | 0.989 | 0.456 | 0.533 |
| Generic | 0.999 | 0.984 | 0.015 |
| Shellcode | 0.999 | 0.499 | 0.500 |
| Normal | 1.000 | 0.845 | 0.155 |

- **Points:**
  - Analysis and Backdoor cannot pass F1 0.262 and 0.271 on these features: those losses belong to the data
  - Fuzzers, DoS, Shellcode and Worms could reach F1 0.885, 0.679, 0.999 and 0.989, but XGBoost reaches 0.376, 0.205, 0.499 and 0.456: those gaps come from the model and the traffic shift, not from twins
- **Footnote:** each class's best F1 is reached on its own; they cannot all be reached at once

**Speaker notes:** This turns the ceiling into a to-do list. Where the gap is small, no method can help. Where it is large, it is worth working on, and the next slides go after exactly those classes.

---

## Slide 11: Finding 2: why the false alarms happen

- **Title:** The detector learned the testbed, and normal traffic changed
- **Table:**

| Source TTL (sttl) | Attack share in training file | Attack share in test file |
| --- | ---: | ---: |
| 0 | 9.6% | 5.8% |
| 31 | 0.0% | 0.0% |
| 62 | 87.7% | 60.2% |
| 254 | 90.2% | 72.2% |

- **Points:**
  - Source TTL is set by the sending host's operating system and network path, not by the attack; yet two of our three selection methods rank it the most useful feature for attack detection
  - Of 37,000 normal test flows, 9,693 are flagged; 73% of those are read as Fuzzers
  - Among the 10 nearest training flows of each false alarm, 70% are attacks; for correctly passed normal flows, 10%
  - Attack-host TTLs (62, 254) carry 99.8% of test attacks, but also 51.8% of test normal flows, against 23.9% in training
  - The same model flags 31.2% of normal flows on those TTLs in held-out training data, and 50.5% on the test file
- **Takeaway:** most false alarms sit where the training file itself says "attack"

**Speaker notes:** A better classifier alone cannot remove these false alarms: the training data labels that region of feature space as attack, while the test data labels much of it normal. Nor is it only a change in the traffic mix. A fixed rule's false-alarm rate on a group does not change when only the class mix changes, yet ours rises from 31.2% to 50.5%, so the normal traffic itself differs between the files.

---

## Slide 12: Finding 3: one byte blinds the detector

- **Title:** One header byte decides most verdicts
- **Figure:** `results/ttl_sweep.png`
- **Points:**
  - Rewriting the source TTL of every attack flow to 31, the TTL of 70.5% of normal training flows, drops XGBoost detection from 98.2% to 0.23%, and class-balanced HistGB from 96.8% to 0.15%; no attack type stays above 1.1%
  - The sweep over all 256 source TTLs reads the model's split points: only 11 TTL values occur in training, and detection takes just 8 distinct values, in three bands:
    - every TTL from 0 to 61: at most 0.23% of attacks detected (XGBoost), 0.15% (HistGB)
    - the testbed's own attack TTLs (62, 254): at least 98.3% (XGBoost), 96.4% (HistGB)
    - every other TTL above 62: typically 77.3% (range 73.6% to 95.9%) (XGBoost), typically 64.8% (range 64.6% to 69.6%) (HistGB)
  - So the all-feature models lean on which TTLs the testbed's attack machines used: the 39 other features, left untouched by the rewrite, detect 97.9% of attacks on their own (slide 15)
  - The other normal TTLs from the same training rule: 64: 77.3%
  - Source TTL is the top pro-attack feature for 96% of the 9,693 false alarms; 99.98% of them carry an attack-host TTL (62, 254)
- **Footnote:** feature-space simulation: recorded flows are edited, no traffic is regenerated; an attacker sets the initial TTL, while the TTL seen at a sensor also depends on the hop count. `ct_state_ttl`, which UNSW-NB15 derives from the connection state and both TTLs, is re-derived after every edit by a rule learned from the training file (it reproduces 99.83% of the test file's values). For TTL values absent from training the rule extrapolates and cannot be checked; 31 is not one of them

**Speaker notes:** This evasion is not new. Flood et al. (EuroS&P 2024) report that Protocol and TTL alone separate UNSW-NB15's classes with 98% accuracy, and they build a trivial heuristic attack with perfect adversarial accuracy on it. On the official split a model given only the source TTL reaches 76.63% accuracy, at 99.9% detection and 51.8% false alarms. What we add is the size of the effect on a strong detector, the measured cost of removing TTL, and the link to the false alarms of slide 11.

---

## Slide 13: Results 1: baselines

- **Title:** No single model wins
- **Table (all 42 features, full test file):**

| Model | Binary accuracy | Binary false alarms | Binary detection | 10-class accuracy | 10-class macro-F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| LogReg | 80.34% | 39.8% | 96.8% | 67.06% | 0.322 |
| DecisionTree | 86.31% | 25.3% | 95.8% | 73.30% | 0.496 |
| RandomForest | 87.18% | 26.9% | 98.7% | 75.52% | 0.469 |
| HistGB | 87.31% | 26.6% | 98.7% | 75.97% | 0.452 |
| HistGB-balanced | 91.18% | 15.7% | 96.8% | 67.69% | 0.502 |
| XGBoost | 87.23% | 26.2% | 98.2% | 76.16% | 0.505 |

- **Points:**
  - Binary: class balancing cuts HistGB's false alarms from 26.6% to 15.7%, and detection from 98.7% to 96.8%; no labels needed
  - XGBoost is the base for the rest of the project because it wins on a hold-out of the training file (10-class macro-F1 0.620, next HistGB-balanced 0.607), not because of test scores; class balancing raises 10-class false alarms to 40.4%
  - Bar to clear: a model given only the source TTL detects 99.9% of attacks at 51.8% false alarms

**Speaker notes:** Class balancing makes a model assume a 50/50 traffic mix, which moves its decision threshold: false alarms fall, and detection falls with them. It is the same trade the label-free steps make on slide 16, so we compare methods at matched detection there.

---

## Slide 14: Results 2: feature selection

- **Title:** 10 features come close to 42 for 10-class, not for binary
- **Points:**
  - Top 10 features by mutual information: 10-class macro-F1 0.432, accuracy 76.02%
  - All 42 features: macro-F1 0.436 to 0.451, accuracy 75.46% to 76.01% (the spread comes from feature order alone)
  - The 10 features: `sbytes`, `smean`, `sload`, `dbytes`, `rate`, `dmean`, `dur`, `ct_dst_sport_ltm`, `ct_srv_dst`, `ct_state_ttl`. The list includes TTL fields: ct_state_ttl
  - Binary, same 10 features: false alarms 29.3% against 26.6% with all 42, accuracy 85.92% against 87.31%
  - Rankings use all 175,341 training rows; their top-5 sets are stable across 20 training subsamples (Nogueira stability: anova f 1.00 · mutual info 0.94 · rf importance 0.86)
  - At 10 features the method matters: ANOVA F-test 0.280 · mutual information 0.432 · Random-Forest importance 0.428
- **Figure:** `results/selection_multiclass.png`

**Speaker notes:** Fewer features mean less to collect per flow and a model that is easier to explain. ANOVA's top 10: `ct_dst_sport_ltm`, `ct_dst_src_ltm`, `ct_srv_dst`, `ct_src_dport_ltm`, `ct_srv_src`, `ct_dst_ltm`, `sttl`, `ct_src_ltm`, `ct_state_ttl`, `state`. We pick the smallest feature count within 0.01 macro-F1 of the weakest all-feature run, and that comparison is itself made on the test file, so treat it as description, not a tuned choice.

---

## Slide 15: Results 2b: feature selection for robustness

- **Title:** Dropping three TTL fields removes the evasion at little cost
- **Table (binary XGBoost unless stated, full test file):**

|  | All 42 features | 39 features, no TTL |
| --- | ---: | ---: |
| Attacks detected | 98.2% | 97.9% |
| False alarms | 26.2% | 26.6% |
| 10-class macro-F1 (XGBoost) | 0.505 | 0.493 |
| Detected after TTL := 31 | 0.2% | 97.9% |
| Worst single forged feature | `sttl`: 0.2% | `ackdat`: 80.3% |
| Worst forged pair | `sttl+sinpkt`: 0.0% | `ackdat+dload`: 54.5% |

- **Points:**
  - Without the three TTL fields the detector is immune to the TTL rewrite by construction; the forgery rows show what an attacker would have to forge instead
  - False alarms do not fall (26.2% with TTL, 26.6% without): the other 39 features still recognise the testbed's attack hosts (AUC 0.999)
  - Without TTL, 51.0% of normal flows that carry an attack-host TTL are flagged, against 0.4% of the other normal flows
  - After adaptation and analyst feedback the 39-feature pipeline reaches binary false alarms 14.3% at detection 96.9% and 10-class macro-F1 0.564, against 15.8%, 97.4% and 0.578 with all 42 features

**Speaker notes:** Feature selection is usually judged on accuracy alone. Here the question is what an attacker can forge. Removing TTL costs little and removes the one-byte evasion, but it does not remove the false alarms by itself, because the testbed's fingerprint is spread across many features. The robustness claim is limited to this rewrite: a sender also controls other fields, as the forgery rows show.

---

## Slide 16: Results 3: the improvement

- **Title:** Analyst labels improve the detector; label-free steps move its threshold
- **Table (all 82,332 test flows, each scored by a pipeline that never read it):**

| Variant | Binary accuracy | Binary false alarms | Binary detection | 10-class accuracy | 10-class macro-F1 | 10-class false alarms |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| XGBoost baseline | 87.23% | 26.2% | 98.2% | 76.16% | 0.505 | 24.3% |
| + global prior shift, uncalibrated (no labels) | 88.10% | 23.8% | 97.8% | 77.34% | 0.509 | 21.0% |
| + global prior shift, calibrated (no labels) | 88.43% | 22.8% | 97.6% | 77.32% | 0.513 | 21.0% |
| + group prior shift, calibrated (no labels) | 90.14% | 17.7% | 96.5% | 79.64% | 0.516 | 13.7% |
| + rare-class bias (no labels) | 87.54% | 25.3% | 98.0% | 73.25% | 0.537 | 29.8% |
| + group shift + rare-class bias (no labels) | 90.54% | 16.4% | 96.2% | 77.84% | 0.548 | 16.7% |
| + analyst feedback | 88.79% | 23.5% | 98.8% | 78.63% | 0.532 | 22.2% |
| + analyst feedback + group shift | 91.02% | 17.1% | 97.7% | 81.31% | 0.542 | 14.1% |
| + analyst feedback + group shift + rare-class bias | 91.47% | 15.8% | 97.4% | 79.55% | 0.578 | 17.2% |
| + analyst feedback + label offset | 93.34% | 7.5% | 94.0% | 83.11% | 0.545 | 8.1% |
| + analyst feedback + label offset + rare-class bias | 93.34% | 7.5% | 94.0% | 79.96% | 0.578 | 14.2% |
| control: random analyst labels instead | 87.46% | 25.9% | 98.4% | 77.62% | 0.525 | 22.8% |

- **Table (same variants, threshold-free):**

| Variant | Binary AUC | Binary false alarms at baseline detection | 10-class AUC | 10-class false alarms at baseline detection |
| --- | ---: | ---: | ---: | ---: |
| XGBoost baseline | 0.983 | 26.2% | 0.981 | 23.5% |
| + global prior shift, uncalibrated (no labels) | 0.983 | 26.2% | 0.981 | 23.5% |
| + global prior shift, calibrated (no labels) | 0.983 | 26.2% | 0.982 | 23.2% |
| + group prior shift, calibrated (no labels) | 0.982 | 26.5% | 0.981 | 23.7% |
| + rare-class bias (no labels) | 0.983 | 26.2% | 0.980 | 24.7% |
| + group shift + rare-class bias (no labels) | 0.982 | 26.9% | 0.980 | 24.0% |
| + analyst feedback | 0.987 | 18.9% | 0.987 | 15.5% |
| + analyst feedback + group shift | 0.987 | 20.3% | 0.986 | 16.7% |
| + analyst feedback + group shift + rare-class bias | 0.987 | 20.4% | 0.986 | 17.2% |
| + analyst feedback + label offset | 0.987 | 19.2% | 0.987 | 15.4% |
| + analyst feedback + label offset + rare-class bias | 0.987 | 19.2% | 0.984 | 17.3% |
| control: random analyst labels instead | 0.985 | 24.6% | 0.986 | 17.5% |

- **Table (correcting traffic shift with the analyst's own labels; same 2,000 labels, mean of 3 cross-fit splits):**

| Task | Setup | Accuracy | Macro-F1 | False alarms | Detection |
| --- | ---: | ---: | ---: | ---: | ---: |
| Binary | XGBoost baseline | 87.2% | 0.866 | 26.2% | 98.2% |
| Binary | Feedback + group shift + class bias | 91.6% | 0.914 | 15.5% | 97.3% |
| Binary | Feedback + label offset | 93.4% | 0.933 | 7.6% | 94.2% |
| Binary | The same, with ratio features | 93.1% | 0.930 | 7.9% | 94.0% |
| 10-class | XGBoost baseline | 76.2% | 0.505 | 24.3% | 97.2% |
| 10-class | Feedback + group shift + class bias | 78.5% | 0.577 | 19.7% | 97.1% |
| 10-class | Feedback + label offset | 80.3% | 0.583 | 14.8% | 96.2% |
| 10-class | The same, with ratio features | 80.3% | 0.590 | 15.6% | 96.3% |

  - Each queried flow is predicted before the analyst labels it. Comparing the two gives one offset for the attack score, at no extra label cost
  - The offset replaces the EM estimate of the attack share. It lowers false alarms and gives up some detection

- **Before the offset, 10-class (mean of 3 cross-fit splits):** macro-F1 0.505 → 0.577 (range 0.575 to 0.579), false alarms 24.3% → 19.7% (range 17.2% to 22.4%)
- **Before the offset, binary (mean of 3 splits):** false alarms 26.2% → 15.5% (range 14.5% to 16.1%), detection 98.2% → 97.3% (range 97.2% to 97.4%)
- **No labels at all (mean of 3 splits):** binary false alarms 16.0% (range 15.1% to 16.5%) at detection 96.1% (range 95.8% to 96.2%); 10-class macro-F1 0.547 (range 0.546 to 0.548)
- **Cost:** 1,000 analyst labels per half, 2,000 in all, 2.4% of the test file
- **Figure:** `results/feedback.png`

**Speaker notes:** Read the second table first. Prior shift and class bias leave the AUC where it was, and at the baseline's detection they do not reduce false alarms: binary 26.2% at baseline, 26.9% after them. They choose a different point on the same curve. Analyst labels raise the AUC from 0.983 to 0.987 and cut false alarms at matched detection to 18.9%, and the random-label control shows the choice of flows matters: at matched detection, 24.6% false alarms with random labels against 18.9%. Binary false alarms by round, labels only: 26.2% → 25.9% → 25.3% → 24.5% → 24.2% → 23.5%. Query rule and weight came from the training-file simulation: margin at weight 1 for binary, balanced at weight 5 for 10-class. Even the true group shares would only reach 10.0% false alarms at 94.3% detection.

---

## Slide 17: Results 4: rare classes

- **Title:** Rare attacks become visible
- **Table (10-class recall, baseline vs final):**

| Class | Baseline recall | Final recall |
| --- | ---: | ---: |
| Backdoor | 0.070 | 0.343 |
| Analysis | 0.114 | 0.047 |
| DoS | 0.130 | 0.550 |
| Worms | 0.409 | 0.705 |
| Fuzzers | 0.543 | 0.632 |
| Normal | 0.757 | 0.828 |
| Reconnaissance | 0.808 | 0.810 |
| Shellcode | 0.831 | 0.788 |
| Exploits | 0.831 | 0.624 |
| Generic | 0.972 | 0.977 |

- **Figure:** `results/recall_gain_multiclass.png`

**Speaker notes:** Worms rises from 0.409 to 0.705, DoS from 0.130 to 0.550. Exploits falls from 0.831 to 0.624: with identical twins across classes (slide 9), raising some classes' recall must lower others'. Analysis (0.114 to 0.047) and Backdoor (0.070 to 0.343) trade recall: about 90% of their flows are twins, so these two values are not stable. Worms has only 44 test flows.

---

## Slide 18: Results 5: never-seen attack types

- **Title:** Never-seen attacks are flagged, and the controls set the limit
- **Table (binary HistGB, one attack type removed from training each time):**

| Held out | Test flows | Detected, seen | Detected, never seen | False alarms then | Never seen, no TTL | AUC vs same-TTL normals |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Fuzzers | 6,062 | 91.6% | 41.3% | 5.7% | 39.8% | 0.780 |
| Analysis | 677 | 96.3% | 93.1% | 24.8% | 94.7% | 0.985 |
| Exploits | 11,132 | 99.5% | 98.3% | 25.1% | 97.7% | 0.969 |
| Shellcode | 378 | 99.5% | 99.5% | 26.3% | 99.2% | 0.964 |
| Reconnaissance | 3,496 | 99.9% | 99.7% | 26.1% | 99.4% | 0.944 |
| DoS | 4,089 | 99.9% | 99.7% | 26.3% | 99.5% | 0.994 |
| Generic | 18,871 | 100.0% | 99.7% | 26.1% | 77.3% | 0.940 |
| Backdoor | 583 | 100.0% | 100.0% | 26.1% | 99.8% | 0.997 |
| Worms | 44 | 100.0% | 100.0% | 26.4% | 100.0% | 0.987 |

- **Points:**
  - 8 of 9 held-out attack types are still detected at 90% or more, but those detectors also flag up to 26.4% of normal flows
  - A rule that reads only the TTL scores AUC 0.5 inside one TTL value. Against normal flows on the same attack-host TTL, held-out attacks score AUC 0.780 to 0.997, so the detectors use more than the TTL
  - Without TTL fields, 7 of 9 types stay at 90% or more; the hardest type with TTL is Fuzzers (41.3%, with 5.7% false alarms)
- **Footnote:** a TTL value is not a host; the files hold no addresses, so what remains may still include other traits of the testbed
- **Figure:** `results/zero_day.png` · concept: `docs/assets/zero_day.png`

**Speaker notes:** We do not claim zero-day detection in general. Flood et al. conclude that, "without modification, UNSW NB15 is unsuitable for evaluating the ability of classifiers to generalise between attack categories." What we can say is narrower: the held-out types are separated from normal flows that share their TTL, which a TTL rule alone cannot do. When Fuzzers is held out, both its detection and the false alarms collapse together, which matches slide 11: those false alarms are read as Fuzzers.

---

## Slide 19: Results 6: how sure are these numbers

- **Title:** Every headline gain has an interval and a seed range
- **Table (change from the XGBoost baseline; paired bootstrap, 10,000 class-stratified resamples, family-wise over 24 comparisons):**

| Task | Features | Pipeline | Macro-F1 change | False-alarm change (pts) | Detection change (pts) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Binary | All 42 | no labels | +0.037 [+0.034, +0.039] | -9.8 [-10.3, -9.3] | -2.0 [-2.2, -1.8] |
| Binary | All 42 | with analyst labels | +0.046 [+0.043, +0.049] | -10.4 [-10.9, -9.9] | -0.8 [-1.0, -0.6] |
| Binary | 39, no TTL | no labels | +0.047 [+0.044, +0.050] | -13.1 [-13.7, -12.6] | -3.0 [-3.2, -2.7] |
| Binary | 39, no TTL | with analyst labels | +0.054 [+0.051, +0.057] | -12.3 [-12.9, -11.8] | -1.0 [-1.2, -0.8] |
| 10-class | All 42 | no labels | +0.043 [+0.028, +0.064] | -7.6 [-8.2, -7.1] | -2.3 [-2.5, -2.0] |
| 10-class | All 42 | with analyst labels | +0.073 [+0.055, +0.093] | -7.1 [-7.7, -6.6] | -0.4 [-0.6, -0.1] |
| 10-class | 39, no TTL | no labels | +0.044 [+0.026, +0.065] | -5.7 [-6.1, -5.3] | -1.5 [-1.7, -1.3] |
| 10-class | 39, no TTL | with analyst labels | +0.071 [+0.050, +0.093] | -5.9 [-6.4, -5.5] | +0.4 [+0.1, +0.6] |

- **Across 3 random cross-fit splits (final pipeline):** binary false alarms 15.5% (range 14.5% to 16.1%) · 10-class macro-F1 0.577 (range 0.575 to 0.579) · 10-class false alarms 19.7% (range 17.2% to 22.4%)
- **EM estimates of the test attack share:** training 68.1% · uncalibrated 63.6% · calibrated 63.3% · per group 61.4% · true value 55.1%
- **Group count (no labels, full ladder uses 8, fixed in advance):**

| Groups k | Binary false alarms | Binary detection | 10-class macro-F1 |
| --- | ---: | ---: | ---: |
| 1 | 22.8% | 97.6% | 0.513 |
| 2 | 13.8% | 95.6% | 0.522 |
| 4 | 16.0% | 96.5% | 0.522 |
| 8 | 17.7% | 96.5% | 0.516 |
| 16 | 17.4% | 96.4% | 0.517 |

**Speaker notes:** The bootstrap covers the sampling of test flows, and the seed range covers our own random splits. 10-class false alarms move more across splits than the bootstrap suggests, so quote the range. The ladder on slide 16 is one of these splits. EM stops well short of the true attack share, consistent with normal flows in the test file looking more attack-like than in training. Results change with the number of groups, which is why we show every value we tried.

---

## Slide 20: Results 7: the corrector

- **Title:** A small model that learns only what changed
- **Table (the same number of labels, 2,000, for every row that uses labels; mean of 3 cross-fit splits):**

| Task | Setup | Accuracy | Macro-F1 | False alarms | Detection | AUC |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Binary | XGBoost, no labels | 87.2% | 0.866 | 26.2% | 98.2% | 0.983 |
| Binary | Feedback + group shift + class bias | 91.6% | 0.914 | 15.5% | 97.3% | 0.987 |
| Binary | Corrector, features: All 42 | 96.5% | 0.965 | 2.7% | 95.9% | 0.994 |
| Binary | Corrector, features: 39, no TTL | 96.3% | 0.962 | 3.1% | 95.8% | 0.993 |
| 10-class | XGBoost, no labels | 76.2% | 0.505 | 24.3% | 97.2% | 0.981 |
| 10-class | Feedback + group shift + class bias | 78.5% | 0.577 | 19.7% | 97.1% | 0.985 |
| 10-class | Corrector, features: All 42 | 85.1% | 0.600 | 3.5% | 96.1% | 0.994 |
| 10-class | Corrector, features: 39, no TTL | 84.4% | 0.596 | 4.7% | 96.1% | 0.993 |

- **Table (10-class F1 per class; corrector: mean of 3 splits):**

| Class | XGBoost, no labels | Earlier pipeline, one split | Corrector, features: All 42 | Corrector, features: 39, no TTL |
| --- | ---: | ---: | ---: | ---: |
| Analysis | 0.075 | 0.043 | 0.092 | 0.121 |
| Backdoor | 0.034 | 0.107 | 0.046 | 0.056 |
| DoS | 0.205 | 0.456 | 0.406 | 0.403 |
| Exploits | 0.710 | 0.715 | 0.719 | 0.707 |
| Fuzzers | 0.376 | 0.480 | 0.642 | 0.637 |
| Generic | 0.984 | 0.985 | 0.984 | 0.984 |
| Normal | 0.845 | 0.887 | 0.959 | 0.953 |
| Reconnaissance | 0.866 | 0.863 | 0.862 | 0.861 |
| Shellcode | 0.499 | 0.587 | 0.591 | 0.585 |
| Worms | 0.456 | 0.653 | 0.703 | 0.653 |

- **How it works:** the trained detector stays fixed. A shallow model, fitted only on the flows the analyst labelled, moves its attack score. The 10-class model still names the attack
- **Our recommended detector uses 39 features, without TTL:** binary false alarms 3.1% at detection 95.8%, macro-F1 0.962; 10-class macro-F1 0.596

**Speaker notes:** Refitting on 175,341 training rows gives the analyst's labels very little say. The corrector sees only those labels, so it learns how live traffic differs from training. The gain is in the ranking as well as the threshold: AUC rises. We recommend the 39-feature version although it scores slightly lower, because the next slide shows what an attacker can do to the 42-feature one.

---

## Slide 21: Results 8: we tried to break it

- **Title:** Fair rivals, a second dataset, and an attacker
- **Table (every method gets the same number of labels; mean of 3 splits):**

| Dataset | Labels | Method | Accuracy | Macro-F1 | False alarms | Detection | AUC |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| UNSW-NB15 | 0 | trained model, no labels | 87.2% | 0.867 | 26.1% | 98.1% | 0.983 |
| UNSW-NB15 | 2,000 | random labels only | 94.3% | 0.943 | 6.2% | 94.8% | 0.987 |
| UNSW-NB15 | 2,000 | refit, heavy labels + offset | 94.9% | 0.949 | 6.0% | 95.7% | 0.991 |
| UNSW-NB15 | 2,000 | corrector | 96.5% | 0.965 | 2.7% | 95.9% | 0.994 |
| NSL-KDD | 0 | trained model, no labels | 79.5% | 0.795 | 2.9% | 66.3% | 0.970 |
| NSL-KDD | 2,000 | random labels only | 97.3% | 0.973 | 3.9% | 98.3% | 0.996 |
| NSL-KDD | 2,000 | refit, heavy labels + offset | 96.4% | 0.963 | 3.6% | 96.4% | 0.988 |
| NSL-KDD | 2,000 | corrector | 97.4% | 0.973 | 4.7% | 98.9% | 0.983 |
| NSL-KDD | 540 | random labels only | 95.0% | 0.949 | 7.3% | 96.8% | 0.987 |
| NSL-KDD | 540 | refit, heavy labels + offset | 92.9% | 0.928 | 3.1% | 89.8% | 0.982 |
| NSL-KDD | 540 | corrector | 95.7% | 0.956 | 6.3% | 97.2% | 0.979 |

- **Table (UNSW-NB15, binary, one split):**

| Features | Check | Accuracy | Macro-F1 | False alarms | Detection | AUC |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 42, all | clean | 96.5% | 0.964 | 2.7% | 95.8% | 0.994 |
| 42, all | no copies of labelled flows | 96.5% | 0.965 | 2.6% | 95.8% | 0.994 |
| 42, all | analyst labels shuffled | 84.0% | 0.829 | 34.4% | 98.9% | 0.980 |
| 42, all | attacker rewrites source TTL after labelling | 43.8% | 0.306 | 2.7% | 0.2% | 0.521 |
| 39, no TTL | clean | 96.2% | 0.962 | 3.3% | 95.8% | 0.993 |
| 39, no TTL | no copies of labelled flows | 96.2% | 0.962 | 3.3% | 95.8% | 0.993 |
| 39, no TTL | analyst labels shuffled | 84.6% | 0.837 | 32.4% | 98.5% | 0.977 |
| 39, no TTL | attacker rewrites source TTL after labelling | 96.2% | 0.962 | 3.3% | 95.8% | 0.993 |
| 39, no TTL | 100 labels in all | 93.2% | 0.932 | 4.8% | 91.6% | 0.984 |
| 39, no TTL | 200 labels in all | 94.0% | 0.939 | 4.1% | 92.4% | 0.986 |
| 39, no TTL | 400 labels in all | 94.9% | 0.949 | 4.1% | 94.2% | 0.989 |
| 39, no TTL | 1000 labels in all | 95.7% | 0.956 | 4.0% | 95.4% | 0.992 |
| 30, no TTL, no connection counters | clean | 93.4% | 0.934 | 3.8% | 91.1% | 0.983 |
| 30, no TTL, no connection counters | no copies of labelled flows | 93.6% | 0.935 | 3.8% | 91.4% | 0.984 |
| 30, no TTL, no connection counters | analyst labels shuffled | 84.0% | 0.831 | 33.3% | 98.2% | 0.978 |
| 30, no TTL, no connection counters | attacker rewrites source TTL after labelling | 93.4% | 0.934 | 3.8% | 91.1% | 0.983 |

- "Trained model" here is the mean of three XGBoosts, the corrector's starting point, so it differs slightly from the single XGBoost on slide 20

- With all 42 features, an attacker who rewrites the source TTL after labelling cuts detection to 0.2%. Without TTL the rewrite does nothing
- Without TTL and without connection counters: macro-F1 0.934, false alarms 3.8%, detection 91.1%. Part of the gain depends on those counters

**Speaker notes:** A simple model trained on random analyst labels alone is a strong rival, so it belongs in the table. On UNSW-NB15 the corrector beats it. On NSL-KDD, used with no re-tuning, the corrector beats the trained detector by a wide margin, but random labels alone do about as well at the larger budget. Shuffling the analyst's labels destroys the gain, and removing flows identical to a labelled one does not.

---

## Slide 22: Conclusion

- **Title:** What this project shows
- Only analyst labels improve the detector itself; label-free steps only move the threshold. In the earlier pipeline labels raise binary AUC 0.983 → 0.987; with the corrector it reaches 0.993
- False alarms are more than a traffic-mix change: on attack-host TTLs the same model flags 31.2% of normal flows in training data and 50.5% in the test file
- Some classes have a hard ceiling: no model passes 93.60% 10-class accuracy or about 0.788 macro-F1, and Analysis and Backdoor are capped near F1 0.262 and 0.271
- One header byte decides most verdicts: rewriting the source TTL hides all but 0.23% of attacks from XGBoost; a 39-feature detector resists that rewrite and, after adaptation, reaches 10-class macro-F1 0.564
- The corrector, 39 features, 2,000 analyst labels, against XGBoost with none: binary false alarms 26.2% → 3.1%, macro-F1 0.866 → 0.962; 10-class macro-F1 0.505 → 0.596
- The earlier pipeline, 10-class (3 splits): macro-F1 0.505 → 0.577 (range 0.575 to 0.579), false alarms 24.3% → 19.7% (range 17.2% to 22.4%), Worms recall 0.409 → 0.705
- 10 features come close to 42 for 10-class macro-F1, not for binary false alarms

**Speaker notes:** The practical message for a security team: measure the ceiling first, check whether a gain survives at matched detection, and spend analyst time on the flows the model is least sure about.

---

## Slide 23: Limitations and next steps

- **Title:** Limitations and next steps
- Both datasets come from testbeds. On NSL-KDD the corrector beats the trained detector, but random labels alone match it at the larger budget (slide 21)
- The corrector relies partly on connection counters, which behave differently in the test file (slide 21)
- Several methods were scored on the test file during the project. The corrector's design was fixed on training data before its first test score; the 39-feature recommendation was made later, for security, and scores slightly lower
- Analyst feedback is simulated with the true test labels
- The corrector does not help every attack type: against XGBoost, 10-class F1 falls for Exploits, Reconnaissance; against the earlier pipeline, for Backdoor, DoS, Exploits, Generic, Reconnaissance, Shellcode (slide 20)
- 3 cross-fit splits only; 10-class false alarms range across them (19.7% (range 17.2% to 22.4%))
- The group count is fixed by hand, and results move with it (slide 19)
- The idea of grouping came from studying TTL false alarms on the test file. The groups themselves come from training labels, and the earlier TTL rule and round size were also set after looks at the test file
- The TTL rewrite is a feature-space simulation, and the forgery test changes at most two features without checking that the forged flow still works as an attack
- The files hold no addresses or times, so host-held-out and time-ordered tests are impossible, and the test file is sorted into label blocks, so a stream cannot be built from row order
- Next, for the major project: real network traffic, a drift alarm on real traffic, constrained adversarial flows, and more split seeds

**Speaker notes:** These are honest limits, not hidden ones. Each next step extends the same pipeline.

---

## Slide 24: References

1. N. Moustafa and J. Slay, "UNSW-NB15: A comprehensive data set for network intrusion detection systems (UNSW-NB15 network data set)," in *Proc. MilCIS*, 2015.
2. S. M. Kasongo and Y. Sun, "Performance analysis of intrusion detection systems using a feature selection method on the UNSW-NB15 dataset," *Journal of Big Data*, vol. 7, art. 105, 2020.
3. Y. Yin *et al.*, "IGRF-RFE: A hybrid feature selection method for MLP-based network intrusion detection on UNSW-NB15 dataset," *Journal of Big Data*, vol. 10, 2023.
4. M. Sarhan, S. Layeghy and M. Portmann, "Towards a standard feature set for network intrusion detection system datasets," arXiv:2101.11315, 2021.
5. T.-T. Nguyen and M. Park, "EL-GNN: A continual-learning-based graph neural network for task-incremental intrusion detection systems," *Electronics*, vol. 14, art. 2756, 2025.
6. M. Saerens, P. Latinne and C. Decaestecker, "Adjusting the outputs of a classifier to new a priori probabilities: a simple procedure," *Neural Computation*, vol. 14, no. 1, 2002.
7. T. Chen and C. Guestrin, "XGBoost: A scalable tree boosting system," in *Proc. ACM SIGKDD*, 2016.
8. B. Settles, "Active learning literature survey," Computer Sciences Technical Report 1648, University of Wisconsin–Madison, 2009.
9. R. Flood, G. Engelen, D. Aspinall *et al.*, "Bad design smells in benchmark NIDS datasets," in *Proc. IEEE European Symposium on Security and Privacy (EuroS&P)*, 2024, pp. 658–675.
10. A. Alexandari, A. Kundaje and A. Shrikumar, "Maximum likelihood with bias-corrected calibration is hard-to-beat at label shift adaptation," in *Proc. ICML*, 2020.
11. S. Nogueira, K. Sechidis and G. Brown, "On the stability of feature selection algorithms," *Journal of Machine Learning Research*, vol. 18, no. 174, 2018.
12. D. Arp *et al.*, "Dos and don'ts of machine learning in computer security," in *Proc. USENIX Security*, 2022.
13. M. Tavallaee, E. Bagheri, W. Lu and A. A. Ghorbani, "A detailed analysis of the KDD CUP 99 data set," in *Proc. IEEE Symposium on Computational Intelligence for Security and Defense Applications (CISDA)*, 2009.

---

## Slide 25: Thank you

- **Title:** Thank you
- Questions and suggestions are welcome

---

## Viva preparation (for the team, not a slide)

**Why UNSW-NB15 and not NSL-KDD?** NSL-KDD derives from 1998–99 traffic. UNSW-NB15 has modern attacks and an official train/test split.

We use NSL-KDD only as a second check of the corrector, with no re-tuning.

**Why not deep learning?** The question is which features matter and why the errors happen. Tree ensembles are strong on tabular data, train in minutes on a CPU, and stay explainable.

**Why is class-balanced HistGB so good at binary?** Balancing assumes a 50/50 mix, so it moves the threshold. False alarms fall from 26.6% to 15.7%, and detection falls from 98.7% to 96.8%. It is a different operating point, not a better detector.

**Class-balanced HistGB is almost as good at binary, so why the pipeline?** It reaches 15.7% false alarms at 96.8% detection with no labels, close to the earlier pipeline at 15.5% (range 14.5% to 16.1%) and 97.3% (range 97.2% to 97.4%). The corrector is well ahead of both, at 3.1% and 95.8%. The earlier pipeline's clear gain is the 10-class task: macro-F1 0.577 (range 0.575 to 0.579) against 0.502, false alarms 19.7% (range 17.2% to 22.4%) against 40.4%.

**Is the prior shift cheating?** No. EM reads only unlabelled flows from the other half of the test file, and no flow is scored by a pipeline that read it. It does assume batches of earlier traffic exist.

**Is the analyst feedback cheating?** It uses 1,000 test labels per half, 2,000 in all, which we count and report. Labels come from one half and scores from the other, so the scored flows are random, not the easy ones left over. A random-label control is in the table.

**Would a simple model trained on the same labels do as well?** We tested it (slide 21). On UNSW-NB15 the corrector is clearly better. On NSL-KDD the two are level at the larger budget.

**Can we compare this with published accuracy on UNSW-NB15?** Not directly. Most papers use no labels from the test period. Our fair comparison is against methods given the same labels.

**Did you tune on the test file?** The corrector's design was chosen by simulation inside the training file and fixed before it was scored. We say openly that earlier methods had also been scored on this test file.

**What is the ceiling?** If two flows have identical features but different labels, no model can get both right. Answering each identical group with its majority label gives the best possible score: 93.60% accuracy for 10 classes.

**Is the TTL finding new?** No. Flood et al. (2024) report the artefact and a trivial attack on it. We add the measured evasion on the official split, the link to the false alarms, and the measured cost of a detector without TTL.

**Is the group prior shift a real gain?** No. It lowers false alarms by moving the threshold; AUC does not rise, and at the baseline's detection false alarms do not fall (26.2% at baseline, 26.9% after).

**Do you detect zero-day attacks?** Not in general. 8 of 9 held-out types are flagged, at up to 26.4% false alarms, and Flood et al. call this dataset unsuitable for that claim. Our same-TTL control shows the score is more than a TTL rule.

**Why is 10-class false alarms a range?** It moves with the random split (19.7% (range 17.2% to 22.4%)), so we quote the mean of 3 splits.

**What is new here?** A corrector fitted on analyst labels alone and tested against equal-label rivals and an attacker, a corrected ceiling with a per-class error budget, a same-TTL control for held-out attacks, a test of whether each gain survives at matched detection, and cross-fitted adaptation under the official protocol.

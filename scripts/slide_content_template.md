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
- **Big number 1:** $xgb_b_dr of attacks caught by a strong XGBoost detector
- **Big number 2:** $xgb_b_far of normal traffic wrongly flagged as attack by the same detector
- **Line:** Missing all $worms_test Worms attacks in the test set costs only $worms_cost accuracy, so accuracy hides rare attacks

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
  - Attacks are $attack_train of the training file but $attack_test of the test file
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
  2. Choose the model on a 20% hold-out of the training file: $m_val_best (10-class macro-F1 $m_val_f1, next $m_val_next)
  3. Keep 5-fold out-of-fold predictions and calibrate them: one temperature, one bias per class
  4. Group prior shift: a shallow tree on training labels defines 8 groups, and EM estimates each group's attack share from unlabelled test flows
  5. Rare-class bias: one offset per class, tuned on out-of-fold predictions reweighted to the estimated traffic mix
  6. Analyst feedback: 5 rounds of 200 flows, with query rule and weight chosen by simulation inside the training file
  7. Cross-fit scoring: the test file is cut into two random halves, and each half is scored by a pipeline that took its labels and traffic estimate from the other half

**Speaker notes:** Steps 2 to 5 use no test label: step 4 reads only unlabelled flows from the other half, as a deployed detector reads earlier traffic. Step 6 is the one place a person helps, and we count every label. Step 7 means no flow is scored by anything that read it, and every variant is scored on all $eval_rows test flows.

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
- **Reproducibility:** fixed seed 42 · $n_seeds cross-fit splits · paired bootstrap · exact library versions in `requirements.lock` · one command · a pytest suite · CPU only

**Speaker notes:** Attack is the positive class. We report macro-F1 because it gives Worms the same weight as Normal.

---

## Slide 9: Finding 1: a hard ceiling

- **Title:** Some attacks cannot be told apart from these features
- **Big number:** $ceil_m_acc: the highest 10-class accuracy any model can reach on the test file
- **Points:**
  - Many test flows are feature-for-feature identical to flows of another class
  - Share of each class's test flows with such a twin: Analysis $conf_Analysis · Backdoor $conf_Backdoor · DoS $conf_DoS · Exploits $conf_Exploits · Worms $conf_Worms
  - Where twins carry different labels, recall for one class can only rise at the expense of another
  - Worms is different: rare, but almost never identical to another class
- **Figure:** `results/conflict.png`

**Speaker notes:** We computed the best possible classifier: it answers each group of identical flows with the group's majority label. Even that classifier tops out at $ceil_m_acc accuracy. Its macro-F1 is only $ceil_m_f1_majority, because it maximises accuracy, not macro-F1: the best macro-F1 any classifier can reach lies between $ceil_m_f1_lo and $ceil_m_f1_hi. Binary detection has no such limit: its ceiling is $ceil_b_acc.

---

## Slide 10: Finding 1b: the error budget

- **Title:** The data caps two classes; the rest is ours to win
- **Table (best possible F1 per class vs XGBoost, all 42 features, full test file):**

$budget_table

- **Points:**
  - Analysis and Backdoor cannot pass F1 $cap_Analysis and $cap_Backdoor on these features: those losses belong to the data
  - Fuzzers, DoS, Shellcode and Worms could reach F1 $cap_Fuzzers, $cap_DoS, $cap_Shellcode and $cap_Worms, but XGBoost reaches $xf1_Fuzzers, $xf1_DoS, $xf1_Shellcode and $xf1_Worms: those gaps come from the model and the traffic shift, not from twins
- **Footnote:** each class's best F1 is reached on its own; they cannot all be reached at once

**Speaker notes:** This turns the ceiling into a to-do list. Where the gap is small, no method can help. Where it is large, it is worth working on, and the next slides go after exactly those classes.

---

## Slide 11: Finding 2: why the false alarms happen

- **Title:** The detector learned the testbed, and normal traffic changed
- **Table:**

$ttl_table

- **Points:**
  - Source TTL is set by the sending host's operating system and network path, not by the attack; yet two of our three selection methods rank it the most useful feature for attack detection
  - Of $normal_count normal test flows, $fa_count are flagged; $fa_read_share of those are read as $fa_read_as
  - Among the 10 nearest training flows of each false alarm, $fa_nb are attacks; for correctly passed normal flows, $ok_nb
  - Attack-host TTLs ($attack_ttls) carry $host_attack_test of test attacks, but also $host_normal_test of test normal flows, against $host_normal_train in training
  - The same model flags $oof_far_hosts of normal flows on those TTLs in held-out training data, and $test_far_hosts on the test file
- **Takeaway:** most false alarms sit where the training file itself says "attack"

**Speaker notes:** A better classifier alone cannot remove these false alarms: the training data labels that region of feature space as attack, while the test data labels much of it normal. Nor is it only a change in the traffic mix. A fixed rule's false-alarm rate on a group does not change when only the class mix changes, yet ours rises from $oof_far_hosts to $test_far_hosts, so the normal traffic itself differs between the files.

---

## Slide 12: Finding 3: one byte blinds the detector

- **Title:** One header byte decides most verdicts
- **Figure:** `results/ttl_sweep.png`
- **Points:**
  - Rewriting the source TTL of every attack flow to $ttl_mode, the TTL of $ttl_mode_share of normal training flows, drops XGBoost detection from $xgb_clean_dr to $xgb_mode_dr, and class-balanced HistGB from $hgb_clean_dr to $hgb_mode_dr; no attack type stays above $mode_max_type
  - The sweep over all 256 source TTLs reads the model's split points: only $sweep_seen TTL values occur in training, and detection takes just $sweep_levels distinct values, in three bands:
    - every TTL from 0 to $sweep_below: at most $sweep_xgb_max of attacks detected (XGBoost), $sweep_hgb_max (HistGB)
    - the testbed's own attack TTLs ($attack_ttls): at least $sweep_xgb_hosts (XGBoost), $sweep_hgb_hosts (HistGB)
    - every other TTL above $sweep_cut: $sweep_xgb_rest (XGBoost), $sweep_hgb_rest (HistGB)
  - So the all-feature models lean on which TTLs the testbed's attack machines used: the 39 other features, left untouched by the rewrite, detect $nottl_dr of attacks on their own (slide 15)
  - The other normal TTLs from the same training rule: $ttl_other
  - Source TTL is the top pro-attack feature for $fa_sttl_share of the $fa_count false alarms; $fa_host_share of them carry an attack-host TTL ($attack_ttls)
- **Footnote:** feature-space simulation: recorded flows are edited, no traffic is regenerated; an attacker sets the initial TTL, while the TTL seen at a sensor also depends on the hop count. `ct_state_ttl`, which UNSW-NB15 derives from the connection state and both TTLs, is re-derived after every edit by a rule learned from the training file (it reproduces $ct_match of the test file's values). For TTL values absent from training the rule extrapolates and cannot be checked; $ttl_mode is not one of them

**Speaker notes:** This evasion is not new. Flood et al. (EuroS&P 2024) report that Protocol and TTL alone separate UNSW-NB15's classes with 98% accuracy, and they build a trivial heuristic attack with perfect adversarial accuracy on it. On the official split a model given only the source TTL reaches $ttl_acc accuracy, at $ttl_dr detection and $ttl_far false alarms. What we add is the size of the effect on a strong detector, the measured cost of removing TTL, and the link to the false alarms of slide 11.

---

## Slide 13: Results 1: baselines

- **Title:** No single model wins
- **Table (all 42 features, full test file):**

$baseline_table

- **Points:**
  - Binary: class balancing cuts HistGB's false alarms from $hgb_plain_b_far to $hgb_b_far, and detection from $hgb_plain_b_dr to $hgb_b_dr; no labels needed
  - XGBoost is the base for the rest of the project because it wins on a hold-out of the training file (10-class macro-F1 $m_val_f1, next $m_val_next), not because of test scores; class balancing raises 10-class false alarms to $hgb_m_far
  - Bar to clear: a model given only the source TTL detects $ttl_dr of attacks at $ttl_far false alarms

**Speaker notes:** Class balancing makes a model assume a 50/50 traffic mix, which moves its decision threshold: false alarms fall, and detection falls with them. It is the same trade the label-free steps make on slide 16, so we compare methods at matched detection there.

---

## Slide 14: Results 2: feature selection

- **Title:** $fs_k features come close to $fs_n_full for 10-class, not for binary
- **Points:**
  - Top $fs_k features by $fs_method: 10-class macro-F1 $fs_k_f1, accuracy $fs_k_acc
  - All $fs_n_full features: macro-F1 $full_f1_lo to $full_f1_hi, accuracy $full_acc_lo to $full_acc_hi (the spread comes from feature order alone)
  - The $fs_k features: $fs_top. $fs_ttl_note
  - Binary, same $fs_k features: false alarms $fs_b_far against $fs_b_far_full with all $fs_n_full, accuracy $fs_b_acc against $fs_b_acc_full
  - Rankings use all 175,341 training rows; their top-5 sets are stable across 20 training subsamples (Nogueira stability: $stab_k5)
  - At $fs_k features the method matters: $fs_k_all
- **Figure:** `results/selection_multiclass.png`

**Speaker notes:** Fewer features mean less to collect per flow and a model that is easier to explain. ANOVA's top $fs_k: $anova_top. We pick the smallest feature count within 0.01 macro-F1 of the weakest all-feature run, and that comparison is itself made on the test file, so treat it as description, not a tuned choice.

---

## Slide 15: Results 2b: feature selection for robustness

- **Title:** Dropping three TTL fields removes the evasion at little cost
- **Table (binary XGBoost unless stated, full test file):**

$robust_table

- **Points:**
  - Without the three TTL fields the detector is immune to the TTL rewrite by construction; the forgery rows show what an attacker would have to forge instead
  - False alarms do not fall ($far_all with TTL, $far_nottl without): the other 39 features still recognise the testbed's attack hosts (AUC $proxy_auc)
  - Without TTL, $far_nottl_hosts of normal flows that carry an attack-host TTL are flagged, against $far_nottl_rest of the other normal flows
  - After adaptation and analyst feedback the 39-feature pipeline reaches binary false alarms $b_nt_fb_far at detection $b_nt_fb_dr and 10-class macro-F1 $m_nt_fb_f1, against $b_fb_far, $b_fb_dr and $m_fb_f1 with all 42 features

**Speaker notes:** Feature selection is usually judged on accuracy alone. Here the question is what an attacker can forge. Removing TTL costs little and removes the one-byte evasion, but it does not remove the false alarms by itself, because the testbed's fingerprint is spread across many features. The robustness claim is limited to this rewrite: a sender also controls other fields, as the forgery rows show.

---

## Slide 16: Results 3: the improvement

- **Title:** Analyst labels improve the detector; label-free steps move its threshold
- **Table (all $eval_rows test flows, each scored by a pipeline that never read it):**

$ladder_table

- **Table (same variants, threshold-free):**

$roc_table

- **Table (correcting traffic shift with the analyst's own labels; same $labels_total labels, mean of $n_seeds cross-fit splits):**

$shift_table

  - Each queried flow is predicted before the analyst labels it. Comparing the two gives one offset for the attack score, at no extra label cost
  - The offset replaces the EM estimate of the attack share. It lowers false alarms and gives up some detection

- **Before the offset, 10-class (mean of $n_seeds cross-fit splits):** macro-F1 $m_base_f1 → $m_seed_f1, false alarms $m_base_far → $m_seed_far
- **Before the offset, binary (mean of $n_seeds splits):** false alarms $b_base_far → $b_seed_far, detection $b_base_dr → $b_seed_dr
- **No labels at all (mean of $n_seeds splits):** binary false alarms $b_lf_seed_far at detection $b_lf_seed_dr; 10-class macro-F1 $m_lf_seed_f1
- **Cost:** $labels_used analyst labels per half, $labels_total in all, $label_share of the test file
- **Figure:** `results/feedback.png`

**Speaker notes:** Read the second table first. Prior shift and class bias leave the AUC where it was, and at the baseline's detection they do not reduce false alarms: binary $b_base_far_m at baseline, $b_lf_far_m after them. They choose a different point on the same curve. Analyst labels raise the AUC from $b_base_auc to $b_fbo_auc and cut false alarms at matched detection to $b_fbo_far_m, and the random-label control shows the choice of flows matters: at matched detection, $b_rand_far_m false alarms with random labels against $b_fbo_far_m. Binary false alarms by round, labels only: $curve_points. Query rule and weight came from the training-file simulation: $b_fb_strategy at weight $b_fb_weight for binary, $m_fb_strategy at weight $m_fb_weight for 10-class. Even the true group shares would only reach $b_oracle_far false alarms at $b_oracle_dr detection.

---

## Slide 17: Results 4: rare classes

- **Title:** Rare attacks become visible
- **Table (10-class recall, baseline vs final):**

$gain_table

- **Figure:** `results/recall_gain_multiclass.png`

**Speaker notes:** Worms rises from $g_Worms_base to $g_Worms_final, DoS from $g_DoS_base to $g_DoS_final. Exploits falls from $g_Exploits_base to $g_Exploits_final: with identical twins across classes (slide 9), raising some classes' recall must lower others'. Analysis ($g_Analysis_base to $g_Analysis_final) and Backdoor ($g_Backdoor_base to $g_Backdoor_final) trade recall: about 90% of their flows are twins, so these two values are not stable. Worms has only $worms_test test flows.

---

## Slide 18: Results 5: never-seen attack types

- **Title:** Never-seen attacks are flagged, and the controls set the limit
- **Table (binary HistGB, one attack type removed from training each time):**

$zero_table

- **Points:**
  - $zero_n_high of 9 held-out attack types are still detected at 90% or more, but those detectors also flag up to $zero_far_hi of normal flows
  - A rule that reads only the TTL scores AUC 0.5 inside one TTL value. Against normal flows on the same attack-host TTL, held-out attacks score AUC $zero_auc_lo to $zero_auc_hi, so the detectors use more than the TTL
  - Without TTL fields, $zero_nt_high of 9 types stay at 90% or more; the hardest type with TTL is $zero_worst ($zero_worst_v, with $zero_worst_far false alarms)
- **Footnote:** a TTL value is not a host; the files hold no addresses, so what remains may still include other traits of the testbed
- **Figure:** `results/zero_day.png` · concept: `docs/assets/zero_day.png`

**Speaker notes:** We do not claim zero-day detection in general. Flood et al. conclude that, "without modification, UNSW NB15 is unsuitable for evaluating the ability of classifiers to generalise between attack categories." What we can say is narrower: the held-out types are separated from normal flows that share their TTL, which a TTL rule alone cannot do. When $zero_worst is held out, both its detection and the false alarms collapse together, which matches slide 11: those false alarms are read as $fa_read_as.

---

## Slide 19: Results 6: how sure are these numbers

- **Title:** Every headline gain has an interval and a seed range
- **Table (change from the XGBoost baseline; paired bootstrap, 10,000 class-stratified resamples, family-wise over 24 comparisons):**

$boot_table

- **Across $n_seeds random cross-fit splits (final pipeline):** binary false alarms $b_seed_far · 10-class macro-F1 $m_seed_f1 · 10-class false alarms $m_seed_far
- **EM estimates of the test attack share:** training $em_train · uncalibrated $em_plain · calibrated $em_cal · per group $em_group · true value $em_true
- **Group count (no labels, full ladder uses 8, fixed in advance):**

$group_table

**Speaker notes:** The bootstrap covers the sampling of test flows, and the seed range covers our own random splits. 10-class false alarms move more across splits than the bootstrap suggests, so quote the range. The ladder on slide 16 is one of these splits. EM stops well short of the true attack share, consistent with normal flows in the test file looking more attack-like than in training. Results change with the number of groups, which is why we show every value we tried.

---

## Slide 20: Results 7: the corrector

- **Title:** A small model that learns only what changed
- **Table (the same number of labels, $labels_total, for every row that uses labels; mean of $n_seeds cross-fit splits):**

$corr_table

- **Table (10-class F1 per class; corrector: mean of $n_seeds splits):**

$corr_class_table

- **How it works:** the trained detector stays fixed. A shallow model, fitted only on the flows the analyst labelled, moves its attack score. The 10-class model still names the attack
- **Our recommended detector uses 39 features, without TTL:** binary false alarms $corr_b_far at detection $corr_b_dr, macro-F1 $corr_b_f1; 10-class macro-F1 $corr_m_f1

**Speaker notes:** Refitting on 175,341 training rows gives the analyst's labels very little say. The corrector sees only those labels, so it learns how live traffic differs from training. The gain is in the ranking as well as the threshold: AUC rises. We recommend the 39-feature version although it scores slightly lower, because the next slide shows what an attacker can do to the 42-feature one.

---

## Slide 21: Results 8: we tried to break it

- **Title:** Fair rivals, a second dataset, and an attacker
- **Table (every method gets the same number of labels; mean of $n_seeds splits):**

$rival_table

- **Table (UNSW-NB15, binary, one split):**

$stress_table

- "Trained model" here is the mean of three XGBoosts, the corrector's starting point, so it differs slightly from the single XGBoost on slide 20

- With all 42 features, an attacker who rewrites the source TTL after labelling cuts detection to $corr_ttl_dr. Without TTL the rewrite does nothing
- Without TTL and without connection counters: macro-F1 $corr_noct_f1, false alarms $corr_noct_far, detection $corr_noct_dr. Part of the gain depends on those counters

**Speaker notes:** A simple model trained on random analyst labels alone is a strong rival, so it belongs in the table. On UNSW-NB15 the corrector beats it. On NSL-KDD, used with no re-tuning, the corrector beats the trained detector by a wide margin, but random labels alone do about as well at the larger budget. Shuffling the analyst's labels destroys the gain, and removing flows identical to a labelled one does not.

---

## Slide 22: Conclusion

- **Title:** What this project shows
- Only analyst labels improve the detector itself; label-free steps only move the threshold. In the earlier pipeline labels raise binary AUC $b_base_auc → $b_fbo_auc; with the corrector it reaches $corr_b_auc
- False alarms are more than a traffic-mix change: on attack-host TTLs the same model flags $oof_far_hosts of normal flows in training data and $test_far_hosts in the test file
- Some classes have a hard ceiling: no model passes $ceil_m_acc 10-class accuracy or about $ceil_m_f1_hi macro-F1, and Analysis and Backdoor are capped near F1 $cap_Analysis and $cap_Backdoor
- One header byte decides most verdicts: rewriting the source TTL hides all but $xgb_mode_dr of attacks from XGBoost; a 39-feature detector resists that rewrite and, after adaptation, reaches 10-class macro-F1 $m_nt_fb_f1
- The corrector, 39 features, $corr_labels analyst labels, against XGBoost with none: binary false alarms $b_base_far → $corr_b_far, macro-F1 $b_base_f1 → $corr_b_f1; 10-class macro-F1 $m_base_f1 → $corr_m_f1
- The earlier pipeline, 10-class ($n_seeds splits): macro-F1 $m_base_f1 → $m_seed_f1, false alarms $m_base_far → $m_seed_far, Worms recall $g_Worms_base → $g_Worms_final
- $fs_k features come close to $fs_n_full for 10-class macro-F1, not for binary false alarms

**Speaker notes:** The practical message for a security team: measure the ceiling first, check whether a gain survives at matched detection, and spend analyst time on the flows the model is least sure about.

---

## Slide 23: Limitations and next steps

- **Title:** Limitations and next steps
- Both datasets come from testbeds. On NSL-KDD the corrector beats the trained detector, but random labels alone match it at the larger budget (slide 21)
- The corrector relies partly on connection counters, which behave differently in the test file (slide 21)
- Several methods were scored on the test file during the project. The corrector's design was fixed on training data before its first test score; the 39-feature recommendation was made later, for security, and scores slightly lower
- Analyst feedback is simulated with the true test labels
- The corrector does not help every attack type: against XGBoost, 10-class F1 falls for $corr_worse; against the earlier pipeline, for $corr_worse_old (slide 20)
- $n_seeds cross-fit splits only; 10-class false alarms range across them ($m_seed_far)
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

**Why is class-balanced HistGB so good at binary?** Balancing assumes a 50/50 mix, so it moves the threshold. False alarms fall from $hgb_plain_b_far to $hgb_b_far, and detection falls from $hgb_plain_b_dr to $hgb_b_dr. It is a different operating point, not a better detector.

**Class-balanced HistGB is almost as good at binary, so why the pipeline?** It reaches $hgb_b_far false alarms at $hgb_b_dr detection with no labels, close to the earlier pipeline at $b_seed_far and $b_seed_dr. The corrector is well ahead of both, at $corr_b_far and $corr_b_dr. The earlier pipeline's clear gain is the 10-class task: macro-F1 $m_seed_f1 against $hgb_m_f1, false alarms $m_seed_far against $hgb_m_far.

**Is the prior shift cheating?** No. EM reads only unlabelled flows from the other half of the test file, and no flow is scored by a pipeline that read it. It does assume batches of earlier traffic exist.

**Is the analyst feedback cheating?** It uses $labels_used test labels per half, $labels_total in all, which we count and report. Labels come from one half and scores from the other, so the scored flows are random, not the easy ones left over. A random-label control is in the table.

**Would a simple model trained on the same labels do as well?** We tested it (slide 21). On UNSW-NB15 the corrector is clearly better. On NSL-KDD the two are level at the larger budget.

**Can we compare this with published accuracy on UNSW-NB15?** Not directly. Most papers use no labels from the test period. Our fair comparison is against methods given the same labels.

**Did you tune on the test file?** The corrector's design was chosen by simulation inside the training file and fixed before it was scored. We say openly that earlier methods had also been scored on this test file.

**What is the ceiling?** If two flows have identical features but different labels, no model can get both right. Answering each identical group with its majority label gives the best possible score: $ceil_m_acc accuracy for 10 classes.

**Is the TTL finding new?** No. Flood et al. (2024) report the artefact and a trivial attack on it. We add the measured evasion on the official split, the link to the false alarms, and the measured cost of a detector without TTL.

**Is the group prior shift a real gain?** No. It lowers false alarms by moving the threshold; AUC does not rise, and at the baseline's detection false alarms do not fall ($b_base_far_m at baseline, $b_lf_far_m after).

**Do you detect zero-day attacks?** Not in general. $zero_n_high of 9 held-out types are flagged, at up to $zero_far_hi false alarms, and Flood et al. call this dataset unsuitable for that claim. Our same-TTL control shows the score is more than a TTL rule.

**Why is 10-class false alarms a range?** It moves with the random split ($m_seed_far), so we quote the mean of $n_seeds splits.

**What is new here?** A corrector fitted on analyst labels alone and tested against equal-label rivals and an attacker, a corrected ceiling with a per-class error budget, a same-TTL control for held-out attacks, a test of whether each gain survives at matched detection, and cross-fitted adaptation under the official protocol.

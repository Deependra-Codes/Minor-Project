# Prior art for the "corrector": a fixed detector plus a small booster fitted on analyst labels

**Short answer.** The method is not new as a technique. Its accepted name is **offset (residual) hypothesis transfer learning**. Here the source model is XGBoost, the residual is a small gradient-boosted model fitted through `base_margin`, and the labels come from pool-based **uncertainty sampling**. The same additive form was published for SVMs in 2007-2008. Adding new trees to an existing boosted model on new traffic was published for botnet detection in 2024. The honest contribution is the application, the fair comparison and the reported limits.

**How sources were checked.** [F] = full text opened and the relevant passage read. [A] = abstract and bibliographic record only (publisher page, Crossref, OpenAlex or DataCite). Do not quote details beyond the abstract from an [A] source.

**Project facts used below** come from `ids/corrector.py`, `ids/checks.py`, `results/corrector_rivals.csv`, `results/corrector_stress.csv` and `CLAUDE.md`. Two code details matter for wording:
- The fixed score s0 is the mean attack log-odds of **three** XGBoost detectors, not one.
- "10 rounds of 100" is **per test half**. That is 1,000 labels per half and 2,000 in all, because the evaluation is cross-fitted.

## Q1. How does the method relate to the known techniques, and what should it be called?

### Takeaway
Call it "offset (residual) hypothesis transfer learning with gradient-boosted trees, using labels chosen by uncertainty sampling". The closest ancestors are Adaptive SVM (f = f_source + delta) and offset transfer (target = source + residual). `base_margin` is only the tool that implements it.

### Cited Findings

**Closest matches, nearest first**

- **Adaptive SVM and function-level classifier adaptation** [F]. The target classifier is defined as f(x) = f_s(x) + Δf(x). The "delta function" Δf is learned from labelled target examples, and the source classifier is treated as a "black box". This is the same equation as s = s0 + (b + g), with an SVM in place of trees. J. Yang and A. Hauptmann, "A framework for classifier adaptation and its applications in concept detection", ACM MIR 2008, pp. 467-474 — [DOI](https://doi.org/10.1145/1460096.1460171), [text read](https://www.ismll.uni-hildesheim.de/lehre/semML-09s/script/p467-yang.pdf).
- The original A-SVM paper [A] is J. Yang, R. Yan and A. Hauptmann, "Cross-domain video concept detection using adaptive SVMs", ACM Multimedia 2007, pp. 188-197 — [DOI](https://doi.org/10.1145/1291233.1291276).
- **Offset transfer** [F]. With enough source data, one estimates only the offset w(x) = f_target(x) - f_source(x) from target samples, then predicts f_source(x) + w(x). The paper credits the offset transformation to Wang and Schneider (2015): "they learn the residual between the target domain function and the source domain function". S. S. Du, J. Koushik, A. Singh and B. Póczos, "Hypothesis Transfer Learning via Transformation Functions", NeurIPS (NIPS) 2017 — [arXiv 1612.01020](https://arxiv.org/abs/1612.01020).
- **Model shift** [A]. P(Y|X) differs between domains, only a few target labels exist, and the change is assumed to be smooth. The analysis also covers when transfer beats learning from target labels only. X. Wang and J. Schneider, "Generalization Bounds for Transfer Learning under Model Shift", UAI 2015 — [PMLR R13](https://proceedings.mlr.press/r13/univ-15a.html).
- **Hypothesis transfer learning (HTL)** [F]. The learner has the source hypothesis but not the source data. The paper analyses regularised least squares with *biased regularisation*. A related source speeds up convergence, and the paper proposes a way to prevent negative transfer from an unrelated one. I. Kuzborskij and F. Orabona, "Stability and Hypothesis Transfer Learning", ICML 2013, PMLR 28 — [PMLR PDF](http://proceedings.mlr.press/v28/kuzborskij13.pdf).
- **Classifier patching** [F]. It adapts an existing, "unchangeable" black-box classifier under concept drift and transfer. It learns *where* the base model errs, then trains a patch model for those regions. This is region replacement, not an additive log-odds correction. S. Kauschke and J. Fürnkranz, "Batchwise Patching of Classifiers", AAAI 2018 — [DOI](https://doi.org/10.1609/aaai.v32i1.11605).
- **Multiaccuracy Boost** [F]. It post-processes a black-box predictor by an iterative, boosting-like procedure that uses "a relatively small set of labeled data". The goal is subgroup fairness, not drift. M. P. Kim, A. Ghorbani and J. Zou, AIES 2019, pp. 247-254 — [DOI](https://doi.org/10.1145/3306618.3314287), [arXiv 1805.12317](https://arxiv.org/abs/1805.12317).
- **Side-tuning** [F]. This is the neural-network counterpart: a light side network is added by summation to an unchanged pre-trained network. J. O. Zhang et al., ECCV 2020, pp. 698-714 — [DOI](https://doi.org/10.1007/978-3-030-58580-8_41).

**Transfer with boosted trees**

- **Adapted tree boosting** [F]. The authors train XGBoost on a source domain, revise the trees on the target domain, then continue boosting on the target. Baseline BM2 transfers the source model *without revision*, so it is very close to our idea. On fraud data, target-only training had AUC 0.92535 and BM2 (source depth 4) had 0.93057. W. Fang, C. Chen, B. Song, L. Wang, J. Zhou and K. Q. Zhu, 2020, arXiv preprint — [arXiv 2002.11982](https://arxiv.org/abs/2002.11982).
- **Fine-tuned XGBoost for cyberattack detection in battery packs** [F]. A 400-tree cell-level model gets 3 extra trees of depth 2 (pack 1, 1,800 training samples) or 2 extra trees of depth 8 (pack 2, 2,700 samples). It predicts voltage; it does not classify network flows. S. Ghosh and T. Roy, 2025, arXiv preprint — [arXiv 2504.10658](https://arxiv.org/abs/2504.10658).
- **TrAdaBoost** [F]. It uses a few new labels to vote on how useful each *old training row* is, inside AdaBoost. It therefore re-weights old data and learns a new classifier. Our method uses no old rows when it fits g and does not change the old model. W. Dai, Q. Yang, G.-R. Xue and Y. Yu, "Boosting for transfer learning", ICML 2007, pp. 193-200 — [DOI](https://doi.org/10.1145/1273496.1273521).
- **Prior knowledge in boosting**. A prior model is combined with limited data by adding a relative-entropy term to the logistic loss. R. E. Schapire, M. Rochery, M. Rahim and N. Gupta, "Incorporating Prior Knowledge into Boosting", ICML 2002, pp. 538-545 [A] — [ML Anthology](https://mlanthology.org/icml/2002/schapire2002icml-incorporating/). The loss is described in Schapire's boosting overview [F] — [PDF](https://www.cs.princeton.edu/courses/archive/spring08/cos424/readings/Schapire2003.pdf).

**The implementation: `base_margin`**

- XGBoost documentation [F]: `base_margin` "specifies the bias for each sample and can be used for stacking an XGBoost model on top of other models", with "the previous model providing raw prediction and a new model using the prediction as bias". It is "a form of `offset` in GLM" and it overrides `base_score` — [XGBoost intercept tutorial](https://xgboost.readthedocs.io/en/stable/tutorials/intercept.html).
- XGBoost ships an official demo, "boosting from prediction". It passes a model's raw margin to `set_base_margin` and continues boosting — [demo source](https://xgboost.readthedocs.io/en/stable/_sources/python/examples/boost_from_prediction.rst.txt).
- The general idea of fitting each new tree to what the current additive model still gets wrong is gradient boosting itself: J. H. Friedman, "Greedy function approximation: A gradient boosting machine", Annals of Statistics 29, pp. 1189-1232, 2001 [A] — [DOI](https://doi.org/10.1214/aos/1013203451).

**The offset b**

- Re-estimating only the intercept of a trained logistic model on new data is called **"recalibration in the large"**. Re-estimating intercept and slope is "recalibration", and re-estimating all coefficients is "model revision". The same paper warns that heavier updating on small samples can overfit. Y. Vergouwe et al., "A closed testing procedure to select an appropriate method for updating prediction models", Statistics in Medicine 36(28), pp. 4529-4539, 2017 [A] — [DOI](https://doi.org/10.1002/sim.7179).
- **Prior-shift correction** adjusts a trained classifier's outputs to new class proportions without refitting, using EM on unlabelled data. M. Saerens, P. Latinne and C. Decaestecker, Neural Computation 14(1), 2002 [A] — [DOI](https://doi.org/10.1162/089976602753284446).
- **Label shift** means that p(y) changes while p(x|y) stays fixed: Z. C. Lipton, Y.-X. Wang and A. Smola, ICML 2018 [F] — [arXiv 1802.03916](https://arxiv.org/abs/1802.03916). Maximum likelihood with bias-corrected calibration (BCTS, used in the project's earlier pipeline) is from A. Alexandari, A. Kundaje and A. Shrikumar, ICML 2020 [F] — [arXiv 1901.06852](https://arxiv.org/abs/1901.06852).

**The query rule**

- Pool-based sampling and uncertainty sampling are textbook active-learning settings. The survey also warns that actively chosen labels are "a biased distribution, not drawn i.i.d.", tied to the model that chose them. B. Settles, Active Learning Literature Survey, Univ. Wisconsin-Madison TR 1648 [F] — [PDF](https://burrsettles.com/pub/settles.activelearning.pdf).

**"Model patching" is a risky name**

- In recent work the term means improving specific tasks without hurting others, for example by interpolating the weights of a CLIP model before and after fine-tuning. G. Ilharco et al., "Patching open-vocabulary models by interpolating weights", NeurIPS 2022 [F] — [arXiv 2208.05592](https://arxiv.org/abs/2208.05592).

### Inferences

| Technique | What stays fixed | What is learned from new labels | Same as the corrector? |
|---|---|---|---|
| Offset HTL / A-SVM delta function | Source model | Additive residual function | **Yes, same form.** The learner differs (trees, not SVM or kernel) |
| Boosting continuation (`base_margin`, `xgb_model`) | Earlier trees | New trees | **Yes, same mechanism.** We add an offset b and restrict g to new labels |
| Recalibration in the large | Slope and all features | Intercept only | It is our b with g = 0 |
| Prior-shift correction | Likelihood ratio | Class prior, usually without labels | Same constant form as b, but a different assumption and estimator |
| Platt-type logistic calibration | Score ranking | Slope and intercept | No. It cannot re-rank flows; g(x) can |
| TrAdaBoost | Nothing | Weights of old rows and a new ensemble | No |
| Classifier patching | Base model | Error regions and replacement models | Same goal, different mechanism |
| Stacking | Base models | A meta-model on their outputs | Related. The corrector is an *offset* stack with coefficient fixed at 1 |

- Under pure prior shift the correct change to the log-odds is one constant for all flows, so b alone would be enough. The project found that normal traffic itself changed (same-model FAR 31.2% out of fold in training against 50.5% on test, for normals at the shared TTL values). That is the reason to add g(x).
- b should not be reported as an estimate of the new attack share. It is fitted with a shrinkage prior on flows picked near the decision boundary, not on a random sample.
- Recommended one-line name for slides: **"Residual correction of a fixed detector (offset hypothesis transfer learning) with uncertainty sampling"**. "Corrector" is fine as a short label after this name has been given once.

### Gaps
- The full texts of Wang and Schneider 2015, Saerens et al. 2002, Yang et al. 2007 and Schapire et al. 2002 were not opened. Their content above comes from abstracts or from other papers that describe them.
- No single paper was found that uses the exact phrase "offset hypothesis transfer learning with XGBoost". The name is assembled from accepted terms.

## Q2. Which intrusion-detection papers use active learning or few analyst labels after drift?

### Takeaway
Many do, including at least one that uses the same two datasets with about 1% labels. Few-label adaptation, uncertainty sampling for IDS, and XGBoost with uncertainty sampling are all established. Published scores are not directly comparable with ours, because splits, label counts and metrics differ.

### Cited Findings

| Work | Data | Labels and query rule | Result reported | Read |
|---|---|---|---|---|
| **SSF**: X. Zhang et al., "Continual Learning with Strategic Selection and Forgetting for Network Intrusion Detection", IEEE INFOCOM 2025 — [DOI](https://doi.org/10.1109/infocom55648.2025.11044615), [arXiv](https://arxiv.org/abs/2412.16264) | **NSL-KDD and UNSW-NB15**, official file sizes (125,973/22,544 and 175,341/82,332) | Starts from 20% of the training file; then 1% true labels of new samples, chosen to represent the drift | UNSW-NB15: accuracy 90.27%, F1 91.40 (static model 81.75%, 85.68). NSL-KDD: accuracy 90.50%, F1 91.90 (static 84.48%, 86.06) | [F] |
| **Jasmine**: J. Klein, S. Bhulai, M. Hoogendoorn, R. van der Mei, Machine Learning with Applications, 2022 — [DOI](https://doi.org/10.1016/j.mlwa.2022.100351), [arXiv](https://arxiv.org/abs/2108.06238) | **NSL-KDD and UNSW-NB15** (UNSW re-split at random) | **Gradient boosting machine**; starts with 125 or 250 labels, asks 40 per step, up to 15,000; mixes uncertain, anomalous and random flows | Not always better than the other query rules, but more robust across data | [F] |
| S. McElwee and J. Cannady, "Cyber Situation Awareness with Active Learning for Intrusion Detection" — [arXiv 1912.12673](https://arxiv.org/abs/1912.12673) | **UNSW-NB15** | Random, k-means and bagged k-means queries; as few as 160 labels when flows are grouped by source IP | Per-flow random forest: accuracy above 97% but sensitivity only 32.5-37.1% | [F] |
| K. Yang, J. Ren, Y. Zhu, W. Zhang, "Active Learning for Wireless IoT Intrusion Detection", IEEE Wireless Communications, 2018, pp. 19-25 — [DOI](https://doi.org/10.1109/mwc.2017.1800079), [arXiv](https://arxiv.org/abs/1808.01412) | KDD 1999 | **XGBoost with uncertainty sampling** | Labels needed fall to almost one third of random selection | [F] |
| F. Camarda et al., "Managing Concept Drift in Online Intrusion Detection Systems with Active Learning", ITASEC and SERICS 2025, CEUR-WS vol. 3962 — [PDF](https://ceur-ws.org/Vol-3962/paper42.pdf) | One real network dataset | Incremental random forest; 0.5% labels, uncertainty-based | F1 86.63% static, 99.14% proposed. Random selection at 10% labels: 98.99% | [F] |
| **NetGuard**: R. Gupta et al., "Generative Active Adaptation for Drifting and Imbalanced Network Intrusion Detection", 2025 — [arXiv 2503.03022](https://arxiv.org/abs/2503.03022) | CIC-IDS 2017/2018 and an ISP dataset | Density-aware selection plus synthetic rare attacks | F1 0.60 without adaptation, 0.86 with it. Warns that uncertainty sampling can miss rare attacks when benign traffic drifts | [F] |
| **OWAD**: D. Han et al., "Anomaly Detection in the Open World", NDSS 2023 — [PDF](https://www.ndss-symposium.org/wp-content/uploads/2023-830-paper.pdf) | Network, log and APT anomaly detection | 10% labels for the network task, which is 5,000 flows once a year | Network AUC 0.88 and 0.75 at two later times, against 0.85 and 0.72 for full retraining | [F] |
| N. Görnitz, M. Kloft, K. Rieck, U. Brefeld, "Toward Supervised Anomaly Detection", JAIR 46, pp. 235-262, 2013 — [DOI](https://doi.org/10.1613/jair.3623) | Network intrusion data | Semi-supervised detector with an active-learning query rule | Needs much less labelled data than earlier methods. The query rule also works alone for **threshold adaptation**, close in spirit to our b | [F] |
| **INSOMNIA**: G. Andresini et al., ACM AISec 2021, pp. 111-122 — [DOI](https://doi.org/10.1145/3474369.3486864) | Network intrusion data | Active learning plus estimated labels, continuous updates | "accounting for drifting scenarios is vital" | [A] |
| **ReCDA**: S. Yang et al., KDD 2024 — [DOI](https://doi.org/10.1145/3637528.3672007) | Several benchmarks | Self-supervised features, then tuning with selected samples | Numbers not checked | [A] |
| **Continuous Learning for Android Malware**: Y. Chen, Z. Ding, D. Wagner, USENIX Security 2023 — [page](https://www.usenix.org/conference/usenixsecurity23/presentation/chen-yizheng), [arXiv](https://arxiv.org/abs/2302.04332) | Android malware | 50, 100, 200 or 400 labels per month | At 200 per month, false negatives fall from 14% to 9% and false positives from 0.86% to 0.48%. **GBDT with uncertainty sampling is one of its baselines** | [F] |
| **TESSERACT**: F. Pendlebury et al., USENIX Security 2019 — [arXiv 1807.07838](https://arxiv.org/abs/1807.07838) | 129K Android apps | Uncertainty sampling, 1% to 50% | For one classifier over 24 months, 709 labels (1%) raise the time-averaged F1 from 0.577 to 0.708 | [F] |

**Two very recent works on whether the old model helps at all (use these in the viva)**

- R. Rayamajhi, "Is It Transfer? A Target-Only Control Finds No Consistent Source Benefit in Few-Shot Cross-Dataset Intrusion Detection on NetFlow", Preprints.org, October 2026, **not peer reviewed** [A]. It uses four NetFlow v3 datasets, including NF-UNSW-NB15, and three model families, including gradient-boosted trees. Across 540 comparisons the source data significantly helps in 8% and hurts in 38% (uncorrected). It asks every study to report target-only training at the same label budget — [DOI](https://doi.org/10.20944/preprints202610.1041.v1).
- H. Kamel, "Code and results for label-budget adaptation of network intrusion detectors", Zenodo, 2026, a code and data record [A]. It uses 50, 200 or 1,000 labels, five query rules including random and uncertainty, and target-only **XGBoost** against source plus target. CIC-UNSW-NB15 is an exploratory target. The record's description does not state the outcome — [DOI](https://doi.org/10.5281/zenodo.24040629).

### Inferences
- SSF is the most important rival to cite, because it uses the same datasets and a similar label rate. 1% of the 82,332-row UNSW-NB15 test file is about 820 labels, against our 2,000 (2.4%). Our UNSW-NB15 accuracy with all features is 96.5% and theirs is 90.27%. **Do not present this as a win.** They start from 20% of the training file, use neural networks, stream the data in blocks and use fewer labels.
- The project already includes the control that Rayamajhi asks for ("random labels only"). Its result agrees with that preprint on NSL-KDD: no benefit from the old model at 2,000 labels.
- The rare-attack warning in NetGuard fits our own result that Backdoor and DoS F1 fell against the earlier pipeline.

### Gaps
- No paper was found that reports uncertainty sampling with XGBoost on the *official* UNSW-NB15 test file with binary macro-F1 and FAR at a fixed label count. There is no like-for-like published number to beat.
- INSOMNIA and ReCDA label counts were not checked, because the full texts could not be opened.
- M. Zakariah and A. S. Almazyad (Applied Sciences 13(21), 12029, 2023) report 99.7% accuracy with active learning and a random forest on UNSW-NB15 [A]. The split was not checked, so do not compare against it — [DOI](https://doi.org/10.3390/app132112029).

## Q3. Is there published work with a fixed base model plus a small booster on target labels, for intrusion detection?

### Takeaway
**Yes for the core mechanism.** A 2024 *Sensors* paper on IoT botnet detection adds new trees, fitted on new data, to an already trained gradient-boosted model. No paper was found with the full combination used here (fixed ensemble score, separate offset b, and a booster fitted only on a few hundred to 2,000 uncertainty-sampled flows). "Not found" is not proof that none exists.

### Cited Findings
- **GBDT-IL** [F]. The first version, "initial GBDT-IL (iGBDT-IL)", trains a GBDT on an initial window. It then uses each new window "as a new training set to train a new decision regression tree", which is "incorporated into the original GBDT model": F_{M+L}(x) = F_{M+L-1}(x) + h_{M+L}(x). The full version adds pruning and drift detection, so its base model is no longer fixed. It reports 96.88% average accuracy under drift on BoT-IoT, N-BaIoT, MedBIoT and MQTTSet. Its new windows are labelled {x_i, y_i}, and it has no analyst-query step. R. Chen et al., Sensors 24(7), 2083, 2024 — [DOI](https://doi.org/10.3390/s24072083), [PMC full text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11014079/).
- **Adaptive XGBoost for evolving streams** [F] updates an XGBoost ensemble on new data as concepts drift. It is a general stream-learning method, not specific to intrusion detection. J. Montiel et al., IJCNN 2020 — [DOI](https://doi.org/10.1109/ijcnn48605.2020.9207555), [arXiv 2005.07353](https://arxiv.org/abs/2005.07353).
- Boosted trees are extended with a few target-domain trees in fraud detection ([Fang et al.](https://arxiv.org/abs/2002.11982)) and in battery cyberattack detection ([Ghosh and Roy](https://arxiv.org/abs/2504.10658)); see Q1.
- XGBoost with uncertainty sampling for intrusion detection was published in 2018 ([Yang et al.](https://doi.org/10.1109/mwc.2017.1800079)); see Q2.

### Inferences

| Part of the method | Status |
|---|---|
| Fixed source model plus additive correction learned from target labels | Standard (A-SVM 2007-2008, offset transfer 2015-2017) |
| Implementing it with `base_margin` | Standard; official XGBoost demo |
| Adding trees to a trained booster for drifting traffic | Published for botnet detection (GBDT-IL, 2024) |
| Offset b | Standard (recalibration in the large) |
| Uncertainty sampling, batches of 100, retrain each round | Standard |
| XGBoost with uncertainty sampling for IDS | Published (2018) |
| Skipping flows identical to one already labelled | Small engineering choice. It matters here because the data has many duplicate flows. Do not claim it as novel |
| This exact combination on the official UNSW-NB15 and NSL-KDD files, against same-budget rivals | **Specific to this work, as far as our search found** |
| TTL-rewriting attack on the corrected detector; 39-feature version unaffected by it | **Specific to this work, as far as our search found.** The TTL artefact itself is known (project notes cite Flood et al. 2024) |
| Openly reported case with no gain (NSL-KDD at 2,000 labels) | **Specific result of this work** |

### Gaps
- The search covered general web search, OpenAlex, arXiv and Crossref. IEEE Xplore, ACM and ScienceDirect full texts were not searched directly, so a closer paper may exist behind a paywall. Say "to the best of our knowledge" or, better, make no "first" claim.

## Q4. What can be claimed safely, and what should be avoided?

### Takeaway
Claim a careful application and an honest evaluation. Do not claim a new algorithm.

### Cited Findings
Project numbers, binary task, mean of split seeds 42-44, 42 features (from `results/corrector_rivals.csv`):

| Dataset, labels in all | Method | Macro-F1 | Detection | FAR | AUC |
|---|---|---|---|---|---|
| UNSW-NB15, 0 | Trained model | 0.867 | 98.1% | 26.1% | 0.983 |
| UNSW-NB15, 2,000 | Random labels only | 0.943 | 94.8% | 6.2% | 0.988 |
| UNSW-NB15, 2,000 | Refit, heavy labels + offset | 0.949 | 95.7% | 6.0% | 0.991 |
| UNSW-NB15, 2,000 | **Corrector** | **0.965** | 95.9% | 2.7% | 0.994 |
| NSL-KDD, 2,000 | Random labels only | 0.973 | 98.3% | 3.9% | **0.996** |
| NSL-KDD, 2,000 | Corrector | 0.973 | 98.9% | 4.7% | 0.983 |
| NSL-KDD, 540 | Random labels only | 0.949 | 96.8% | 7.3% | **0.987** |
| NSL-KDD, 540 | Corrector | 0.956 | 97.2% | 6.3% | 0.979 |

### Inferences

**Four safe contribution sentences**

1. "We apply a known idea, residual (offset) transfer from a fixed model, to network intrusion detection: the trained XGBoost detectors stay unchanged, and an offset and a small booster are fitted only on analyst-labelled flows from the new traffic."
2. "On the official UNSW-NB15 test file, 2,000 labels (2.4% of the flows) raise binary macro-F1 from 0.867 to 0.965 and cut the false-alarm rate from 26.1% to 2.7%, while detection falls from 98.1% to 95.9% (42 features, cross-fitted, mean of three splits)."
3. "With the same number of labels, the corrector scored higher on UNSW-NB15 than training on random labels alone (0.943) and than refitting with heavily weighted labels (0.949); on NSL-KDD at 2,000 labels it gave no gain over random labels alone (both 0.973)."
4. "We tested the corrected detector against an attacker who rewrites the source TTL: detection with all 42 features fell to 0.2%, so we recommend the 39-feature version without TTL, which this rewrite cannot affect and which reaches 0.962 macro-F1 at 3.1% false alarms."

**Claims to avoid**

- "A novel algorithm" or "we propose a new transfer learning method". The form is from 2007-2008.
- "First to use active learning (or XGBoost with active learning, or added trees) for intrusion detection". All three are published.
- "State of the art on UNSW-NB15" or "better than SSF". The protocols differ.
- "Label-free" or "unsupervised adaptation". The corrector needs labels. Only the EM and calibration steps are label-free.
- "Works on any dataset" or "always better than retraining". NSL-KDD shows otherwise, and its AUC is *lower* than random labels alone (0.983 against 0.996).
- "Uncertainty sampling is why it wins." The target-only rival uses *random* labels while the corrector uses *chosen* labels. The comparison mixes two effects: the fixed base model and the query rule.
- "Secure against attackers" or "immune to evasion". Only the TTL rewrite was tested. The 39-feature version is immune to that rewrite because it does not read TTL.
- "Improves every attack class". Backdoor and DoS F1 fell against the earlier pipeline (Backdoor 0.107 to 0.056, DoS 0.456 to 0.403).
- "Real-time deployment tested" or "tested on future traffic". The halves are random, not ordered in time.
- "The offset b estimates the attack rate."

### Gaps
- **Missing control, worth adding if time allows:** train a target-only XGBoost on the *same uncertainty-sampled labels* the corrector used, and run the corrector on *random* labels. Without these two runs, the gain cannot be split between "keeping the old model" and "choosing labels well". An examiner who knows the Rayamajhi preprint is likely to ask. The other option is to state it as a limitation.
- No offset-only result (b without g) for this exact setup appears in `results/corrector_rivals.csv`. It would show directly whether g(x) is needed.

## Q5. Ten likely viva questions

### Takeaway
The strongest answers name the known technique first, then give the measured result, then the limit.

### Cited Findings

1. **Is this a new algorithm?**
   No. It is residual, or offset, hypothesis transfer learning. Adaptive SVM used f = f_source + delta in 2007-2008. Our work is the application to UNSW-NB15 and NSL-KDD, the same-budget comparison and the attack test. Sources: [Yang and Hauptmann 2008](https://doi.org/10.1145/1460096.1460171), [Du et al. 2017](https://arxiv.org/abs/1612.01020).

2. **What exactly does `base_margin` do?**
   It gives XGBoost a starting log-odds value for every row. New trees learn only what must be added to it. It is the same as an offset in a generalised linear model, and it must be a raw margin, not a probability. The same margin must be passed at prediction time. Source: [XGBoost documentation](https://xgboost.readthedocs.io/en/stable/tutorials/intercept.html).

3. **Why not add the new labels to the training file and retrain?**
   The training file has 175,341 rows, so 1,000 labels per half carry little weight. We also tried the stronger version, with each label weighted 50 times plus an offset. It reached 0.949 macro-F1 on UNSW-NB15; the corrector reached 0.965. Source: project results.

4. **Why not throw the old model away and train only on the new labels?**
   This is the right control, and we ran it with random labels: 0.943 on UNSW-NB15, below the corrector's 0.965. On NSL-KDD it tied at 0.973 with 2,000 labels and had a better AUC. A 2026 preprint found that source data often does not help. So the old model helps on UNSW-NB15 but not everywhere. Our control used random labels, not the chosen ones, and we state that as a limit. Sources: project results; [Rayamajhi 2026, preprint](https://doi.org/10.20944/preprints202610.1041.v1).

5. **How is this different from TrAdaBoost?**
   TrAdaBoost keeps the old *data* and changes the weight of each old row while it builds a new classifier. We keep the old *model* and need no old rows to fit the correction. Source: [Dai et al. 2007](https://doi.org/10.1145/1273496.1273521).

6. **Is this not just prior-shift correction or calibration?**
   The offset b has that form: one constant added to every score, known as "recalibration in the large". A constant cannot change the ranking of flows. g(x) can, and AUC rose from 0.983 to 0.994. We need g(x) because normal traffic itself changed, not only the attack share. Sources: [Saerens et al. 2002](https://doi.org/10.1162/089976602753284446), [Vergouwe et al.](https://doi.org/10.1002/sim.7179), project results.

7. **You used test labels. Is this not leakage?**
   Labels from one random half train the corrector, and only the *other* half is scored. Then the halves swap. Removing scored flows identical to a labelled flow leaves macro-F1 unchanged (0.9644 with them, 0.9647 without; seed 42). Shuffling the analyst labels drops it to 0.829. It is still a "few labels from the new network" setting, so it must not be compared with zero-label results. Source: `results/corrector_stress.csv`.

8. **Uncertainty sampling gives a biased sample. Does that not break the model?**
   The labelled set is indeed not a random sample; this is a known caveat. We therefore never measure accuracy on the queried flows, only on the untouched half. We also shrink b and keep g small (80 trees, depth 3, L2 penalty 5). A known risk remains: uncertainty sampling can miss rare attacks far from the boundary. Sources: [Settles](https://burrsettles.com/pub/settles.activelearning.pdf), [NetGuard](https://arxiv.org/abs/2503.03022).

9. **Are 2,000 labels realistic? What if you have fewer?**
   TESSERACT cites an estimate that an average company can manually label 80 objects per day, for malware. At that rate 2,000 labels is about 25 working days. OWAD considers 5,000 flows once a year acceptable for network traffic. With all 42 features we reach 0.932 macro-F1 with 100 labels, 0.950 with 400 and 0.960 with 1,000 (seed 42). Sources: [TESSERACT](https://arxiv.org/abs/1807.07838), [OWAD](https://www.ndss-symposium.org/wp-content/uploads/2023-830-paper.pdf), `results/corrector_stress.csv`.

10. **What are the main weaknesses?**
    First, there was no gain over random labels on NSL-KDD at 2,000 labels. Second, the 42-feature version collapses to 0.2% detection if an attacker rewrites TTL after labelling, so we recommend 39 features. Third, the halves are random, not time-ordered; time-aware testing is the stricter standard. Fourth, we assume the analyst is always right; partial label error was not tested, only full shuffling. Sources: project results; [TESSERACT](https://arxiv.org/abs/1807.07838).

### Inferences
- "About 25 working days" is our own arithmetic (2,000 / 80) and borrows a malware labelling rate. Say so if asked.
- **Reserve question: has someone already added trees to a trained booster for intrusion detection?** Yes, GBDT-IL (2024) for IoT botnets. Ours differs in the analyst query step, the small label budget, the separate offset and the unchanged base model. Source: [GBDT-IL](https://doi.org/10.3390/s24072083).
- **Reserve question: which published result is closest to yours?** SSF (INFOCOM 2025) on the same two datasets with 1% labels, reporting 90.27% accuracy on UNSW-NB15. The setups differ, so we cite it as context, not as a beaten baseline. Source: [SSF](https://doi.org/10.1109/infocom55648.2025.11044615).

### Gaps
- No published labelling-speed figure for *network flows* (as opposed to malware) was found.
- The statement that no closer paper exists rests on open web, OpenAlex, arXiv and Crossref searches made on 29 December 2026.

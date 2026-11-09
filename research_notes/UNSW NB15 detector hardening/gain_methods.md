# Gain methods for UNSW-NB15 on the official split: what works, what is published, what is inflated

Evidence tags used on every finding: [V] read in the source text this session (page, or extracted PDF text). [S] search snippet or secondary summary only, source not opened. [C] my own arithmetic from the numbers in the cited source. [P] this repository's own results file.

## What are the best honest macro-F1 and per-class results on the official partition, and which high numbers are inflated?

### Takeaway
Verifiable 10-class macro-F1 on the official 175,341/82,332 split sits around 0.47 to 0.58 and nobody I could read reports a clean figure above that, so the project's 0.505 base is already at the published level and 0.575 with 1,000 labels is at the top of it. Numbers of 95 to 99.9% come from pooling, cross-validation or resampling before the split, and the frequently quoted official-split tables contain arithmetic that does not reconcile.

### Cited Findings
**Official-split results, ordered by macro-F1**
- Zoghi and Serpen ensemble (Balanced Bagging, XGBoost, RF on Hellinger trees, majority vote) before their post-hoc step. Confusion-matrix rows sum exactly to the official test counts. Accuracy 0.7935, macro-F1 0.4889. Per-class F1: Analysis 0.114, Backdoor 0.079, DoS 0.312, Exploits 0.679, Fuzzers 0.369, Generic 0.980, Normal 0.917, Recon 0.846, Shellcode 0.312, Worms 0.281. False alarms 6.64%, detection 91.60%. The paper states no macro-F1; these are derived from its Table 11. [V table, C metrics] — [arXiv 2205.06177](https://arxiv.org/abs/2205.06177)
- Same paper after its Algorithms 1 and 2. Accuracy 0.8771, macro-F1 0.5833. Per-class F1: Analysis 0.152, Backdoor 0.241, DoS 0.420, Exploits 0.837, Fuzzers 0.768, Generic 0.980, Normal 0.975, Recon 0.877, Shellcode 0.338, Worms 0.244. Binary from its Table 8: 1,022 of 37,000 normals flagged (false alarms 2.76%), 790 of 45,332 attacks missed (detection 98.26%). [V table, C metrics] — [arXiv 2205.06177](https://arxiv.org/abs/2205.06177)
- Published-table warning on that paper: its Table 13 "F-measure" column is the harmonic mean of sensitivity and specificity, not F1. Analysis: 2 x 48.30 x 95.95 / (48.30 + 95.95) = 64.25, which is the printed value; true F1 from its own confusion matrix is 0.152. Backdoor (80.99) and Fuzzers (83.44) reproduce the same way. [V, C] — [arXiv 2205.06177](https://arxiv.org/abs/2205.06177)
- The paper's text says Algorithm 1 uses a 20% validation subset of training (35,068 records) and that Algorithm 2 does not use test labels. So I found no stated test leakage. A related journal version on overlap and thresholds exists but I could not open it (HTTP 403). [V] — [arXiv 2205.06177](https://arxiv.org/abs/2205.06177); [Wiley cpe.8242](https://onlinelibrary.wiley.com/doi/full/10.1002/cpe.8242)
- XGBoost with balanced class weights, official partition, public GitHub project (not peer reviewed): multiclass accuracy 0.6967, macro-F1 0.5219, false alarms 0.3621. Binary: accuracy 0.8964, detection 0.9661, false alarms 0.1890. Random Forest multiclass macro-F1 0.4982, Decision Tree 0.4888. [V] — [Adi00006 repo](https://github.com/Adi00006/unsw-nb15-intrusion-detection)
- Divekar et al. 2018 on the 175,341/82,332 partition, per-class F1 percent without SMOTE, Random Forest: Analysis 0, Backdoor 7, DoS 14, Exploits 70, Fuzzers 38, Generic 98, Normal 84, Recon 86, Shellcode 45, Worms 25 (macro 46.7). Decision Tree: 5, 5, 19, 64, 35, 98, 82, 85, 46, 56 (macro 49.5). The paper reports weighted F1 only (RF 77, DT 76); macros are my arithmetic. [V table, C macro] — [arXiv 1811.05372](https://arxiv.org/abs/1811.05372)
- Accuracy comparators on the official test file, listed by a 2025 preprint: DNN with feature selection 75.6%, ROULETTE 76.4%, its own two-stage TrailGate 78.65% (multiclass); binary 92.83%. The preprint reports macro-F1 only for NSL-KDD, not UNSW-NB15, and I did not check each cited work's protocol. [V] — [arXiv 2509.04925](https://arxiv.org/abs/2509.04925)
- Kasongo and Sun 2020 keep the official test file and take a 75/25 validation split from training. Test accuracy, 42 features: DT 88.13% binary, ANN 75.62% multiclass; 19 XGBoost-selected features: DT 90.85% binary, ANN 77.51% multiclass. No macro-F1 or per-class results. [V] — [Kasongo and Sun PDF](https://d-nb.info/1224531647/34)
- The 90.85% figure does not reconcile with its own table: precision 80.33% and recall 98.38% on the official counts imply accuracy 85.84% (attack positive) or 88.45% (normal positive). Implied false alarms rise from about 22.7% (42 features) to about 29.5% (19 features) while reported accuracy rises. [V, C] — [Kasongo and Sun PDF](https://d-nb.info/1224531647/34)
- Project repository, same split: XGBoost base 10-class macro-F1 0.5058, false alarms 23.94% on 81,332 rows (the labelled 1,000 excluded). [P] — results/improvement.csv

**Inflated or non-comparable numbers**
- Talukder et al. (J. Big Data 2024) report 99.59% RF and 99.95% ET on UNSW-NB15. Their pipeline runs Random Oversampling (step 3) and feature embedding (step 4) and PCA (step 5) before data splitting with 10-fold CV (step 6), so copies of a flow can land in both train and test folds. [V] — [arXiv 2401.12262](https://arxiv.org/abs/2401.12262)
- A review of protocol effects, via search snippet only: Keras `validation_split` on the unshuffled training tail inflates UNSW-NB15 accuracy by 10.46 points; seed choice up to 0.72 points; preprocessing leakage no measurable effect; authors could not reproduce high-90s results and stayed in the high 80s on the official partition. ScienceDirect returned 403. [S] — [ScienceDirect S0167404826003949](https://www.sciencedirect.com/science/article/abs/pii/S0167404826003949)
- An MSc thesis (October 2026, not peer reviewed): mean MCC of ten untuned models is 0.6944 on the official split against 0.8201 on a random split at the same sizes, gap −0.1257 (95% CI −0.1288 to −0.1224). Duplicate leakage explains only 0.0058 of that gap. False alarms on the official test file were 1.46 to 4.35 times the random-split rate for 9 of 10 models. LightGBM ranked first on the official arm. [V] — [nids-partition-effects](https://github.com/aktaruzzamanelious/nids-partition-effects)
- Cross-validation against hold-out on the same model: GBM on UNSW-NB15 reports 95.08% accuracy and 2.97% false alarms in 10-fold CV, versus 91.31% accuracy and 8.60% false alarms on the original train and test subsets. As relayed in a later paper, not read at the primary source. [V secondary] — [arXiv 2205.06177](https://arxiv.org/abs/2205.06177)
- A cross-corpus project reports XGBoost macro-F1 67.05 ± 1.24 on stratified 5-fold CV of the four raw capture files, which is not the official partition. [V] — [unified-nids-cross-corpus-eval](https://github.com/Muaz-Ibn-Kamal/unified-nids-cross-corpus-eval)

### Inferences
- Treat 0.583 as an upper-edge claim, not a benchmark. The post-hoc step cut Fuzzers read as Normal from 2,604 to 0 and also cut Normal read as Fuzzers from 1,427 to 668. A correction that only shifts scores would normally trade those two errors against each other, so a large simultaneous drop needs independent reproduction.
- Against the project's ceiling (macro-F1 0.785 to 0.788), the published range leaves a gap of roughly 0.2. Using the per-class F1 and ceiling figures in the task brief, the gaps are Worms 0.533, Fuzzers 0.509, Shellcode 0.500, DoS 0.474, Backdoor 0.237, Analysis 0.187; together they sum to 2.44, or 0.244 of macro-F1 once divided by 10 classes. Each class counts equally in macro-F1, so Worms (44 test flows) and Shellcode (378) are worth as much as Fuzzers (6,062). Analysis and Backdoor are capped near 0.26 and 0.27, so little can come from them.
- Zoghi and Serpen's Fuzzers F1 of 0.369 before the post-hoc step matches the project's 0.376, which suggests the Fuzzers problem is the split and not the model family.

### Gaps
- No peer-reviewed paper I could open states a 10-class macro-F1 on the official split directly; the macros above are derived or from GitHub.
- The Zoghi 2024 journal version and the ScienceDirect protocol study could not be opened.
- Several comparators in the TrailGate table have unverified protocols.
- Moustafa and Slay's original baseline numbers were not retrieved.

## Do two-stage or hierarchical designs help on this dataset, and how is the first-stage threshold set?

### Takeaway
No source I could read shows a two-stage design raising macro-F1 on the official test file, and none describes a tuned first-stage threshold. The practical value is a controllable false-alarm operating point, set from held-out normal scores.

### Cited Findings
- Meftah et al. 2019 (SVM then C5.0) report 86.04% multiclass accuracy. That figure is the best fold of 10-fold cross-validation: fold 3 rose from 74% to 86%, with an average increase of 9%. It is not an official hold-out result. [V] — [Meftah et al. PDF](https://pdfs.semanticscholar.org/ed46/497569898088869629a3992ad0c156cda292.pdf)
- Meftah et al. also state that `state`, `proto` and `service` introduce new levels in the testing set, which blocked some of their learners. [V] — [Meftah et al. PDF](https://pdfs.semanticscholar.org/ed46/497569898088869629a3992ad0c156cda292.pdf)
- TrailGate (RF first stage, BiGRU and Transformer second stage) reports 78.65% multiclass and 92.83% binary accuracy on the official test file; deep learning, preprint, no UNSW-NB15 macro-F1 or false-alarm figure. [V] — [arXiv 2509.04925](https://arxiv.org/abs/2509.04925)
- TSE-IDS (IEEE Access 2019) is a two-level rotation-forest and bagging ensemble, evaluated on UNSW-NB15. I could not retrieve its hold-out numbers. A 91.27% accuracy and 8.90% FPR entry in a later comparison table is likely this work but unconfirmed. [S; table V] — [TSE-IDS](https://ieeexplore.ieee.org/abstract/document/8759867); [arXiv 2205.06177](https://arxiv.org/abs/2205.06177)
- Neyman-Pearson umbrella method: enforces an upper bound alpha on type I error. It trains a score on class-0 and class-1 data and sets the threshold from left-out class-0 data, as an order statistic chosen through a binomial argument, so the error stays at or below alpha with probability at least 1 − delta; naive empirical thresholding fails that bound. Mechanism from secondary descriptions. [V abstract; S mechanism] — [Tong et al. 1608.03109](https://arxiv.org/abs/1608.03109); [restatement 2512.04583](https://arxiv.org/pdf/2512.04583)
- For F1 thresholding, with well-calibrated probabilities the optimal threshold is half the optimal F1. [V abstract] — [Lipton et al. 1402.1892](https://arxiv.org/abs/1402.1892)
- Project operating points: HistGB-balanced binary false alarms 15.66% at detection 96.77%. HistGB-balanced 10-class false alarms 40.44%. Prior shift alone moves binary false alarms from 25.31% to 23.35% and 10-class from 23.94% to 20.67%. [P] — results/results.csv; results/improvement.csv

### Inferences
- Design to test: stage 1 is a binary XGBoost or HistGB with class-balanced weights. Stage 2 is a 9-class model fitted on attack rows only. Route to stage 2 when P(attack) exceeds threshold t. Cost is two fits, about 40 s at current times (binary 3.5 s, 10-class 34.5 s per results.csv).
- Set t from out-of-fold scores on normal training rows only. The k-th order statistic of n held-out normal scores has P(false alarm rate above alpha) = P(Binomial(n, 1−alpha) ≥ k), which is my derivation for i.i.d. scores; check it against Tong et al. before citing. Report a false-alarm versus detection curve at alpha of 10, 15 and 20%, not a single point.
- Do not expect that bound to hold on the test file. The thesis result on false-alarm inflation and the project's own 73%-read-as-Fuzzers finding both say normal traffic differs between files, so the guarantee is about training-like traffic only.
- False-alarm rate is conditional on the Normal class, so class-prior shift does not move it at a fixed threshold. Prior shift only moves the threshold. A stage-1 false-alarm budget is therefore the same control knob as the project's Normal log-bias, so two-stage adds little by itself; the possible real gain is the attack-only stage 2 for Fuzzers/Exploits/DoS confusions.

### Gaps
- No verified official-split result isolates two-stage against single-stage macro-F1 with tree models.
- How TrailGate's first stage chooses its cut was not found in the sections I read.
- Tong et al.'s exact finite-sample theorem was not read in the original.

## Which imbalance handling works for gradient-boosted trees here: class weights, focal loss, SMOTE variants, logit adjustment?

### Takeaway
SMOTE-type resampling has direct negative evidence on this exact split and general negative evidence for strong learners. Decision-rule changes (threshold or additive class log-bias) match or beat balancing in the best benchmark and are already the project's largest macro-F1 lever. Focal loss and other custom losses are expected to add under about 2%.

### Cited Findings
- Elor and Averbuch-Elor: 73 tabular datasets, 5 oversamplers, 7 classifiers. XGBoost AUC 0.876 baseline, oversamplers 0.875 to 0.882, none beyond one standard deviation. CatBoost 0.889 baseline, 0.885 to 0.889. [V] — [arXiv 2201.08528](https://arxiv.org/abs/2201.08528)
- Same study on F1: at a fixed 0.5 threshold XGBoost rises from 0.436 to 0.504–0.513 with oversampling, but an optimised threshold gives 0.515 against best balanced 0.513 (not significant). CatBoost 0.532 against 0.529. SMOTE-like methods were not significantly better than random oversampling. "Normally, balancing is not recommended." [V] — [arXiv 2201.08528](https://arxiv.org/abs/2201.08528)
- Same-split evidence, non-peer-reviewed: adding SMOTE lowered multiclass macro-F1 for XGBoost 0.5219 to 0.5106, RF 0.4982 to 0.4814, DT 0.4888 to 0.4795, MLP 0.4635 to 0.4452, and raised XGBoost false alarms 0.3621 to 0.3743. Only logistic regression gained (0.3562 to 0.3622). [V] — [Adi00006 repo](https://github.com/Adi00006/unsw-nb15-intrusion-detection)
- Dissenting IDS evidence: a 2023 tree-boosting study reports SMOTE improving LightGBM and XGBoost accuracy on its intrusion datasets. Accuracy, different data. [S] — [STB paper](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10703015/)
- Class-balanced GBDT losses (WCE, focal, asymmetric): 15 multiclass datasets; 14 improved, range 0.02% to 5.45%, most gains under 2%. No single best loss or model. For XGBoost multiclass, focal loss "markedly" improved it per the authors, but that is a relative statement. [V] — [arXiv 2407.14381](https://ar5iv.labs.arxiv.org/html/2407.14381)
- CLIMB (NeurIPS 2025): 73 datasets, 29 methods, decision-tree base learners; XGBoost and similar only as appendix baselines. "Class rebalancing is not always helpful." At imbalance ratio 50 to 1000 the base model AUPRC is 42.6 (×10⁻²), Self-paced Ensemble 57.5, standalone cost-sensitive 41.7. Ensembles were judged critical. 10% label noise or 30% missing features caused drops comparable to raising imbalance ratio by 500%. [V] — [CLIMB](https://arxiv.org/html/2505.17451v2)
- Menon et al.: logit adjustment by label frequency, applied post hoc or inside the loss, targets the rare/dominant margin. Exact formula and tau not in the abstract I read. [V abstract] — [arXiv 2007.07314](https://arxiv.org/abs/2007.07314)
- XGBoost `base_margin` is a per-instance global bias in margin space, before any logistic transform. This is the natural hook for in-training logit adjustment. Multi-class shape was not visible in the section I read. [V] — [XGBoost Python API](https://xgboost.readthedocs.io/en/stable/python/python_api.html)
- Project ablation at 10 classes on 81,332 rows: class bias alone raises macro-F1 from 0.5058 to 0.5438 and costs 1.6 false-alarm points (23.94% to 25.56%). Class bias is the project's largest macro-F1 lever. HistGB-balanced 10-class macro-F1 is 0.5019 against XGBoost 0.5049, so class weights did not help macro-F1 at 10 classes, and false alarms went to 40.44%. [P] — results/improvement.csv; results/results.csv

### Inferences
- Drop SMOTE and all variants: negative direct evidence, plus imbalanced-learn is outside the allowed dependency list.
- Skip focal loss on XGBoost: it needs a custom multi-class objective with hand-written derivatives, for an expected gain of a couple of percent at best, and the project's post-hoc bias already does the same class of correction.
- Worth one cheap test: tempered sample weights n/(k·n_c) raised to beta, beta in 0, 0.25, 0.5, 0.75, 1. Full balancing (beta = 1) looks too aggressive at 10 classes given the 40.44% false alarms. Choose beta on out-of-fold train only.
- If the existing additive bias is kept, its in-training counterpart through `base_margin` is a small experiment; I expect it to add little beyond post-hoc bias.

### Gaps
- No controlled focal-loss-vs-class-weights comparison on UNSW-NB15 with XGBoost was found.
- Exact shape of `base_margin` for `multi:softprob` was not confirmed in the docs excerpt.
- Whether CLIMB's undersample-ensemble results carry over to XGBoost base learners is untested in its main benchmark.

## Which active-learning query strategy works best at a small budget for tabular intrusion detection, and what weight should queried points get?

### Takeaway
Margin sampling is the safest single choice on tabular data. On intrusion data plain uncertainty sampling starves rare classes because they are confidently wrong, so a class-balanced quota on top of margin is the most likely improvement. I found no published evidence for a specific refit weight; the project's 20 is an untuned constant and should be tuned on a simulation from the training file.

### Cited Findings
- Bahri et al.: 69 OpenML tabular datasets, 20 splits each, small setting 30 seed labels with batch 10 for 20 rounds, also medium and large; neural network. No method outperformed margin in a statistically notable way. Margin slightly beats entropy, least-confident, QBC, margin-density and min-margin; significantly beats Cluster-Margin at average cluster size 10 and TypiClust; about the same as Cluster-Margin at cluster size 1.25. Relative gain over random 1 to 4% (small) and 1 to 3% (medium). [V] — [arXiv 2210.03822](https://arxiv.org/html/2210.03822)
- An expanded benchmark (TMLR, June 2025): uncertainty sampling is state of the art on 18 of 29 binary and 5 of 7 multi-class datasets, and stays competitive with Logistic Regression, RBF-SVM, Random Forest and GBDT when the query model and the task model are compatible. Mismatch weakens it. [V] — [arXiv 2306.08954](https://arxiv.org/abs/2306.08954)
- CDALBench: names margin as best for tabular data, but tabular base learner is an MLP and Splice/DNA/USPS only. Its text also says least-confident outperforms margin, while its own Table 3 ranks least-confident worst of the three (average rank 9.9 against margin 4.7). The text and table conflict. [V] — [arXiv 2408.00426](https://arxiv.org/html/2408.00426)
- NetGuard (CIC-IDS 2017/2018, UGR'16; not UNSW-NB15): uncertainty sampling misses rare attacks because they are "misclassified with high confidence". At 1% labels, macro-F1 81.78 for density-aware selection against 74.18 for entropy uncertainty; at 0.5%, 77.17 against 67.73; at 0.1%, 70.15 against 66.70. Its baseline is entropy, not margin. [V] — [arXiv 2503.03022](https://arxiv.org/html/2503.03022v3)
- BADGE is defined for deep models and a "hallucinated gradient space"; it does not directly apply to tree ensembles. [V abstract] — [arXiv 1906.03671](https://arxiv.org/abs/1906.03671)
- Cluster-Margin targets very large batches (100K to 1M). [V abstract] — [arXiv 2107.14263](https://arxiv.org/abs/2107.14263)
- Cold-start imbalanced settings: cluster-similarity strategies showed no significant gain over random, and a tune-free class-balancing weighting works best when classes are imbalanced. [S] — [arXiv 2201.10227](https://arxiv.org/pdf/2201.10227); [LAW 2024](https://aclanthology.org/2024.law-1.8)
- Importance Weighted Active Learning corrects sampling bias with importance weights. The exact weight scheme is not in the abstract. [V abstract] — [arXiv 0812.4952](https://arxiv.org/abs/0812.4952)
- Project ablation: feedback (1,000 labels, weight 20) is the largest false-alarm lever: binary 25.31% to 18.18%, 10-class 23.94% to 19.27%. It adds 0.019 macro-F1 alone at 10 classes. Combined with prior shift and class bias: 0.5754 macro-F1, 18.43% false alarms. [P] — results/improvement.csv

### Inferences
- Keep margin as the base score. Replace the global pick with a per-predicted-class quota: take the 5×batch smallest margins, allocate the 200 per round by predicted class proportional to sqrt(count in that shortlist), with a floor of about 5 per class, then fill each class quota by smallest margin. About 15 lines in `ids/adapt.py`.
- BADGE is not usable with trees; k-means on the shortlist in standardised log-probability space is the tree-compatible stand-in for batch diversity. Run it only if the quota version is stable, since Bahri found diversity variants did not beat plain margin.
- Weight choice is unstudied. Importance weighting needs a randomised query probability, which top-k selection does not have. Treat 20 as a hyperparameter, grid 5, 10, 20, 50.
- Do not choose the weight or strategy by test macro-F1: it would be test peeking. Simulate on the training file: split it, resample one side to about 55% attack share to mimic the shift, run the loop, pick there, then run once on test. The 1,000 labelled rows must stay excluded from evaluation as they are now (81,332 rows).
- Query strategy gains in Bahri are 1 to 4% over random, so expect a small change in macro-F1. The bigger upside is on false alarms and Normal/Fuzzers separation, which is why routing some quota there matters.

### Gaps
- No published evidence on refit weights for queried points in boosted-tree IDS.
- No study combines margin active learning with XGBoost on the official UNSW-NB15 split.
- CDALBench's text-and-table conflict is unresolved; I would not cite its least-confident sentence.

## Which feature selection is stable and suited to tree models, and how should stability be reported?

### Takeaway
Feature selection will not raise macro-F1 on this data: at 10 classes the project's top-5 mutual-information features score about the same as all 42 (macro-F1 0.4331 against 0.4354, HistGB), and at binary the top 5 are worse (false alarms 31.55% against 26.62%). Report it for stability and the TTL robustness story only, using the Nogueira estimator over bootstrap selections with a confidence interval.

### Cited Findings
- Nogueira, Sechidis and Brown (JMLR 2018): a stability estimator with confidence intervals and hypothesis tests, requiring a binary M×d matrix of selections over M perturbed runs. [V] — [JMLR 18(174)](https://jmlr.org/papers/v18/17-514.html); [Brown's page](https://profgavinbrown.github.io/projects/stability/index.htm)
- Exact estimator from Brown's code: `Z.var(0, ddof=1).mean()` over `(kbar/d)*(1-kbar/d)`, with `kbar = Z.sum(1).mean()`, stability equals 1 minus that ratio. [V] — [Brown's page](https://profgavinbrown.github.io/projects/stability/index.htm)
- A COPA 2024 talk describes the interval as an approximate normal interval and warns it carries no valid guarantee. [S] — [COPA 2024](https://cml.rhul.ac.uk/copa2024/presentations/COPA2024_LopezDeCastro.pdf)
- scikit-learn: permutation importance is misleading with correlated features because the model still reads the signal from the correlated partner; the recommended fix is to cluster correlated features and keep one per cluster. Compute on held-out data to show what generalises. [V] — [scikit-learn permutation importance](https://scikit-learn.org/stable/modules/permutation_importance.html)
- Boruta: all-relevant selection, a Random Forest wrapper that removes features less relevant than random probes by statistical test. [V] — [Kursa and Rudnicki 2010](https://www.jstatsoft.org/article/view/v036i11)
- UNSW-NB15 selection reports: XGBoost-based selection kept 19 of 42 features (Kasongo and Sun, with the accuracy caveat above); information gain plus RF plus RFE reduced 42 to 23 features at 84.24% against 82.25% (MLP, snippet only). [V; S] — [Kasongo and Sun PDF](https://d-nb.info/1224531647/34); [Springer 10.1186/s40537-023-00694-8](https://link.springer.com/10.1186/s40537-023-00694-8)
- Project selection numbers (HistGB, results.csv): 10-class top-5 mutual information macro-F1 0.4331 and accuracy 76.15%, against 0.4354 and 75.68% with all 42 in the same selection arm. Binary top-5 accuracy 84.97% and false alarms 31.55%, against 87.31% and 26.62% for all 42. So "top 5 ≈ all 42" (CLAUDE.md) holds for 10-class macro-F1 only. [P] — results/results.csv
- Project: TTL-free 39 features: detection 97.9%, immune to the TTL rewrite, false alarms 26.6% against 26.2%, macro-F1 0.493 against 0.505. [P] — CLAUDE.md

### Inferences
- Protocol: M = 30 stratified bootstraps of training; fixed k of 10 and 19; selector options (a) XGBoost gain importance (b) permutation importance on the out-of-bag rows (c) mutual information. Build Z, report stability with a 95% bootstrap interval over the M runs in addition to the Nogueira approximate interval, because the talk warns it is approximate. Then report accuracy of a frozen subset.
- Boruta can be hand-rolled in about 20 lines with sklearn only (shuffled copies as shadow features); it is optional.
- If features are clustered before permutation, report the clusters, because the TTL pair (sttl, ct_state_ttl) is exactly the kind of correlated group the scikit-learn caveat describes.

### Gaps
- No bootstrap stability study of feature selection on UNSW-NB15 was found.
- The Nogueira interval's exact derivation was not read in the paper.

## Do stacking, native categorical handling, or hyperparameter tuning give measurable gains on this dataset?

### Takeaway
There is no isolated, verifiable gain for any of these on the official split. Stacking is the most plausible of the three for false alarms, because a mixed ensemble is the only official-split result I could verify with single-digit false alarms; native categoricals and tuning are cheap but likely small.

### Cited Findings
- Zoghi and Serpen's ensemble before its post-hoc step is the only official-split result with false alarms in single digits that I could verify from a confusion matrix: 6.64% at detection 91.60% (macro-F1 0.4889). [V, C] — [arXiv 2205.06177](https://arxiv.org/abs/2205.06177)
- CLIMB states "Ensemble is critical for effective and robust CIL" and that standalone undersampling performs poorly while undersample ensembles are among the strongest methods (decision-tree base learners, so not a direct XGBoost result). [V] — [CLIMB](https://arxiv.org/html/2505.17451v2)
- Talukder's 99.95% stacking-style result is inflated by resampling before CV (see first section). [V] — [arXiv 2401.12262](https://arxiv.org/abs/2401.12262)
- Partition-effects thesis: the 0.1257 MCC gap between split types is about seven times the MCC range of the top five models on the official split, with untuned models. [V] — [nids-partition-effects](https://github.com/aktaruzzamanelious/nids-partition-effects)
- XGBoost native categoricals: `enable_categorical=True` with `tree_method` `hist` or `approx`, pandas `category` dtype, `max_cat_to_onehot` setting. Unseen category codes at predict are treated as not chosen, and the docs advise retraining or adding an unknown level. [V] — [XGBoost categorical tutorial](https://xgboost.readthedocs.io/en/stable/tutorials/categorical.html)
- scikit-learn HistGB supports categorical columns (default `from_dtype`), with at most `max_bins` (255) unique categories per feature. [V] — [scikit-learn docs](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.HistGradientBoostingClassifier.html)
- Regularised target encoding "consistently provided the best results" on a benchmark with lasso, random forest, gradient boosting, kNN and SVM. [V] — [Pargent et al. 2022](https://arxiv.org/abs/2104.00629)
- Probst et al. define tunability as the gain from setting a hyperparameter to its best value against the default (38 OpenML datasets). I did not get XGBoost figures. [S] — [JMLR 20](https://jmlr2020.csail.mit.edu/papers/volume20/18-444/18-444.pdf)
- Attainable-Performance-Bounds repo trains RF, XGBoost, LightGBM, CatBoost on the official partition with hyperparameters tuned by validation macro-F1 on a train-side split and reports per-class ceilings, but its README gives no numbers. [V] — [Attainable-Performance-Bounds](https://github.com/zmhmdhsn067-maker/Attainable-Performance-Bounds-UNSW-NB15)
- Tree models remain state of the art on medium tabular data. [V abstract] — [Grinsztajn et al. 2022](https://arxiv.org/abs/2207.08815)

### Inferences
- Stacking recipe that fits the constraints: base models XGBoost, HistGB-balanced, RandomForest with class_weight balanced; 3-fold out-of-fold log-probabilities on training; meta-learner `LogisticRegression` on those. Cost is about 3 × (34.5 + 18.4 + 17.0) seconds, about 3.5 minutes. Evaluate on false alarms first; macro-F1 gain likely small. The test file is scored only once.
- Hand-rolled balanced bagging is the closest allowed approximation of the Zoghi and Serpen base ensemble: B = 20 bags, each class-balanced subsample, fit HistGB, average probabilities. Their Hellinger trees are not in sklearn.
- Native categoricals: one flag. Because new levels appear in the test file per Meftah, verify the unseen-category behaviour on this file rather than assuming it. Compare with out-of-fold target encoding for `proto`. Expect a small effect.
- Tuning: 20 random configs over `max_depth`, `min_child_weight`, `subsample`, `colsample_bytree`, `eta`, scored on out-of-fold macro-F1 with early stopping on a stratified train split. About 20 to 40 minutes at current fit times. Do it last, because the thesis result says model and configuration differences are small next to split effects.

### Gaps
- No controlled tuning-vs-default, categorical-vs-ordinal, or stacking-vs-single-GBDT comparison on the official split was found.
- Whether the Attainable-Bounds repo's numbers support tuning gains is unknown; they are only in its result files.

## Ranked plan: which methods are most likely to deliver real gains here

### Takeaway
The biggest remaining levers are the ones the project ablation already shows working: better analyst feedback for false alarms, and decision-rule bias for macro-F1. Published work gives no reason to expect any single method to close most of the 0.2 gap to the ceiling.

### Cited Findings
- Project ablation at 10 classes: class bias +0.038 macro-F1; feedback +0.019 macro-F1 and −4.67 false-alarm points; prior shift +0.004 macro-F1 and −3.27 false-alarm points; combined 0.5754 macro-F1 and 18.43% false alarms. [P] — results/improvement.csv
- EM with bias-corrected calibration outperforms BBSL and RLLS across datasets and shifts, and Saerens-style EM assumes calibrated probabilities. No calibration, temperature or isotonic step exists anywhere in `ids/` or `scripts/` (grep). [V abstract; P] — [Alexandari et al. ICML 2020](https://arxiv.org/abs/1901.06852)
- Noise floor in the project's own results: multiclass HistGB with all 42 features scores macro-F1 0.4521 in the `none` arm and 0.4354 in the `mutual_info` arm, a 0.0167 difference with the same feature set. I did not investigate why (column order or pipeline difference is the likely cause). [P] — results/results.csv
- Class-balanced GBDT losses mostly gain under 2% at multi-class. [V] — [arXiv 2407.14381](https://ar5iv.labs.arxiv.org/html/2407.14381)
- Query strategy differences are 1 to 4% over random in the largest tabular benchmark. [V] — [arXiv 2210.03822](https://arxiv.org/html/2210.03822)
- SMOTE reduced macro-F1 on this split. [V] — [Adi00006 repo](https://github.com/Adi00006/unsw-nb15-intrusion-detection)

### Inferences
Effect sizes below are my judgement anchored to the cited ranges, not measurements. Test each as a single change against the ablation baseline, reporting macro-F1, false alarms and detection on the same 81,332 rows, with all choices fixed from training-file simulation or out-of-fold data. Given the 0.0167 same-features spread above, run 3 to 5 model seeds and do not claim a gain smaller than the seed spread; the methods expected to give under about 0.02 macro-F1 may not be distinguishable from noise on a single run.

1. **Class-balanced margin queries with a tuned weight.** Directly targets the biggest false-alarm lever. Expected: a modest false-alarm cut and a small macro-F1 rise; rare-class recovery is the likely gain. Roughly 1 day including the training-file simulation.
2. **Calibration before EM (temperature scaling fitted on out-of-fold train, then EM).** About 10 lines, cheap. Expected: small improvement in prior estimate and in false alarms, unknown size on this data.
3. **False-alarm-budget first stage** from held-out normal scores, reported as a curve. Expected: gives a controllable operating point more than a better classifier; a stage-2 attack-only model may help Fuzzers/Exploits/DoS confusions. Moderate value, cheap.
4. **Balanced bagging or stacked blend** of XGBoost, HistGB-balanced and RandomForest. Expected: false alarms likely fall, macro-F1 small change, a few minutes per run.
5. **Native categoricals or out-of-fold target encoding**, one flag or a few lines. Expected: small; useful to remove a known weak spot.
6. **Tempered class weights (beta grid)**, cheap. Expected: small macro-F1 change; useful mainly to avoid the 40.44% false-alarm failure of full balancing.
7. **Hyperparameter random search**, last, 20 to 40 minutes. Expected: small.
8. **Feature selection** for reporting only, no macro-F1 gain expected.
9. **Do not do:** SMOTE variants, focal loss on XGBoost, any deep model, or any selection that reads test labels.

Honest framing for the write-up: on published evidence 0.49 to 0.58 macro-F1 is the observed range on this split. The 0.575 result is at the top of that range but uses 1,000 test-file analyst labels, so the correct comparison is to the no-label 0.546 (prior shift plus class bias) and separately to 0.5754 with labels.

### Gaps
- No method above has a measured effect size on this project's pipeline yet; the ranking is a judgement from ablation data and analogous benchmarks.
- Whether calibration changes the EM estimate on this data is unknown until run.

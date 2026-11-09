# Label-shift and test-time prior adaptation beyond plain EM (XGBoost, UNSW-NB15)

Verification key, used on every finding. **[PDF]**: the number or sentence was string-matched in the text of the paper's PDF. **[FT]**: read in the HTML full text through a fetch tool that summarises the page (first 100k characters at most), so the value passed through a second model and was not string-matched. **[ABS]**: abstract or search excerpt only, full text not read. Project facts cite local files in this repository. All percentages and formulas under "Inferences" are my own derivations from the cited material or from project files, and none has been run on the data.

## 1. How does posterior calibration affect EM/MLLS prior estimation, and what should be fitted on out-of-fold training predictions?

### Takeaway
Calibrate before EM, on out-of-fold (OOF) training predictions, using a bias-corrected calibrator chosen by NLL, and recompute the source prior as the mean calibrated OOF posterior instead of the label frequency. In the binary case BCTS is exactly Platt scaling, so for the attack share this is a two-parameter logistic fit. The project currently does neither step.

### Cited Findings
**EM / MLLS definition**
- E-step `q(i|x) = [q(i)/p(i)] p(i|x) / sum_j [q(j)/p(j)] p(j|x)`; M-step `q(i) = (1/N) sum_k q(i|x_k)`. [FT] — [Alexandari et al. 2020](https://ar5iv.labs.arxiv.org/html/1901.06852)
- The log-likelihood is concave (Lemma B) and bounded when every source prior is at least epsilon (Lemma C); classes with zero source probability must be dropped; the appendix proves convergence only to a stationary point. [FT] — [Alexandari et al. 2020](https://ar5iv.labs.arxiv.org/html/1901.06852)

**Calibrator formulas (all fitted by minimising NLL on a held-out validation set)**
- TS: `p(y=i|x) = exp(z_i/T) / sum_j exp(z_j/T)`. VS: `exp(z_i W_i + b_i) / sum_j exp(z_j W_j + b_j)`. NBVS: VS with all `b_i = 0`. BCTS: TS plus the class-specific bias terms `b_i`. [FT] — [Alexandari et al. 2020](https://ar5iv.labs.arxiv.org/html/1901.06852)
- "in the case of binary classification, the parameterization of BCTS reduces to Platt Scaling." [PDF] — [Alexandari et al. 2020](http://proceedings.mlr.press/v119/alexandari20a/alexandari20a.pdf)
- For MNIST and CIFAR "10K examples of the training set were reserved as a held-out validation set" [PDF]; the validation sizes tested were 2000/4000/8000 (CIFAR10, MNIST), 7000/8500/10000 (CIFAR100), 500/1000/1500 (diabetic retinopathy). The same validation set served calibration, EM source-prior computation, and the BBSL/RLLS confusion matrix. [FT] — [Alexandari et al. 2020](https://ar5iv.labs.arxiv.org/html/1901.06852)

**Source prior must come from calibrated predictions**
- Lemma A: "In the absence of domain shift and in the limit of sufficient data, the EM algorithm will converge to the original priors ... if and only if" the prior equals the average predicted probability; the paper sets the source prior "to the average value of p(y=i|x) over the source-domain validation set (we use the validation set to avoid the effects of overfitting on the t[raining set])." [PDF] — [Alexandari et al. 2020](http://proceedings.mlr.press/v119/alexandari20a/alexandari20a.pdf)
- Appendix A, diabetic retinopathy, printed values: uncalibrated EM at rho=0.5, n=500 gives +2.0 with source priors from predictions and -3.4 from labels; at rho=0.9, +1.4 versus +1.0. With TS at rho=0.5, n=500: +2.2 versus -64.5. [PDF] The metric label of that table was not string-matched; adjacent DR tables report delta percent accuracy. — [Alexandari et al. 2020](http://proceedings.mlr.press/v119/alexandari20a/alexandari20a.pdf)

**Effect of calibration on estimation error**
- CIFAR10, Dirichlet alpha=0.1, n=2000, median MSE of shift weights: EM uncalibrated 0.01049, RLLS-soft uncalibrated 0.00316; EM with BCTS 0.00037, RLLS-soft with BCTS 0.00284. So uncalibrated EM loses to RLLS-soft and calibrated EM wins by about 8x. [PDF] — [Alexandari et al. 2020](http://proceedings.mlr.press/v119/alexandari20a/alexandari20a.pdf)
- TS and NBVS show more systematic bias than BCTS and VS (Figure 1, JS divergence on CIFAR10), offered as the reason TS is not the best adapter. Bias enters the ratio `q/p` in the denominator and is amplified for small source priors. [FT] — [Alexandari et al. 2020](https://ar5iv.labs.arxiv.org/html/1901.06852)
- BCTS and VS gave the best NLL even when they did not give the best ECE (CIFAR10 n=2000: NLL none 0.299, TS 0.292, NBVS 0.277, BCTS 0.274, VS 0.276). Selecting by NLL "by and large" beat selecting by ECE for post-adaptation performance (Appendix G). [FT] — [Alexandari et al. 2020](https://ar5iv.labs.arxiv.org/html/1901.06852)

**Theory (Garg et al. 2020)**
- MLLS is consistent under calibration of the classifier plus a confusion-matrix invertibility condition. Theorem 3 bounds the error as `sigma^-1 O_p(m^-1/2) + C sigma^-1 E(f)`, a finite-sample term plus a term in the source calibration error E(f). Canonical calibration is sufficient; marginal calibration is not (Appendix C). "Coarse calibration throws away information." [FT] (I did not confirm the exact definition of sigma.) — [Garg et al. 2020](https://arxiv.org/html/2003.07554v3)

**Contrary or newer positions**
- ELSA concludes "post-prediction calibration is unnecessary for our proposed method" and is stable across calibrators, but tests only image datasets and calibrated MLLS sometimes beats it (CIFAR-100, n=1500, alpha=0.1 with BCTS: MLLS 0.430, ELSA 0.686). [FT] — [ELSA, arXiv 2305.19123](https://ar5iv.labs.arxiv.org/html/2305.19123)
- SLD/EM "improves" posteriors and priors only when the number of classes is very small and the classifier is calibrated; otherwise convergence slows or fails and both priors and posteriors can worsen. [ABS] — [Esuli, Molinari, Sebastiani, ACM TOIS](https://zenodo.org/record/4468009). This conflicts in scope with Alexandari et al., who report calibrated EM winning at 10 and 100 classes; I could not read Esuli's setup to reconcile them.

**Boosted-tree calibration**
- Maximum-margin methods including boosted trees push probability mass away from 0 and 1, producing sigmoid-shaped distortion; Platt scaling and isotonic regression both improve them, and Platt does better on calibration sets under about 2000 cases. [ABS] — [Niculescu-Mizil & Caruana 2005](https://mlanthology.org/icml/2005/niculescumizil2005icml-predicting), [Obtaining Calibrated Probabilities from Boosting](https://arxiv.org/pdf/1207.1403). This evidence concerns AdaBoost-style exponential loss, not XGBoost's logistic objective.

### Inferences
- Project gap 1: `train_share` is set to `float(np.mean(y != normal))` at `ids/experiments.py:130`, which is a label frequency, the variant Lemma A warns against. Appendix A shows the uncalibrated label-frequency variant losing to the prediction-mean variant on that dataset.
- Project gap 2: EM at `ids/experiments.py:127` runs on raw posteriors of a model fitted on all training rows, with no calibrator.
- What to fit on OOF, in this order: (a) calibrator parameters, by NLL on OOF log-odds (binary) or OOF logits (10-class); (b) source prior, as the mean calibrated OOF posterior, overall and per stratum; (c) any soft confusion matrix for BBSE/RLLS; (d) the class bias of section 6.
- The project already computes 5-fold OOF posteriors (`ids/experiments.py:120`), so this needs no extra training. 175k OOF rows is far above the validation sizes used in the literature, so VS (2k parameters) is affordable for 10-class as well.
- OOF models see 80% of the data while the final model sees 100%, so a calibrator fitted on OOF may be slightly off for the final model. The clean alternative is averaging the five fold models' test posteriors so the calibrator and test scores share a fitting regime.
- Cheap self-check: with the prior set to the mean calibrated OOF posterior, one EM step on OOF returns that prior exactly. Running EM on OOF with the label-frequency prior and measuring the drift quantifies residual miscalibration without touching test data.

### Gaps
- No study I could access measures BCTS plus EM on XGBoost or on tabular intrusion data. All BCTS numbers are from image models.
- [AdapTable](https://arxiv.org/pdf/2407.10784) is the closest tabular work [ABS] but is a deep-model test-time method and out of scope for this constraint.
- A [2025 UNSW-NB15 calibration study](https://thesai.org/Downloads/Volume17No8/Paper_12-When_Calibrated_Detectors_Meet_New_Attacks.pdf) reports an error of 0.025-0.068 under the official split [ABS]; I could not confirm which error metric, so I do not rely on it.

## 2. How do BBSE, RLLS, MLLS and EM compare in estimation error, including at large shift and with many classes?

### Takeaway
MLLS and Saerens EM are the same estimator. Calibrated MLLS beats BBSE and RLLS, and its advantage grows with shift size; uncalibrated, RLLS-soft can beat it. Since the project has two classes and over 64,000 test flows in the main stratum, estimator variance is not the limiting factor, so swapping estimators alone is unlikely to fix the false alarm problem.

### Cited Findings
- BBSE: `w_hat = C_hat^-1 q_hat`; RLLS calls this "arbitrarily bad" when `C_hat` is near singular. [FT] — [Azizzadenesheli et al. 2019, RLLS](https://ar5iv.labs.arxiv.org/html/1903.09734)
- RLLS: `theta_hat = argmin_theta ||C_hat theta - b_hat||_2 + Delta_C ||theta||_2` with `b_hat = q_hat - C_hat 1` and `w_hat = 1 + lambda theta_hat`. The penalty is an l2 norm, deliberately not squared. [FT] — [RLLS](https://ar5iv.labs.arxiv.org/html/1903.09734)
- RLLS bound: `O((1/sigma_min)(||theta||_2 sqrt(log(k/delta)/((1-beta)n_p)) + sqrt(log(1/delta)/((1-beta)n_p)) + sqrt(log(1/delta)/n_q)))`. The class count k enters only through log(k/delta), against linear in k for BBSE. [FT] — [RLLS](https://ar5iv.labs.arxiv.org/html/1903.09734)
- RLLS hyperparameters: `lambda* = 1` when `n_q >= 1/(theta_max^2 (sigma_min - 1/sqrt(n_p))^2)`, else 0; intermediate lambda just above that threshold; `Delta_C` tuned by cross-validation, with 0.01 times the theoretical value reported as better in practice. On MNIST unweighted training won with very few target samples, intermediate lambda for roughly `10 <= n_q <= 500`, and `lambda = 1` above 1000. [FT] — [RLLS](https://ar5iv.labs.arxiv.org/html/1903.09734)
- "MLLS's superior performance than BBSE (or RLLS) is due to the granular calibration," not the objective; MLLS with confusion-matrix calibration performs about like BBSE. "MLLS can have 2-10x lower Mean Squared estimation Error (MSE) depending on the magnitude of the shift." [PDF for the 2-10x figure; FT for the rest] — [Garg et al. 2020](https://arxiv.org/html/2003.07554v3)
- Soft BBSL usually beats hard BBSL (CIFAR10, alpha=0.1, n=2000, none: hard 0.00443, soft 0.00309). RLLS-soft and BBSL-soft often perform nearly identically. On DR at rho=0.9, n=1500: EM with VS 0.00953 versus RLLS-soft with VS about 0.022. [FT; the 0.00953 value is PDF] — [Alexandari et al. 2020](https://ar5iv.labs.arxiv.org/html/1901.06852)
- ELSA estimating equation: `(1/n){H(w)A w^(-k) + H(w) v} - (1/m) H*(w) 1 = 0`, solved by fixed point, cost about the same as uncalibrated MLLS. [FT] — [ELSA](https://ar5iv.labs.arxiv.org/html/2305.19123)
- ELSA tables (mean MSE after trimming 5% extremes). CIFAR-10 at (n=500, alpha=0.1): BBSE-soft none 2.073e-2, MLLS none 3.490e-2, ELSA none 2.790e-3, MLLS BCTS 2.941e-3. CIFAR-100 uncalibrated at (1500, 0.1): BBSE-hard 8.969, RLLS-soft 4.429, MLLS 3.451, ELSA 1.086 (units not printed); at (1500, 1.0) ELSA is worse at 2.328 versus MLLS 1.504. [FT] — [ELSA](https://ar5iv.labs.arxiv.org/html/2305.19123)

### Inferences
- Large shift: the published evidence agrees that calibrated MLLS holds up best, and uncalibrated MLLS is the weakest. Many classes: the ranking is not stable in the uncalibrated case; for 10 classes, calibrate.
- For k=2, the soft-confusion BBSE system is 2x2 and MLLS with a calibrated probability uses strictly more information, so expect the two to agree closely on a large target and diverge only under miscalibration.
- With `m` in the tens of thousands, the binomial standard error on a share is under 0.5 points (section 3), so bias (miscalibration, misspecified shift) dominates variance. RLLS's shrinkage addresses variance, so it is more useful for small strata than for the main stratum.
- ELSA is a reasonable second check if calibration cannot be fixed; it has no published tabular evidence that I found.

### Gaps
- No head-to-head of these estimators on gradient-boosted tabular models was found. [A semiparametric efficient approach](https://arxiv.org/pdf/2211.04274) was surfaced but not read.
- I could not open [The Hitchhiker's Guide to Prior-Shift Adaptation](https://openaccess.thecvf.com/content/WACV2022/papers/Sipka_The_Hitchhikers_Guide_to_Prior-Shift_Adaptation_WACV_2022_paper.pdf), which may contain a broader comparison.

## 3. Is there published work on group-conditional or stratified prior shift, what assumptions does it need, and when does per-group EM fail?

### Takeaway
Yes, and it matches this situation closely. Group-Conditional Prior Probability Shift, the Conditional Probability Shift Model and Sparse Joint Shift all use the same correction, `q(y|x,z) ∝ p(y|x,z) q(y|z)/p(y|z)`, and all require `p(x|y,z)` to be invariant. Per-stratum EM is the saturated case. It should fail on small or degenerate strata, on strata where posteriors barely vary, and wherever `p(x|y,z)` itself shifts.

### Cited Findings
**Group-Conditional Prior Probability Shift (GPPS), 2026 preprint**
- Definition: target and source class-conditionals of X given (Y=y, A=a) match for every group and label; `P(Y=1|A=a)` may differ and `P(A=a)` may change too. [FT] — [GPPS](https://arxiv.org/html/2602.05144v1)
- Estimator: EM or BBSE run on the target samples of each group, with the source prevalence estimated per group. Correction (Eq. 21): `w1,a = pi_tgt,a / pi_src,a`, `w0,a = (1-pi_tgt,a)/(1-pi_src,a)`, `p_tgt(1|x,a) = w1,a p_src / (w0,a + (w1,a - w0,a) p_src)`, with the source posterior calibrated first. [FT] — [GPPS](https://arxiv.org/html/2602.05144v1)
- Invariant under GPPS: per-group TPR, FPR, AUC and equalized odds. Not invariant: acceptance rate and PPV (Cor. 4.2, Thm. 4.3). Target risk (Thm. 6.1) is `sum_a P_tgt(A=a) [pi_tgt,a (1-TPR_a) + (1-pi_tgt,a) FPR_a]`, with TPR and FPR estimable from source data. [FT] — [GPPS](https://arxiv.org/html/2602.05144v1)
- Sample size: with "sufficient unlabeled target data (m>=500 per group)," EM versus BBSE barely matters; prevalence error "follows the theoretical O(1/sqrt(m)) rate." Theorem C.1 bounds the DP-gap error by `sum_a (C1/(kappa sqrt(m_a)) + C2/sqrt(n_a)) sqrt(log(|A|/delta))`, with `kappa` a lower bound on `TPR_a - FPR_a`. No results below m=500 are in the text I read. [FT] — [GPPS](https://arxiv.org/html/2602.05144v1)
- Effect sizes (fairness metric, not false alarms): UCI Adult, semi-synthetic, DP gap 0.189 to 0.013 at accuracy 0.846 to 0.821. Authors' limits: guarantees assume exact GPPS and group labels at deployment; multi-class left as an extension. [FT] — [GPPS](https://arxiv.org/html/2602.05144v1)

**Conditional Probability Shift Model (CPSM)**
- Assumption: `p(y|z) != q(y|z)` and `p(x|y,z) = q(x|y,z)`. Theorem 1: `q(y|x,z) ∝ p(y|x,z) q(y|z)/p(y|z)`, without needing p(z) or q(z). Fit `p(y|z)` by multinomial regression and `p(y|x,z)` by any probabilistic classifier on source; fit `q(y|z)` on target by EM with a concave M-step. Experiments run 500 iterations and threshold at the estimated target prior. [FT] — [CPSM](https://ar5iv.labs.arxiv.org/html/2503.02583)
- Example result (MIMIC, COPD, logistic regression, a=0.05, k=0.7): balanced accuracy CPSM 0.796, SEES 0.608, MLLS 0.626, BBSC 0.612, naive 0.508. CPSM's cost is 91.4 s against 0.123 s for MLLS. The shift is simulated by age/gender selection and the comparison is the authors' own. [FT] — [CPSM](https://ar5iv.labs.arxiv.org/html/2503.02583)
- Authors' limits: shift not tested for significance; z not identified from data; robustness to violations unchecked; SEES can edge CPSM on balanced accuracy with neural base classifiers. [FT] — [CPSM](https://ar5iv.labs.arxiv.org/html/2503.02583)

**Sparse Joint Shift (SJS)**
- Definition: `Q_i[H|F] = P_i[H|F]`, with the class-conditional law given the shifted features invariant. Conditional correction (Prop. 4.5, Eq. 9b): `Q[A_i|H] = (Q[A_i|F]/P[A_i|F]) P[A_i|H] / sum_j (Q[A_j|F]/P[A_j|F]) P[A_j|H]`. Trivial F gives ordinary prior shift. [FT] — [Tasche 2023](https://arxiv.org/html/2303.16971v3)
- Identifiability needs a rank condition (Theorem 4.7); if `sigma(F, F')` is sufficient for H, the rank is at most 1 and the theorem cannot be applied (Prop. 4.10). Estimation (Eq. 23) maximises `E_Q[log sum_i phi_i P[A_i|H]/P[A_i]]` over non-negative F-measurable `phi_i`, subject to `E_P[sum_i phi_i P[A_i|H]/P[A_i]] = 1`, with `E_{P_i}[phi_i] = Q[A_i]`. [FT] — [Tasche 2023](https://arxiv.org/html/2303.16971v3)
- Tasche says the SEES algorithms have inconsistencies, including that better fit by one feature set does not imply a more appropriate SJS model. [FT] — [Tasche 2023](https://arxiv.org/html/2303.16971v3). SEES itself reports up to an order of magnitude lower shift-estimation error than existing approaches, and may be marginally worse than BBSE under pure label shift. [ABS] — [Chen, Zaharia, Zou 2022](https://arxiv.org/abs/2209.08436)

**Why small or ill-conditioned strata fail**
- Bias is amplified when source priors are small; every source prior must be at least epsilon (Lemmas in [Alexandari et al.](https://ar5iv.labs.arxiv.org/html/1901.06852)). [FT]
- Error scales with `1/sigma_min` of the confusion matrix ([RLLS](https://ar5iv.labs.arxiv.org/html/1903.09734)) and with `1/kappa`, the per-group separation ([GPPS Theorem C.1](https://arxiv.org/html/2602.05144v1)). [FT]

### Inferences
Project data, `results/ttl_shift.csv` (attack shares here read test labels, so they may support diagnosis only and must not feed adaptation):

| sttl | train rows | train attack | test rows | test attack | odds ratio |
|---|---|---|---|---|---|
| 62 | 17,681 | 0.8774 | 10,374 | 0.6020 | 4.73 |
| 254 | 114,743 | 0.9021 | 54,049 | 0.7216 | 3.55 |
| 0 | 3,162 | 0.0958 | 1,048 | 0.0582 | 1.71 |
| 31 | 39,455 | 0.0000 | 16,702 | 0.0000 | undefined |

- The merged 62/254 stratum has 64,423 test rows, about 19,176 of them normal. If 9,691 of the 9,693 false alarms (99.98%) fall there, in-stratum FAR is about 50.5%.
- From the rounded shares, the merged odds ratio is 3.78 (the 3.76 given in the brief is presumably from unrounded counts). A global correction using the true overall share moves log-odds by ln(1.74) = 0.55; the stratum needs ln(3.76) = 1.32, about 2.4x more. On train-scale posteriors, the flip point for a decision moves from 0.5 to 0.635 under global correction and to 0.79 under stratum correction.
- Class-balanced training moves log-odds by about ln(0.681/0.319) = 0.76, between the two, which is consistent with its 15.7% FAR sitting below global EM's 23.4%. This is a first-order argument only; tree models refit, they do not just shift.
- Per-stratum EM is a saturated CPSM and an instance of Eq. 9b. Recipe: strata {62, 254, rest}; for each stratum a with enough rows, `pi_s,a` = mean calibrated OOF attack posterior within a; run the existing `em_attack_share` on calibrated test posteriors within a; call the existing `prior_shift` with the stratum's masks. Three parameters, seconds of CPU.
- Failure cases specific to this table. sttl=31: source attack share 0, so Lemma C's epsilon condition fails; leave it uncorrected. sttl=0: only 1,048 test rows and about 61 attacks; pool it into "rest" or shrink it. Band 62 at 10,374 rows is comfortably above the m>=500 guidance.
- Binomial standard error of a share near 0.7 is about 0.046, 0.021 and 0.010 at m=100, 500 and 2000, before the `1/sigma_min` or `1/kappa` inflation. Below a few hundred rows, shrink toward the global estimate. A Beta-prior MAP M-step centred on the global share does this: `pi = (sum r_k + s pi_global) / (N + s)`, with `s` the prior strength in pseudo-rows. This is my own derivation.
- Identifiability check per stratum: compute the soft confusion matrix from calibrated OOF posteriors and report `sigma_min`. If the model has learned sttl band as nearly sufficient, posteriors are near-constant within the band, `sigma_min` is small and EM is close to unidentified. This is the same condition as Tasche's Prop. 4.10.
- Label-free misspecification checks. (1) Within a stratum, compare the observed test share of a feature bin with the mixture `pi_hat P_s(bin|attack,a) + (1 - pi_hat) P_s(bin|normal,a)`; a large gap means `p(x|y,a)` shifted. (2) Test whether 10-class label shift already explains the band shift: compare the observed test band share with `sum_c pi_hat_t(c) P_s(band|c)`. Agreement would mean the group-conditional shift is a by-product of attack-mix change.
- A diagnostic that reads test labels, for reporting only: FPR is prior-invariant under GPPS, so a fixed rule's in-stratum FAR should match between OOF and test. No OOF FAR is stored in `results/`. If OOF in-stratum FAR is far below about 50%, then `p(x|normal, stratum)` has shifted, the "attack share drives false alarms" account is incomplete, and EM of any kind is misspecified. Run this before investing in stratified EM.
- Stratifying on sttl has a security cost. CLAUDE.md already records that rewriting sttl evades the detector, and a stratum keyed on sttl lets the attacker choose which correction applies. Consider strata from TTL-free features for the TTL-free model.
- Concept shift cannot be separated from prior shift by EM. The project's identical-flows-different-labels finding means some of what EM absorbs may be label noise.

### Gaps
- I found no intrusion-detection application of GPPS, CPSM or SJS.
- [MAPLS](https://openaccess.thecvf.com/content/WACV2024/papers/Ye_Label_Shift_Estimation_for_Class-Imbalance_Problem_A_Bayesian_Approach_WACV_2024_paper.pdf) (Bayesian MAP label shift) returned HTTP 403, so its update rule and prior strength are unverified.
- The GPPS and CPSM papers are arXiv preprints; I did not confirm peer review. GPPS's small-m learning curves are described only as figures.
- SEES was read only at abstract level. Tasche's Appendix C and any cell-size discussion were beyond the portion I read.
- A general stratum-size threshold for EM below 500 is not published in what I could read.

## 4. Does discriminative importance weighting for covariate shift (train-vs-test domain classifier) help when label shift is also present, and how are weights clipped?

### Takeaway
Not as the correction here. Covariate-shift weighting assumes `p(y|x)` is unchanged, which is false under label shift, and combining it with EM risks correcting twice. Use the domain classifier as a label-free way to find strata, and if weights are used, cap them and report effective sample size. I found no published clipping value for this exact setting.

### Cited Findings
- Covariate shift: `p(x)` changes with `p(y|x)` fixed. Label shift: `p(y)` changes with `p(x|y)` shared. [FT] — [RLSbench](https://ar5iv.labs.arxiv.org/html/2302.03020)
- A domain classifier's posterior odds, with a sampling-prior correction, give the density ratio. Learned weights can diverge from true ratios: residual train/test divergence raises variance, and overfitting gives overconfident predictions and very small weights. [ABS] — [Unsupervised Calibration under Covariate Shift](https://arxiv.org/pdf/2006.16405)
- Effective sample size: the [Wang & Rudin](https://arxiv.org/pdf/1711.10938.pdf) excerpt gives N divided by the sum of squared estimated weights [ABS], while a secondary [glossary](https://qubittool.com/glossary/covariate-shift) gives `(sum w)^2 / sum(w^2)` [ABS]. The two agree only under a particular weight normalisation, which I did not confirm. The second form needs no normalisation.
- "even when the IW function w(x) is known exactly, the use of it may not be optimal"; clipping "can improve the convergence rates of the IW-KRR using the true IW function if the clipping threshold is chosen appropriately (Theorem 10)." Under a well-specified model, uniform weighting is consistent under covariate shift; "the IW correction may be needed even for nonparametric models" under misspecification. [FT; the section defining the truncated weight and any threshold was beyond what I read] — [When is Importance Weighting Correction Needed](https://ar5iv.labs.arxiv.org/html/2303.04020)
- RLSbench (560 distribution-shift pairs including tabular): label-marginal re-weighting improves accuracy "often by 2-10% accuracy points" under large label-proportion shifts and by under 0.5% with no shift, and can slightly hurt some methods at small shift. Relaxed label shift "violates the conditions required for consistency of label shift estimation techniques," yet the estimators still help in practice. RLLS is its default estimator. [FT] — [RLSbench](https://ar5iv.labs.arxiv.org/html/2302.03020)
- Sparse covariate shift equals covariate shift intersected with conditional distribution invariance (Remark 4.18), and SJS does not in general imply covariate shift or prior shift. [FT] — [Tasche 2023](https://arxiv.org/html/2303.16971v3)

### Inferences
- Under pure label shift the x-marginal ratio is `p_t(x)/p_s(x) = sum_y w(y) p_s(y|x)`, a mixture of the correct weights but not those weights. Reweighting by it trains toward a target whose `p(y|x)` has been held at the source's, which is the wrong posterior.
- Weighting and EM together double-correct unless the EM source prior is recomputed as the weighted training prior, as `ids/experiments.py:110` already does with `fb_share`.
- The useful role here is diagnostic. Fit a train-vs-test classifier on features only (no labels of either side, allowed by the no-test-labels rule, with cross-fitted probabilities). Report its AUC and top features, and take the top-ranked categorical feature as the candidate stratum. This also repairs the provenance issue in section 5.
- If weights are still wanted: cross-fit the domain classifier, compute `r = (p/(1-p)) (n_s/n_t)`, cap at a percentile of `r` chosen against an ESS target using `(sum w)^2 / sum(w^2)`, and report the cap and ESS. Any specific percentile or ESS target is an engineering choice, because I could not verify a published value.
- With a strong group-conditional shift, a stratum-level EM (3 parameters) is much lower variance than a full-feature ratio model. The domain classifier adds risk without an expected gain.

### Gaps
- I did not verify a published clipping threshold for classifier-based weights. Bickel/Scheffer's discriminative covariate-shift paper, truncated importance sampling (Ionides) and Pareto-smoothed importance sampling were not checked, so they are unverified leads only.
- I found no paper combining a domain classifier with EM prior correction on tabular data.

## 5. What is the correct way to report a transductive adaptation result without estimating and scoring on the same flows?

### Takeaway
I found no paper that sets a standard for this; the procedure below is my synthesis. Split the unlabeled test flows and estimate on one side while scoring on the other (cross-fit), and separately address the larger leak: the stratum was chosen after inspecting test-label errors.

### Cited Findings
- Project fact: `improve` in `ids/experiments.py:114-143` estimates the share on `rest` (the flows no analyst labelled) and scores on the same `rest`, so the present design is transductive. Its docstring states "All scored on the same test flows."
- Artificial prevalence protocol: from one held-out set, generate many subsamples with different target prevalences, drawn across [0,1] in one common setup, typically credited to Forman (2005), and test every method on exactly the same samples. Variants include grid, uniform-simplex and Dirichlet protocols. [ABS] — [Calibration, Quantification and Accuracy Prediction under Dataset Shift](https://arxiv.org/pdf/2505.11380), [QuaPy protocols manual](https://gitea1.its.isti.cnr.it/moreo/QuaPy/raw/branch/ieee/docs/source/manuals/protocols.md)
- Label-shift papers report variability through repeated sampling: Alexandari et al. use 10 models by 10 trials, 100 experiments per setting [FT] ([link](https://ar5iv.labs.arxiv.org/html/1901.06852)); Garg et al. use 100 sampled datasets per setting [FT] ([link](https://arxiv.org/html/2003.07554v3)).
- RLSbench picks hyperparameters on source hold-out only and reports oracle results only in appendices. [FT] — [RLSbench](https://ar5iv.labs.arxiv.org/html/2302.03020)
- For test-time adaptation the common practice of hyperparameter choice may not improve accuracy and can hurt, and even with test labels selection remains hard. [ABS] — [Zhao et al. 2023, On Pitfalls of Test-Time Adaptation](https://proceedings.mlr.press/v202/zhao23d.html)
- Under GPPS, target risk can be predicted from source-estimated TPR/FPR and target prevalences (Thm. 6.1) [FT] — [GPPS](https://arxiv.org/html/2602.05144v1), which gives a label-free forecast to compare with the scored result.

### Inferences
Protocol, in increasing strength:
1. Cross-fit. Partition the test flows into K folds (K=5). For each fold, estimate `pi_hat_t,a` on the other K-1 folds and apply it to the fold. Pool the scores and report mean and spread. With three parameters and tens of thousands of rows per stratum, this should barely differ from transductive numbers, and the small difference is itself the honest evidence.
2. Train-side replication. Hold out a training fold, resample it to the estimated stratum prevalences (APP-style), run the entire pipeline, and compare estimated with true shares. This tests the method where labels are legitimately available.
3. Reporting-only oracle. A baseline using true stratum shares bounds the gain from any prior estimator. It reads test labels, so label it as a ceiling, as the project's existing ceiling analysis is. Report estimation error as `|pi_hat - pi_true|` per stratum.
4. Confidence intervals: bootstrap the test flows for FAR and macro-F1.

The larger issue is provenance. The sttl stratum was identified from a false-alarm analysis that reads test labels (99.98% of false alarms, and the odds ratios). Cross-fitting does not cure that. Either re-derive the stratum from a rule that uses only training labels and unlabeled test features (domain classifier in section 4, or OOF training errors) and state that rule in advance, or label stratified results as post-hoc exploratory. The rule's output should be shown to independently reach sttl. Calibrator type and strata granularity must likewise be selected on OOF data only.

### Gaps
- No source I found addresses cross-fitting for label-shift adaptation directly; that is my recommendation by analogy to sample-splitting. Zhao et al. was read only at abstract level.
- A prequential (train on past, adapt on next window) evaluation would be stronger if the CSV order were temporal. I did not verify whether the official split files preserve time order, so I am not recommending it.

## 6. Decision-threshold and macro-F1 optimisation after prior correction: how should calibration, prior shift and class bias be ordered?

### Takeaway
Order: OOF posteriors, then calibration, then source priors from calibrated OOF, then per-stratum EM and posterior correction on test, then class bias tuned on OOF posteriors transformed to the estimated target prevalences. Prior-dependent metrics such as F1 are not invariant, so a bias tuned at the training prior is tuned for the wrong distribution. Theory for macro-F1 specifically is thin, and coordinate ascent stays a heuristic.

### Cited Findings
- Post-hoc logit adjustment (Eq. 9): `argmax_y [f_y(x) - tau log pi_y]`, Fisher consistent for balanced error. `tau` can be tuned on holdout calibration, and the paper's results fix `tau = 1`. The paper does not mention macro-F1 and gives no formal result for a different target prior. [FT] — [Menon et al. 2021](https://ar5iv.labs.arxiv.org/html/2007.07314)
- For ratio-of-linear metrics, a loss matrix exists whose Bayes-optimal rule is optimal for the original metric (Prop. 8); the example H-mean optimum is `argmax_i w_i* eta_i(x)`, with weights depending on the distribution and the optimal confusion matrix. Macro-F1 appears in its table of metrics, but it is a sum of per-class ratios, so Prop. 8 does not directly cover it. A naive plug-in search over loss matrices is evaluated "on a held-out validation data set" and is exponential in the number of classes; the paper uses Frank-Wolfe or bisection over the confusion-matrix set instead. [FT; the excerpt was truncated before its experiments] — [Consistent Multiclass Algorithms for Complex Metrics and Constraints](https://ar5iv.labs.arxiv.org/html/2210.09695)
- Under GPPS, per-group TPR and FPR are invariant but PPV is not (Cor. 4.2 and the following). Threshold selection happens after posterior correction in TAP-GPPS. [FT] — [GPPS](https://arxiv.org/html/2602.05144v1)
- CPSM thresholds at the estimated target prior `q(y=1)`. [FT] — [CPSM](https://ar5iv.labs.arxiv.org/html/2503.02583)
- Because calibration changes `p(y|x)`, the source prior has to be recomputed from the calibrated predictions used. [FT] — [Alexandari et al. 2020](https://ar5iv.labs.arxiv.org/html/1901.06852)
- Project fact: `ids/experiments.py:121` tunes bias on raw OOF posteriors at the training prior; `:135` adds that bias after the prior shift on test. `ids/adapt.py:39` fixes Normal's bias at 0 and leaves FAR to `prior_shift`.

### Inferences
**Recommended pipeline (each step label-free on the test side):**
1. 5-fold OOF posteriors on train (already computed).
2. Fit calibrator on OOF by NLL: Platt on attack log-odds for binary; BCTS or VS for 10-class. Compare by NLL on a held-out fold.
3. Source priors: mean calibrated OOF attack posterior, overall and per stratum.
4. Apply the calibrator to test posteriors, ideally from the five fold models averaged.
5. EM per stratum (section 3), using the stratum-level source prior. Stratify on a rule fixed in advance (section 5).
6. Correct test posteriors per stratum with `prior_shift`.
7. Transform OOF posteriors with the same per-stratum weights and tune class bias on them, scoring macro-F1 with `sample_weight = w_a(y)` so the OOF confusion matrix matches the estimated target prevalences. Under GPPS, weighting source per-class conditional rates by target prevalences is what Thm. 6.1 implies.
8. Add the bias to the corrected test log-posteriors.
9. Cross-fit steps 5-8 across the test folds for reporting (section 5).

**Why this order:** bias is optimal only for the distribution it was tuned on; step 7 gives it a distribution matching step 6. Since `tune_class_bias` already takes log-posteriors and labels, this needs a weight argument passed to `f1_score` rather than new machinery.

**FAR is not a prior-correction target in the usual sense.** FPR of a fixed rule is prior-invariant, so prior correction only changes which rule is applied. If a fixed FAR is the goal, choose per-stratum thresholds on OOF normals (needs no EM). That transfers to test only if `p(x|normal, a)` is invariant, which the check in section 3 tests. That is the direct baseline that per-stratum EM must beat.

**Shortlist for this project, in priority order:**
1. Check OOF versus test in-stratum FAR before anything else (section 3). If they disagree, EM of any kind is misspecified.
2. Platt/BCTS on OOF plus prediction-mean source prior (section 1). This is a small change and has the strongest published support.
3. Per-stratum EM with three strata (GPPS/CPSM/SJS), justified by a stratum-selection rule that does not read test labels.
4. Reweighted class-bias tuning (step 7).
5. RLLS or MAP shrinkage only for small strata, such as sttl=0.
6. Skip domain-classifier reweighting as a correction; keep it as a stratum-finder.

Expected effects are not transferable from the literature. The closest published effects are the 2-10 accuracy points of RLSbench and CPSM's gains on simulated selection shifts, neither of which is on intrusion data.

### Gaps
- I found no proof of consistency for a logit-adjusted, prior-corrected plug-in rule under macro-F1, and no paper that compares calibrate-shift-bias orderings experimentally. The ordering is derived, not benchmarked.
- A [threshold-moving study](https://arxiv.org/pdf/1606.08698) reports empirical macro-F1 results for post-training thresholds [ABS], but I did not read it, and did not verify any applied network-security paper using prior correction on UNSW-NB15. The one [recent NIDS shift paper](https://arxiv.org/pdf/2508.15100) surfaced [ABS] is a detection method and does not re-estimate priors by EM.

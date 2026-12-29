# Published results on the official UNSW-NB15 split, for a fair comparison table

How to read these notes:

- "Official split" means training on the 175,341-flow file and testing on the 82,332-flow file.
- **[PDF]** = I extracted the paper's text and read the numbers in it. **[WEB]** = I opened the full-text page through a page-reading tool, which reports the page's figures; I did not see the raw page. **[EARLIER]** = read in full text in an earlier session, blocked today. **[ABSTRACT]** and **[SNIPPET]** mean only that.
- **(derived)** = I calculated the value from published rates or a published confusion matrix. The paper does not print it.
- FAR = share of normal flows flagged as attacks. DR = share of attacks flagged. Macro-F1 is unweighted unless "weighted" is written.

## 1. Which studies train on the official training file and test on the untouched official test file?

### Takeaway
Eight studies in Tables A and B do so, and four of them are from September to December 2026. The 95% to 99.9% results that I checked come from merged and re-split data, from oversampling before cross-validation, or from raw-file subsets, so they are not comparable. One exception, Zoghi and Serpen, reports 97.80% on the official split.

### Cited Findings

**Table A. Binary task, official split**

| Study | Method | Features | Accuracy | Macro-F1 | Attack F1 | FAR | DR | Test labels used? | Read |
|---|---|---|---|---|---|---|---|---|---|
| [Morshed, IJCA, Nov 2026](https://ijcaonline.org/archives/volume187/number155/morshed-ijca-2026-e04de6503f89.pdf) | XGBoost, threshold 0.5, 3 seeds | 42 | 87.13 | 0.865 (derived) | 89.37 | 26.5 | 98.24 | No | PDF |
| Same | XGBoost, threshold set for 1% FAR on validation | 42 | 92.79 (derived) | 0.928 (derived) | 0.933 (derived) | 4.9 | 90.9 | No | PDF |
| Same | Random forest, threshold set for 1% FAR on validation | 42 | 91.5 (derived) | 0.915 (derived) | 0.919 (derived) | 3.1 | 87.1 | No | PDF |
| [Abbasi et al., Electronics 15(24):5828, 11 Dec 2026](https://www.mdpi.com/2079-9292/15/24/5828) | LightGBM, threshold set for 1% FAR on validation | 42 | 92.96 (derived) | 0.929 (derived) | 0.935 | 6.1 | 92.2 | No | WEB |
| Same | LightGBM **without the three TTL features** (LGBM-SF) | 39 (42 minus 3) | 92.71 (derived); 87.0 at threshold 0.5 | 0.927 (derived) | 0.933 (derived) | 5.8 | 91.5 | No | WEB |
| Same | XGBoost without the three TTL features (XGB-SF) | 39 (42 minus 3) | 92.59 (derived); 86.9 at threshold 0.5 | 0.926 (derived) | 0.931 (derived) | 5.7 | 91.2 | No | WEB |
| [Alhloul et al. (FTT-IDS), Future Internet 18(12):700, 17 Dec 2026](https://www.mdpi.com/1999-5903/18/12/700) | Random forest baseline (best binary F1 in its table) | 42 | 88.09 (derived) | 0.877 (derived) | 89.98 | 23.00 | 97.14 | No, for these figures | WEB |
| [Disha and Waheed, Cybersecurity 5:1, 2022](https://cybersecurity.springeropen.com/counter/pdf/10.1186/s42400-021-00103-8) | Decision tree with GIWRF selection | 20 | 93.01 | 0.929 (derived) | 93.72 | 9.14 | 94.76 (derived) | Not established | EARLIER |
| [Kasongo and Sun, J. Big Data 7:105, 2020](https://d-nb.info/1224531647/34) | Decision tree with XGBoost selection | 19 | 90.85 (inconsistent, see below) | not given | 88.45 | not given | 98.38 | Trained and validated on training file only | PDF |
| [Zoghi and Serpen, arXiv:2205.06177](https://arxiv.org/abs/2205.06177); journal version CPE 36(25):e8242, 2024 | Balanced bagging + XGBoost + Hellinger RF + score adjustment | 24 (8 for the RF) | **97.80** | 0.978 (derived) | 0.980 (derived) | **2.76** | **98.26** | None stated | PDF |

**Table B. 10-class task, official split**

| Study | Method | Features | Accuracy | Macro-F1 | FAR | DR | Test labels used? | Read |
|---|---|---|---|---|---|---|---|---|
| [Alhloul et al. (FTT-IDS), 2026](https://www.mdpi.com/1999-5903/18/12/700), peer-reviewed | Histogram gradient boosting baseline (best macro-F1 in its table) | 42 | 67.26 | **49.05** | 40.62 | 99.71 | No, for these figures | WEB |
| Same | Random forest baseline (best accuracy) | 42 | 75.07 | 48.66 | 23.00 | 97.14 | No | WEB |
| Same | Proposed transformer ensemble | 42 | 70.87 | 48.49 | 37.62 | 99.62 | No | WEB |
| [Morshed, 2026](https://ijcaonline.org/archives/volume187/number155/morshed-ijca-2026-e04de6503f89.pdf) | XGBoost, class-balanced | 42 | not given | **52.1** | 37.2 (derived: Normal recall 62.8) | not given | No | PDF |
| Same | XGBoost, unweighted | 42 | 74.98 (derived) | 51.5 | 24.6 (derived: Normal recall 75.4) | not given | No | PDF |
| [Aldweesh (XTrust-Chain), Research Square preprint, Sept 2026](https://doi.org/10.21203/rs.3.rs-10779296/v1), not peer-reviewed | LightGBM, tuned on training-side validation | 196 after encoding | 71.51 | **52.99** | not given | not given | No | PDF |
| [Zoghi and Serpen](https://arxiv.org/abs/2205.06177) | Ensemble before score adjustment | 24 | 79.35 (derived) | 0.489 (derived) | 6.64 (derived) | 91.60 (derived) | None stated | PDF |
| Same | Ensemble after score adjustment | 24 | **87.71** (derived) | **0.583** (derived) | 2.76 (derived) | 98.26 (derived) | None stated | PDF |
| [Divekar et al., 2018](https://arxiv.org/abs/1811.05372) | Random forest; decision tree | not established | not given | 0.467; 0.495 (derived from rounded per-class F1). **Weighted** F1: 77; 76 | not given | not given | None stated | PDF |
| [Kasongo and Sun, 2020](https://d-nb.info/1224531647/34) | ANN | 19 | 77.51 | not given; its "F1" 77.28 looks **weighted** (its recall equals its accuracy) | not given | not given | No | PDF |

**Public repositories on the official split (not peer-reviewed; use as cross-checks, not as slide rows). All WEB.**
- Two-stage random forest whose binary detector drops the TTL features (39 inputs): 10-class macro-F1 0.5066, DR 95.95%, FAR 16.87%. The threshold came from training folds with a 5% FAR target. — [naviarok](https://github.com/naviarok/network-intrusion-detection)
- XGBoost 10-class: macro-F1 0.5219, accuracy 69.67%, FAR 36.21%. — [Adi00006](https://github.com/Adi00006/unsw-nb15-intrusion-detection)
- Random forest 10-class: macro-F1 0.513, accuracy 74.8%; binary FAR 26.7% at recall 98.5%. The author says the best model was picked by test macro-F1, so it is slightly optimistic. — [belaidaziz](https://github.com/belaidaziz/Packet-Classifier)
- Random forest binary: accuracy 88.76%, macro-F1 0.8832, FAR 22.68%, recall 98.09%, with the threshold frozen on training validation. — [anjanadc06](https://github.com/anjanadc06/nids-unsw-nb15-robustness)

**Not comparable, and why**

| Study | Reported | Why it is excluded | Read |
|---|---|---|---|
| [Talukder et al., 2024](https://arxiv.org/abs/2401.12262) | 99.59% (RF), 99.95% (ET) accuracy | Oversampling is an earlier step than the 10-fold split, so copies of one flow can sit on both sides | Split step: PDF. Accuracy: ABSTRACT, from earlier notes |
| [Mezher et al., IJSSE, July 2026](https://iieta.org/journals/ijsse/paper/10.18280/ijsse.160714) | 10-class accuracy 83.43%, macro-F1 59.16%, weighted F1 81.61% | Official files pooled, then stratified 80/20. The authors warn against numerical comparison with official-split studies | WEB |
| [Nazir et al., Scientific Reports, Sept 2026](https://www.nature.com/articles/s41598-026-72373-6) | Accuracy 88.26%, macro-F1 68.22%, macro-averaged FPR 1.25% | 60,889-flow subset of the raw files, de-duplicated, split 70/15/15 | WEB |
| [Yin et al. (IGRF-RFE), 2023](https://arxiv.org/abs/2203.16365) | Accuracy 84.24%, **weighted** F1 82.85%, 23 features | Half of the official **test** file became the validation set (68:16:16), so test-file labels were used for tuning. The results table lists only 6 classes | PDF |
| [Sarhan et al., 2022](https://arxiv.org/abs/2101.11315) | Worms detection 5.26% | 70/30 re-split | EARLIER |
| [Yang et al. (DarkHunter)](https://arxiv.org/abs/2105.09157) | Accuracy 90.81% binary, 80.18% multi-class, FAR 17.71% | Random 70/30 split of selected records | PDF |
| [Arcos-Argudo et al., Algorithms, May 2026](https://www.mdpi.com/1999-4893/19/5/389) | Binary macro-F1 0.9932 | Five seeded partitions with 51,535 test flows, not the official 82,332 | WEB |

**What the split choice is worth**
- Ten classifiers averaged MCC 0.6944 on the official split against 0.8201 on a random split of the same sizes. Duplicates explain only 0.0058 of that gap. (Repository of a thesis, not peer-reviewed.) — [aktaruzzamanelious](https://github.com/aktaruzzamanelious/nids-partition-effects)
- XGBoost FAR was 27.8% on the official split and 8.0% on a pooled random 70/30 split. (Repository.) — [AlexNCyber](https://github.com/AlexNCyber/UNSC-NB15-Leakage-Aware-Intrusion-Detection-System)

### Inferences
- Derived binary values use 45,332 attacks and 37,000 normals. The method reproduces the printed F1 for Disha (0.9372 against 93.72), FTT-IDS random forest (0.8998 against 89.98), Morshed XGBoost (0.8936 against 89.37) and Abbasi XGBoost (0.934 against 0.934). That also supports the figures read through the page tool.
- Kasongo and Sun's 90.85% does not agree with their own precision (80.33) and recall (98.38). Those imply 85.84% accuracy and about 29.5% FAR. Do not use 90.85% as a benchmark row without that note.
- The project's plain XGBoost (87.2% accuracy, FAR 26.2%, DR 98.2%) nearly matches Morshed's independent XGBoost (87.13%, 26.5%, 98.24%). This is good evidence that the baseline is fair and not weakened.

### Gaps
- Disha and Waheed's page and PDF redirected to a login handshake today. The figures and the partition quote come from the earlier full-text read. I could not check whether the 20-feature cut-off was picked on test accuracy.
- [Kasongo 2023](https://doi.org/10.1016/j.comcom.2022.12.010) (87.07% binary, 78.40% multiclass) is ABSTRACT only and its split is unconfirmed, so it is left out.
- [Arcos-Argudo et al., Mathematics, July 2026](https://www.mdpi.com/2227-7390/14/15/2687) preserve the official split but use only a few common features. Binary F1 is about 0.745. The per-model tables did not load.
- [BARS, arXiv:2607.13203](https://arxiv.org/abs/2607.13203) uses the canonical split and reports FPR 0.322 against 0.380 for its nearest rival. Its macro-F1 of 0.326 is SNIPPET only and its task is unclear, so it is left out.
- Search coverage was partial. IEEE Xplore, ScienceDirect and Wiley were not searched directly, so other official-split studies may exist.

## 2. What are the best honest results on the official split, and does anyone report 10-class macro-F1?

### Takeaway
Yes. The earlier project report said no peer-reviewed paper states a 10-class macro-F1 on this split. That is now out of date: FTT-IDS (December 2026) states 49.05% at best and Morshed (November 2026) states 52.1%. The highest printed value I found is 52.99%, in a preprint. The highest value overall is Zoghi and Serpen's 0.583, which is derived and carries a doubt.

### Cited Findings
- **10-class, label-free, macro-F1 stated by the authors:** 49.05% ([FTT-IDS](https://www.mdpi.com/1999-5903/18/12/700)), 52.1% ([Morshed](https://ijcaonline.org/archives/volume187/number155/morshed-ijca-2026-e04de6503f89.pdf)), 52.99% ([XTrust-Chain preprint](https://doi.org/10.21203/rs.3.rs-10779296/v1)).
- XTrust-Chain saw validation macro-F1 of 0.6056 fall to 0.5299 on the test file and attributes the gap to the shift between the two files. — [XTrust-Chain](https://doi.org/10.21203/rs.3.rs-10779296/v1)
- **Binary, label-free, thresholds fixed on training-side data:** 2026 studies reach 87.1% to 92.2% detection at 3.1% to 6.1% FAR. A threshold set for 1% FAR on validation gave 2.4% to 4.9% on the test file in [Morshed](https://ijcaonline.org/archives/volume187/number155/morshed-ijca-2026-e04de6503f89.pdf) and 2.4% to 6.1% in [Abbasi et al.](https://www.mdpi.com/2079-9292/15/24/5828)
- **Without TTL, at equal FAR on the test file:** LightGBM detects 86.0% at 1% FAR, 88.0% at 2% and 90.9% at 5%. These matched thresholds use test labels. — [Abbasi et al.](https://www.mdpi.com/2079-9292/15/24/5828)
- **Closest published use of test-period labels (binary):** Abbasi et al. reset the threshold with 10% of the test file's normal flows and scored the other 90%. TTL-free LightGBM moved from 5.9% FAR and 91.5% DR to 1.1% FAR and 86.2% DR. — [Abbasi et al.](https://www.mdpi.com/2079-9292/15/24/5828)
- **Same label count as this project, different purpose:** FTT-IDS draws 2,000 random labelled test flows to recalibrate when the model should abstain. It then automates 57.2% of decisions at 1.5% error. It gives no accuracy or macro-F1 after recalibration. — [FTT-IDS](https://www.mdpi.com/1999-5903/18/12/700)

### Inferences
- Ten percent of the test file's normal flows is about 3,700 labels, more than this project's 2,000. Those labels only moved a threshold: false alarms fell and so did detection. This project's corrector reaches 95.8% DR at 3.1% FAR, against a published TTL-free curve of 88.0% at 2% and 90.9% at 5%. That is the cleanest published evidence that the corrector improves the detector and does not merely move the threshold.
- The project's 10-class macro-F1 of 0.596 is above every official-split value found here, but it uses 2,000 test-period labels and the others state none. The lead over Zoghi and Serpen is only 0.013.
- The fair label-free comparison is the project's own no-label figure (0.547, from the project's CLAUDE.md) against 0.49 to 0.53. Show both project rows.
- Do not present 0.596 as a win over Mezher's 59.16% or a loss to Nazir's 68.22%. Both use different data splits.

### Gaps
- I found no study that trains on a small set of labelled test-period flows and then reports binary FAR and macro-F1 on the rest of the official test file. The project's main row therefore has no exact published counterpart. Absence from this search is not proof that none exists.

## 3. Zoghi and Serpen: are 97.80% and 2.76% confirmed, and how was the threshold chosen?

### Takeaway
Both numbers are confirmed by the paper's own confusion matrix on the official test file. No single alarm threshold was tuned: the score adjustment uses means and standard deviations of errors from a 20% validation part of the **training** file. The paper says test labels were not used, but the size and pattern of the gain are unusual and I found no independent reproduction.

### Cited Findings
- Table 8: 35,978 of 37,000 normals and 44,542 of 45,332 attacks are correct. That gives 97.80% accuracy, 2.76% FAR and 98.26% DR. — [arXiv:2205.06177](https://arxiv.org/abs/2205.06177)
- Training side: "80% of the training set is extracted in order to train the proposed model and the remaining 20% is used for calculating the errors". The validation subset has 35,068 records. — [arXiv:2205.06177](https://arxiv.org/abs/2205.06177)
- Test side: "the classifier does not know the value of the real target variable and we cannot calculate the errors using the ground truth". Algorithm 2 adds the validation-derived mean to the runner-up class when the gap between the top two scores falls inside the stored range. — [arXiv:2205.06177](https://arxiv.org/abs/2205.06177)
- Before the adjustment, the ensemble had 6.64% FAR and 91.60% DR (derived from Table 11). Fuzzers read as Normal fell from 2,604 to 0, while Normal read as Fuzzers fell from 1,427 to 668 (Tables 11 and 12). — [arXiv:2205.06177](https://arxiv.org/abs/2205.06177)
- The paper's "F-measure" is the harmonic mean of sensitivity and specificity, not of precision and recall. For example, 97.75 for Normal comes from 97.24 and 98.26. Never copy it as F1. — [arXiv:2205.06177](https://arxiv.org/abs/2205.06177), Tables 9 and 13
- The journal abstract repeats 97.80% accuracy and 98.26% sensitivity. (ABSTRACT, from earlier notes.) — [Crossref record](https://api.crossref.org/works/10.1002/cpe.8242)

### Inferences
- A rule that shifts scores between Fuzzers and Normal would normally trade one error for the other. Here both fell, and one fell to exactly zero. This is a reason to ask for reproduction. It is not evidence of misconduct or of test-label use.
- **On the published numbers this paper beats the project.** Binary: 97.80 against 96.3 accuracy, 2.76 against 3.1 FAR, 98.26 against 95.8 DR. 10-class: 87.71 (derived) against 84.4 accuracy and 2.76 against 4.7 FAR. The project leads only on 10-class macro-F1, 0.596 against 0.583 (derived), and it uses labels to do so. Keep this row in the table.
- Safe slide footnote: "Threshold rule set on a training hold-out, as stated by the authors; not independently reproduced."

### Gaps
- The Wiley full text was not opened. All method details come from the arXiv version.
- I did not find released code.

## 4. Which studies discuss the TTL artefact or duplicate flows?

### Takeaway
At least seven sources do. Two papers from November and December 2026 overlap strongly with this project's TTL findings, so the project should cite them and avoid any "first to show" claim about TTL.

### Cited Findings
- **Abbasi et al. (Dec 2026), TTL as an evasion.** Changing only the initial TTL of attack packets evades 97.4% to 99.9% of detected attacks. Removing `sttl`, `dttl` and `ct_state_ttl` cuts TTL-only evasion to 0.0%. The authors say that, to their knowledge, they are first to quantify it as an attack. [WEB] — [Electronics 15(24):5828](https://www.mdpi.com/2079-9292/15/24/5828)
- **Same paper, a warning about TTL-free models.** Padding, packet injection and delay still evade 32.1% of TTL-free LightGBM detections and 79.4% of random forest detections at the 1% validation threshold. [WEB] — [Electronics 15(24):5828](https://www.mdpi.com/2079-9292/15/24/5828)
- **Morshed (Nov 2026), TTL.** A depth-3 tree on `sttl` alone reaches 76.63% accuracy. `sttl = 31` covers 39,455 of 56,000 training normals and no attacks. Dropping the TTL features changes XGBoost F1 only from 89.38% to 89.02%. [PDF] — [IJCA 187(155)](https://ijcaonline.org/archives/volume187/number155/morshed-ijca-2026-e04de6503f89.pdf)
- **Same paper, duplicates.** 74,072 training rows (42.2%) are exact duplicates, 8,541 test flows (10.4%) match a training flow, and 229 feature vectors carry both labels in training. It also warns that some copies have the two file names swapped. [PDF] — [IJCA 187(155)](https://ijcaonline.org/archives/volume187/number155/morshed-ijca-2026-e04de6503f89.pdf)
- **Same paper, source of false alarms.** Leaving Fuzzers out of training cuts FAR from 26.5% to 5.9%. [PDF] — [IJCA 187(155)](https://ijcaonline.org/archives/volume187/number155/morshed-ijca-2026-e04de6503f89.pdf)
- **Flood et al. (EuroS&P 2024).** Protocol and TTL features overlap minimally between classes, and "it is possible to separate these classes with 98% accuracy using these features alone". [PDF] — [author copy](https://detlearsom.github.io/pubs/BadSmells-EuroSP24-finaldraft.pdf)
- **Sarhan et al. (2022).** They dropped the TTL features "due to their extreme correlation with the labels". [EARLIER] — [arXiv:2101.11315](https://arxiv.org/abs/2101.11315)
- **FTT-IDS (Dec 2026).** The test file contains duplicate flows, and 34% of its test flows share their score with at least one other flow. I found no TTL discussion. [WEB] — [Future Internet 18(12):700](https://www.mdpi.com/1999-5903/18/12/700)
- **Repositories.** Two others report 10.37% train-test overlap, and one counts 414 signatures with contradictory binary labels. [WEB] — [aktaruzzamanelious](https://github.com/aktaruzzamanelious/nids-partition-effects); [anjanadc06](https://github.com/anjanadc06/nids-unsw-nb15-robustness)

### Inferences
- The project's TTL evasion (98.2% to 0.23%) agrees with Abbasi et al. Present it as an independent confirmation.
- Morshed counts binary label conflicts but gives no accuracy or macro-F1 ceiling. None of the studies opened here computes a 10-class ceiling, so that part of the contribution still looks distinct.
- "Immune" should be limited to TTL rewriting. Abbasi et al. show that TTL-free models remain open to padding and delay.

### Gaps
- Sarhan was not re-opened today; the quote comes from the earlier notes.

## 5. Which rows are the fairest to show beside the project's result?

### Takeaway
Use six rows from five papers: four binary and two 10-class. Show the project with and without test-period labels, and add a "test labels" column. The column matters more than any single number.

### Cited Findings

**Recommended slide table** (sources and read status as in Tables A and B)

| # | Task | Study | Features | Accuracy | Macro-F1 | FAR | DR | Test labels | Why it is fair |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Binary | [Zoghi and Serpen, 2024](https://arxiv.org/abs/2205.06177) | 24 | 97.80 | 0.978* | 2.76 | 98.26 | None stated | Strongest published result; leaving it out would look selective |
| 2 | Binary | [Disha and Waheed, 2022](https://cybersecurity.springeropen.com/counter/pdf/10.1186/s42400-021-00103-8) | 20 | 93.01 | 0.929* | 9.14 | 94.76* | Not established | Feature selection + ML, same topic |
| 3 | Binary | [Abbasi et al., 2026](https://www.mdpi.com/2079-9292/15/24/5828), LightGBM without TTL | 39 | 92.71* | 0.927* | 5.8 | 91.5 | None | Closest match: also drops the three TTL features |
| 4 | Binary | [Morshed, 2026](https://ijcaonline.org/archives/volume187/number155/morshed-ijca-2026-e04de6503f89.pdf), XGBoost | 42 | 87.13 | 0.865* | 26.5 | 98.24 | None | Independent check of the project's plain XGBoost |
| 5 | 10-class | [Alhloul et al., 2026](https://www.mdpi.com/1999-5903/18/12/700), gradient boosting | 42 | 67.26 | 0.491 | 40.62 | 99.71 | None | Peer-reviewed and prints macro-F1 |
| 6 | 10-class | [Morshed, 2026](https://ijcaonline.org/archives/volume187/number155/morshed-ijca-2026-e04de6503f89.pdf), balanced XGBoost | 42 | not given | 0.521 | 37.2* | not given | None | Best macro-F1 printed in a journal article found here |

\* derived, not printed by the authors.

Project rows, copied from the brief and the project's CLAUDE.md, not from any outside source:
- Binary, 39 features, 2,000 test-period labels: accuracy 96.3%, macro-F1 0.962, FAR 3.1%, DR 95.8%.
- Binary, 42 features, plain XGBoost, no labels: accuracy 87.2%, FAR 26.2%, DR 98.2%.
- 10-class, 39 features, 2,000 test-period labels: accuracy 84.4%, macro-F1 0.596, FAR 4.7%.
- 10-class, no labels, earlier pipeline: macro-F1 0.547.

### Inferences
- If only four rows fit, keep rows 1, 3, 4 and 6.
- If the slide compares 10-class accuracy or FAR, add Zoghi and Serpen's derived 10-class figures (87.71%, 0.583, 2.76%), because they beat the project on both.
- Honest one-line claim: "With 2,000 test-period labels and no TTL features, our detector reaches 95.8% detection at 3.1% false alarms. Published label-free models without TTL reach 91.5% at 5.8%. One published ensemble reports better binary figures; we have not reproduced it."
- Do not say "best on the official split" for the binary task.

### Gaps
- No row matches the project's label budget, so the table cannot separate the effect of labels from the effect of the method. The project's own same-label rivals (random labels alone, refit) are the right evidence for that.
- Studies differ in seeds, de-duplication and validation size. Morshed, for example, trains on de-duplicated data (101,269 rows).

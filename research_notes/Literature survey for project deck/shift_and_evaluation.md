# Literature survey for project deck: dataset artefacts, evaluation pitfalls, label shift, calibration, active learning, feature-selection stability

Verification tags. **[BIB-DOI]**: authors, title, venue, volume, issue, pages and date were read from the Crossref record of the DOI (the DOI registration metadata). **[BIB-PUB]**: these details were read from the publisher or proceedings page (PMLR, NeurIPS, JMLR, USENIX, UW MINDS), using its `citation_*` meta tags. **[FT]**: the quoted finding was string-matched in a full-text PDF that I downloaded and extracted in this session. **[AB]**: the finding was read in the abstract only. Fourteen papers are covered. Every bibliographic field below was verified, except where a Gap names it.

## Q1. For each paper: exact authors, title, venue, volume, issue, pages, year, DOI (IEEE style)

### Takeaway
All 14 papers were verified. Seven have DOIs, confirmed through Crossref. The other seven come from PMLR, NeurIPS, JMLR, USENIX or a university technical report; these venues issue no DOI, so the reference gives the official URL. Two titles differ between versions: cite Alexandari et al. by the PMLR title, and cite Pierazzi et al. as the IEEE S&P 2020 version, not the 2025 extended version.

### Cited Findings

IEEE-style reference list (numbering matches the Q2 table):

[1] M. Saerens, P. Latinne, and C. Decaestecker, "Adjusting the outputs of a classifier to new a priori probabilities: A simple procedure," *Neural Comput.*, vol. 14, no. 1, pp. 21–41, Jan. 2002, doi: 10.1162/089976602753284446. — [BIB-DOI] [Crossref record](https://api.crossref.org/works/10.1162/089976602753284446); [DOI](https://doi.org/10.1162/089976602753284446). Publisher: MIT Press.

[2] Z. Lipton, Y.-X. Wang, and A. Smola, "Detecting and correcting for label shift with black box predictors," in *Proc. 35th Int. Conf. Mach. Learn. (ICML)*, ser. Proc. Mach. Learn. Res., vol. 80, Stockholm, Sweden, 2018, pp. 3122–3130. [Online]. Available: https://proceedings.mlr.press/v80/lipton18a.html — [BIB-PUB] [PMLR page](https://proceedings.mlr.press/v80/lipton18a.html); "35th" and "Stockholm" are from the [PMLR v80 index](https://proceedings.mlr.press/v80/) and the paper header. No DOI is issued.

[3] S. Garg, Y. Wu, S. Balakrishnan, and Z. Lipton, "A unified view of label shift estimation," in *Adv. Neural Inf. Process. Syst. (NeurIPS)*, vol. 33, 2020, pp. 3290–3300. [Online]. Available: https://proceedings.neurips.cc/paper/2020/hash/219e052492f4008818b8adb6366c7ed6-Abstract.html — [BIB-PUB] [NeurIPS proceedings page](https://proceedings.neurips.cc/paper/2020/hash/219e052492f4008818b8adb6366c7ed6-Abstract.html). No DOI is issued.

[4] A. Alexandari, A. Kundaje, and A. Shrikumar, "Maximum likelihood with bias-corrected calibration is hard-to-beat at label shift adaptation," in *Proc. 37th Int. Conf. Mach. Learn. (ICML)*, ser. Proc. Mach. Learn. Res., vol. 119, 2020, pp. 222–232. [Online]. Available: https://proceedings.mlr.press/v119/alexandari20a.html — [BIB-PUB] [PMLR page](https://proceedings.mlr.press/v119/alexandari20a.html). The PDF header reads "Proceedings of the 37th International Conference on Machine Learning, Vienna, Austria, PMLR 119, 2020" and gives the first author as "Amr M. Alexandari" ([PDF](https://proceedings.mlr.press/v119/alexandari20a/alexandari20a.pdf)). The arXiv version has a different title, "Calibration with Bias-Corrected Temperature Scaling Improves Domain Adaptation Under Label Shift in Modern Neural Networks" ([arXiv 1901.06852](https://arxiv.org/abs/1901.06852)), so cite the PMLR title. No DOI is issued.

[5] B. Settles, "Active learning literature survey," Dept. Comput. Sci., Univ. Wisconsin–Madison, Comput. Sci. Tech. Rep. 1648, 2009. [Online]. Available: http://digital.library.wisc.edu/1793/60660 — [BIB-PUB] [UW MINDS record](https://minds.wisc.edu/handle/1793/60660), which gives the title, author, the date 2009 and the institution "University of Wisconsin-Madison Department of Computer Sciences". The PDF cover reads "Technical Report #1648 January 2009". The author's update is dated "January 26, 2010" ([PDF](https://burrsettles.com/pub/settles.activelearning.pdf)). No DOI is issued.

[6] S. Nogueira, K. Sechidis, and G. Brown, "On the stability of feature selection algorithms," *J. Mach. Learn. Res.*, vol. 18, no. 174, pp. 1–54, 2018. [Online]. Available: http://jmlr.org/papers/v18/17-514.html — [BIB-PUB] [JMLR page](https://www.jmlr.org/papers/v18/17-514.html). The PDF header reads "Journal of Machine Learning Research 18 (2018) 1-54 … Published 4/18" ([PDF](https://www.jmlr.org/papers/volume18/17-514/17-514.pdf)). No DOI is issued.

[7] T. Chen and C. Guestrin, "XGBoost: A scalable tree boosting system," in *Proc. 22nd ACM SIGKDD Int. Conf. Knowl. Discov. Data Mining (KDD)*, 2016, pp. 785–794, doi: 10.1145/2939672.2939785. — [BIB-DOI] [Crossref record](https://api.crossref.org/works/10.1145/2939672.2939785). Crossref stores the title as just "XGBoost". The full title is from the [arXiv version 1603.02754](https://arxiv.org/abs/1603.02754) and from Semantic Scholar's record for this DOI.

[8] D. Arp, E. Quiring, F. Pendlebury, A. Warnecke, F. Pierazzi, C. Wressnegger, L. Cavallaro, and K. Rieck, "Dos and don'ts of machine learning in computer security," in *Proc. 31st USENIX Secur. Symp. (USENIX Security 22)*, 2022, pp. 3971–3988. [Online]. Available: https://www.usenix.org/conference/usenixsecurity22/presentation/arp — [BIB-PUB] [USENIX page](https://www.usenix.org/conference/usenixsecurity22/presentation/arp) (ISBN 978-1-939133-31-1). No DOI is issued.

[9] G. Engelen, V. Rimmer, and W. Joosen, "Troubleshooting an intrusion detection dataset: The CICIDS2017 case study," in *Proc. 2021 IEEE Secur. Privacy Workshops (SPW)*, 2021, pp. 7–12, doi: 10.1109/SPW53761.2021.00009. — [BIB-DOI] [Crossref record](https://api.crossref.org/works/10.1109/SPW53761.2021.00009).

[10] R. Flood, G. Engelen, D. Aspinall, and L. Desmet, "Bad design smells in benchmark NIDS datasets," in *Proc. 2024 IEEE 9th Eur. Symp. Secur. Privacy (EuroS&P)*, 2024, pp. 658–675, doi: 10.1109/EuroSP60621.2024.00042. — [BIB-DOI] [Crossref record](https://api.crossref.org/works/10.1109/EuroSP60621.2024.00042).

[11] F. Pendlebury, F. Pierazzi, R. Jordaney, J. Kinder, and L. Cavallaro, "TESSERACT: Eliminating experimental bias in malware classification across space and time," in *Proc. 28th USENIX Secur. Symp. (USENIX Security 19)*, 2019, pp. 729–746. [Online]. Available: https://www.usenix.org/conference/usenixsecurity19/presentation/pendlebury — [BIB-PUB] [USENIX page](https://www.usenix.org/conference/usenixsecurity19/presentation/pendlebury) (ISBN 978-1-939133-06-9). No DOI is issued.

[12] F. Pierazzi, F. Pendlebury, J. Cortellazzi, and L. Cavallaro, "Intriguing properties of adversarial ML attacks in the problem space," in *Proc. 2020 IEEE Symp. Secur. Privacy (SP)*, 2020, pp. 1332–1349, doi: 10.1109/SP40000.2020.00073. — [BIB-DOI] [Crossref record](https://api.crossref.org/works/10.1109/SP40000.2020.00073). arXiv v2 "corresponds to the one published at IEEE Symposium on Security & Privacy (Oakland), 2020" ([arXiv v2](https://arxiv.org/abs/1911.02142v2)). arXiv v3 is a different, extended version.

[13] G. Apruzzese, M. Andreolini, L. Ferretti, M. Marchetti, and M. Colajanni, "Modeling realistic adversarial attacks against network intrusion detection systems," *Digit. Threats: Res. Pract.*, vol. 3, no. 3, pp. 1–19, Sep. 2022, doi: 10.1145/3469659. — [BIB-DOI] [Crossref record](https://api.crossref.org/works/10.1145/3469659). Crossref dates: online 7 Feb 2022, issue (print) 30 Sep 2022. Publisher: ACM.

[14] G. Apruzzese, P. Laskov, and J. Schneider, "SoK: Pragmatic assessment of machine learning for network intrusion detection," in *Proc. 2023 IEEE 8th Eur. Symp. Secur. Privacy (EuroS&P)*, 2023, pp. 592–614, doi: 10.1109/EuroSP57164.2023.00042. — [BIB-DOI] [Crossref record](https://api.crossref.org/works/10.1109/EuroSP57164.2023.00042).

### Inferences
- For IEEE style, "doi:" is used where Crossref returned a record, and "[Online]. Available:" is used for venues that issue no DOI (PMLR, NeurIPS, JMLR, USENIX, UW technical reports). This is standard practice for these venues. I did not search each one separately for a DOI.
- Short in-table labels for the slide: "Saerens et al. [1]", "Lipton et al. [2]", "Garg et al. [3]", "Alexandari et al. [4]", "Settles [5]", "Nogueira et al. [6]", "Chen & Guestrin [7]", "Arp et al. [8]", "Engelen et al. [9]", "Flood et al. [10]", "Pendlebury et al. [11]", "Pierazzi et al. [12]", "Apruzzese et al. [13]", "Apruzzese et al. [14]". The two Apruzzese papers need years or venues to tell them apart: DTRAP 2022 and EuroS&P 2023.

### Gaps
- The DTRAP article number for [13] was not verified. Crossref gives pages 1–19 and no article number.
- Alexandari's middle initial: PMLR metadata says "Amr Alexandari" and the PDF says "Amr M. Alexandari". Either form is accurate.
- Settles [5]: the archived 2009 report (Jan 9, 2009) does **not** contain the margin-sampling formula. The Jan 26, 2010 update does. If the deck cites margin sampling, cite the report with "(updated Jan. 2010)" added.
- Semantic Scholar also lists an extended Pierazzi version with DOI 10.1145/3742895 (150K apps, 2016/2018). I did not open its publisher page. Do not mix its numbers with [12].

## Q2. Key focus, tools/techniques and main finding for each paper (slide table, every cell under 12 words)

### Takeaway
Fourteen rows follow, all verified. The Findings cells use only numbers string-matched in the paper or its abstract. Three rows have no headline number because the paper reports none: [2], [5] and [13]. Their Findings cells state the qualitative result.

### Cited Findings

| # | Study | Key Focus | Tools/Techniques | Findings |
|---|---|---|---|---|
| 1 | Saerens et al., 2002 | Adjusting classifier outputs to new class priors | Iterative EM on posteriors; no model refit | EM prior estimate beats standard method; adjusted accuracy always higher |
| 2 | Lipton et al., 2018 | Detecting and correcting label shift, black-box predictors | BBSE: confusion-matrix inversion plus shift test | Consistent even uncalibrated, if confusion matrix invertible |
| 3 | Garg et al., 2020 | Unified theory of BBSE and maximum-likelihood estimation | Consistency proofs, error decomposition; MNIST, CIFAR10 | MLLS 2–10× lower MSE; requires calibrated classifier |
| 4 | Alexandari et al., 2020 | Calibration for maximum-likelihood label-shift adaptation | Bias-corrected temperature scaling (BCTS) plus EM | CIFAR10 shift MSE: EM+BCTS 0.00037, RLLS 0.00284 |
| 5 | Settles, 2009 | Survey of active-learning query strategies | Uncertainty, margin sampling, query-by-committee | Learner choosing queries reaches higher accuracy with fewer labels |
| 6 | Nogueira et al., 2018 | Measuring stability of feature-selection algorithms | Statistical estimator with confidence intervals, hypothesis tests | Proposed measure meets all five properties; 15+ measures reviewed |
| 7 | Chen & Guestrin, 2016 | Scalable, sparsity-aware gradient tree boosting | Sparsity-aware splits, weighted quantile sketch, sharding | 17 of 29 Kaggle 2015 winners used XGBoost |
| 8 | Arp et al., 2022 | Pitfalls of machine learning in security research | Ten pitfalls; review of 30 top-venue papers | Every paper ≥3 pitfalls; sampling bias in 90% |
| 9 | Engelen et al., 2021 | Data-quality audit of CICIDS2017 | Re-examined generation, flow building, features, labels | Over 20% of traces reconstructed or relabelled |
| 10 | Flood et al., 2024 | Design flaws ("smells") in benchmark NIDS datasets | Manual audit of 7 datasets; six smell heuristics | UNSW-NB15: TTL plus protocol alone reach 98% accuracy |
| 11 | Pendlebury et al., 2019 | Spatial and temporal bias in malware classifiers | Space-time split constraints; AUT metric; 129K apps | Published F1 up to 0.99; ALG1 AUT(F1,24m) 0.58 |
| 12 | Pierazzi et al., 2020 | Realistic adversarial attacks in the problem space | Formal constraints, side-effect features; Android attack | 170K apps; evasive app generated in few minutes |
| 13 | Apruzzese et al., 2022 | Realistic threat models for attacks on ML-NIDS | Attacker knowledge and power over five system elements | Many published threat models are practically unfeasible |
| 14 | Apruzzese et al., 2023 | Deployment-aware ("pragmatic") assessment of ML for NID | 46-paper review; 4 hardware platforms; user study | High F1 can hide impractical false-positive rate |

Evidence for each row:

- **[1] Saerens.** The abstract describes "a simple iterative procedure for adjusting the outputs of the trained classifier with respect to these new a priori probabilities without having to refit the model". The algorithm "is a straightforward instance of the expectation-maximization (EM) algorithm". It "is shown to be superior to the standard one for a priori probability estimation". And "the classifier with adjusted outputs always performs better than the original one in terms of classification accuracy, when the a priori probability conditions differ … The gain in classification accuracy can be significant." The paper also proposes a statistical test for a change in priors. [AB] — [Crossref abstract](https://api.crossref.org/works/10.1162/089976602753284446)
- **[2] Lipton.** "BBSE works even when predictors are biased, inaccurate, or uncalibrated, so long as their confusion matrices are invertible. We prove BBSE's consistency, bound its error, and introduce a statistical test that uses BBSE to detect shift." Experiments use MNIST and CIFAR10 with knock-out, tweak-one and Dirichlet shifts. [FT] — [arXiv 1802.03916](https://arxiv.org/pdf/1802.03916)
- **[3] Garg.** "Empirical results show that MLLS can have 2–10× lower Mean Squared estimation Error (MSE) depending on the magnitude of the shift." The consistency conditions "include calibration of the classifier and a confusion matrix invertibility condition that BBSE also requires". BBSE's inefficiency is "a loss of information due to coarse calibration". [FT] — [NeurIPS PDF](https://proceedings.neurips.cc/paper/2020/file/219e052492f4008818b8adb6366c7ed6-Paper.pdf); [abstract](https://proceedings.neurips.cc/paper/2020/hash/219e052492f4008818b8adb6366c7ed6-Abstract.html)
- **[4] Alexandari.** "combining maximum likelihood with a type of calibration we call bias-corrected calibration outperforms both BBSL and RLLS across diverse datasets and distribution shifts". The paper also proves "the maximum likelihood objective is concave". Table 1 (CIFAR10, Dirichlet α = 0.1, n = 2000) reports median MSE of the shift weights: EM uncalibrated 0.01049, EM+BCTS 0.00037, RLLS-soft+BCTS 0.00284, BBSL-soft+BCTS 0.00288. [FT] — [PMLR PDF](https://proceedings.mlr.press/v119/alexandari20a/alexandari20a.pdf)
- **[5] Settles.** "a machine learning algorithm can achieve greater accuracy with fewer training labels if it is allowed to choose the data from which it learns" (2010 abstract). Margin sampling is defined as x*_M = argmin_x P(ŷ1|x) − P(ŷ2|x) over the top two classes and attributed to Scheffer et al. (2001): "instances with large margins are easy". [FT] — [2010 update PDF](https://burrsettles.com/pub/settles.activelearning.pdf); [2009 record](https://minds.wisc.edu/handle/1793/60660)
- **[6] Nogueira.** The approach "serves to identify a stability measure obeying all desirable properties, and (for the first time in the literature) allowing confidence intervals and hypothesis tests on the stability". The appendix headings run up to "Fifth Property: Correction for Chance". The authors "identified at least 15 different measures" in the literature. [FT] — [JMLR PDF](https://www.jmlr.org/papers/volume18/17-514/17-514.pdf)
- **[7] Chen & Guestrin.** "Among the 29 challenge winning solutions published at Kaggle's blog during 2015, 17 solutions used XGBoost". The system "runs more than ten times faster than existing popular solutions on a single machine", and "XGBoost scales beyond billions of examples using far fewer resources than existing systems". The techniques are a sparsity-aware algorithm, a weighted quantile sketch, and cache-access, compression and sharding insights. [FT, arXiv version] — [arXiv 1603.02754](https://arxiv.org/pdf/1603.02754)
- **[8] Arp.** The study covers "30 papers from top-tier security conferences within the past 10 years". The pitfalls are "affecting between 17 % and 90 % of the selected papers. Each paper suffers from at least three of the pitfalls and only 22 % of instances are accompanied by a discussion". "sampling bias (P1) and data snooping (P3) … at least partly present in 90 % and 73 % of the papers". The pitfalls are numbered up to P10 (inappropriate threat model). [FT, arXiv version] — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- **[9] Engelen.** The audit found "a series of problems with traffic generation, flow construction, feature extraction and labelling". "As a result, more than 20 percent of original traffic traces are reconstructed or relabelled." [FT] — [KU Leuven PDF](https://lirias.kuleuven.be/retrieve/713070)
- **[10] Flood.** The paper reports "an in-depth manual analysis of seven highly-cited benchmark datasets, discovering six suspect design patterns … We formulate six heuristics" [AB]. "the Protocol and TTL features overlap minimally between the benign and malicious classes and it is possible to separate these classes with 98% accuracy using these features alone." [FT, author copy] — [Crossref/IEEE abstract via Semantic Scholar](https://doi.org/10.1109/EuroSP60621.2024.00042); [DistriNet author PDF](https://distrinet.cs.kuleuven.be/news/bad_smells_euros_p_template-4.pdf)
- **[11] Pendlebury.** "Published F1 scores of up to 0.99" (abstract). Results are "inflated due to two pervasive sources of experimental bias: 'spatial bias' … and 'temporal bias'". The dataset is "129K applications spanning over three years". "The AUT(F1,24m) quantifies such performance: 0.58 for ALG1, 0.32 for ALG2 and 0.64 for DL … lower than 10-fold F1". [FT] — [arXiv 1807.07838](https://arxiv.org/pdf/1807.07838)
- **[12] Pierazzi (S&P version).** The paper sets constraints on "available transformations, preserved semantics, robustness to preprocessing, and plausibility" in v2 (the extended v3 abstract says "absent artifacts" instead). It introduces "side-effect features". "Experiments on a dataset with 170K Android apps from 2017 and 2018 show the practical feasibility of evading a state-of-the-art malware classifier along with its hardened version … on average it takes only a few minutes to generate an adversarial app." [AB] — [arXiv v2 abstract](https://arxiv.org/abs/1911.02142v2). The list of four constraints is also [FT] in the earlier project note `research_notes/UNSW NB15 detector hardening/evaluation_rigor.md` Q6.
- **[13] Apruzzese DTRAP.** "existing literature assumes threat models that are inappropriate for realistic cybersecurity scenarios, because they consider opponents with complete knowledge about the cyber detector or that can freely interact with the target systems." "We identify five elements of the target system that can be leveraged … By introducing the concept of power". Conclusion: "many threat models are practically unfeasible." [FT] — [arXiv 2106.09380](https://arxiv.org/pdf/2106.09380)
- **[14] Apruzzese SoK.** "even a high F1 score may conceal a suboptimal false positive rate, making a given ML solution impractical for realistic deployments". The SoK reviews "46 in total" works "from 2017 until 2022", uses "hundreds of configuration settings; diverse adversarial scenarios; and four hardware platforms", and includes "a user-study with security practitioners". [FT] — [arXiv 2305.00550](https://arxiv.org/pdf/2305.00550)

### Inferences
- If the slide holds only 9–10 rows, use [10] Flood, [8] Arp, [9] Engelen, [14] Apruzzese 2023, [1] Saerens, [4] Alexandari, [5] Settles, [6] Nogueira, [7] Chen and [12] Pierazzi. These map one-to-one onto the project's pipeline: artefact, evaluation hygiene, EM, BCTS, analyst queries, feature-selection stability, model, evasion. [2] Lipton and [3] Garg can go in a "related label-shift theory" footnote.
- None of the label-shift papers ([1]–[4]) tests on network or tabular intrusion data: their experiments are on images, plus diabetic retinopathy in [4]. The project's novelty can therefore be stated honestly as "applying calibrated EM to NIDS traffic shift", not as a new estimator. The earlier project note reached the same conclusion: "No study I could access measures BCTS plus EM on XGBoost or on tabular intrusion data" (`label_shift_adaptation.md`, section 1, Gaps).
- The Flood cell must say "TTL **plus protocol**", because the paper's 98% figure uses both features. The project's own TTL result (rewriting attack sttl to 31 drops detection from 98.2% to 0.23%) is a separate measurement and should not be attributed to Flood.
- [11] and [12] are Android-malware papers, not NIDS papers. In the Relation column, present them as methodological precedents.

### Gaps
- Garg [3]: the "2–10× lower MSE" sentence does not name the comparator in the same sentence. The surrounding text compares MLLS with BBSE, so "than BBSE" is implied but was not string-matched.
- Pierazzi [12]: no attack-success percentage was verified for the S&P version, so the Findings cell uses the abstract's "170K apps" and "few minutes". The v3 extended text mentions success rates, but v3 is a different publication.
- Flood [10]: the 98% figure is from the DistriNet author copy, not the IEEE camera-ready. Arp [8], Chen [7], Pendlebury [11], Apruzzese [13] and [14], and Lipton [2] were string-matched in arXiv copies, not in the publisher PDFs. Their bibliographic details are from the publisher pages.
- Settles [5] is a survey, so its finding is a qualitative claim, not a measured number.
- Pendlebury [11]: the original paper's F1 for ALG1 and the replicated 10-fold F1 were in a figure that did not extract. The quote compares AUT with the "10-fold F1" without a number.

## Q3. How each paper relates to this project (one short phrase)

### Takeaway
Each paper maps to one project component or one evaluation decision. The phrases below link only to facts the project states in its CLAUDE.md. They make no new claim about the papers.

### Cited Findings

| # | Study | Relation to this project (under 12 words) |
|---|---|---|
| 1 | Saerens et al., 2002 | Core of project's label-free attack-share EM |
| 2 | Lipton et al., 2018 | Alternative estimator to EM for attack share |
| 3 | Garg et al., 2020 | Why project calibrates before EM |
| 4 | Alexandari et al., 2020 | Project's BCTS on out-of-fold training predictions |
| 5 | Settles, 2009 | Margin rule selects 5×200 analyst flows per half |
| 6 | Nogueira et al., 2018 | Stability check for 10 mutual-information features |
| 7 | Chen & Guestrin, 2016 | Baseline and final classifier in project |
| 8 | Arp et al., 2022 | Train-only model choice; FAR and simple baselines |
| 9 | Engelen et al., 2021 | Precedent for project's identical-flow label audit |
| 10 | Flood et al., 2024 | Source of the sttl artefact project stress-tests |
| 11 | Pendlebury et al., 2019 | Shift-aware evaluation; active learning with labelling cost |
| 12 | Pierazzi et al., 2020 | Feasibility frame for project's TTL-rewrite evasion |
| 13 | Apruzzese et al., 2022 | Checks realism of project's TTL-rewrite threat model |
| 14 | Apruzzese et al., 2023 | Why project reports FAR beside F1 |

Supporting facts:
- The project method is "XGBoost + BCTS calibration on out-of-fold train + EM per tree-leaf group (8, from train labels) + class bias … + analyst feedback (5x200 flows per half …)". The detector was "picked on a training hold-out". The project states the "TTL: rewriting attack sttl to 31 drops XGBoost detection 98.2% -> 0.23% … Known artefact (Flood et al. 2024)", the "93.60% 10-class accuracy ceiling (identical flows, different labels)", and that "10 mutual-information features ~ all 42 for 10-class only". — project file `/Users/singh.deependra-int/Desktop/Minor-Project/CLAUDE.md`
- Alexandari's prescription matches the project's out-of-fold calibration. Alexandari et al. "calibrate predictions using the held-out training set, then perform domain adaptation on the calibrated predictions using EM" [FT, quoted in earlier note]. — [arXiv 1901.06852](https://arxiv.org/pdf/1901.06852)
- Arp P5: "over-optimistic results can be easily produced by tuning hyperparameters or calibrating thresholds on the test data". The fix is "a separate validation set for model selection" [FT, earlier note]. — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- TESSERACT uses uncertainty sampling on "a subset of test objects (with unknown labels)" and reports labelling cost beside performance [FT, earlier note]. — [USENIX PDF](https://www.usenix.org/system/files/sec19-pendlebury.pdf)
- TTL is attacker-settable: Nmap's `--ttl` "Sets the IPv4 time-to-live field in sent packets to the given value" [FT, earlier note]. — [Nmap docs](https://nmap.org/book/man-bypass-firewalls-ids.html)

### Inferences
- [8] is the strongest single justification for the project's design choices: cross-fitting test halves, selecting XGBoost on a training hold-out, and reporting FAR. [14] supports reporting FAR next to F1.
- The [5] relation assumes the project's query rule is margin-based, as the brief states. CLAUDE.md says only "query rule … chosen by simulation in train". If the final rule is not margin sampling, reword the cell to "Analyst-query strategy family; 5×200 flows per half".
- The [9] relation is an analogy: Engelen audits CICIDS2017, not UNSW-NB15. Keep the phrase as "precedent".

### Gaps
- I did not check the project code to confirm that the query rule is margin sampling or that the stability check uses the Nogueira estimator. These come from the task brief, not from `ids/`.
- Moustafa and Slay's UNSW-NB15 dataset paper was not in scope and was not verified here.

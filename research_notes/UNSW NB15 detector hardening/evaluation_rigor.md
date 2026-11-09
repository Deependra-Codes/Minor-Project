# Evaluation rigour and dataset artefacts in ML-based NIDS: what a strict examiner attacks in a UNSW-NB15 study, and how to close each hole

Verification tags used on every finding. **[FT]** = I read the quoted passage in the paper's full text (PDF extracted to text, only the needed sections read). **[AB]** = abstract, search snippet or listing only; the body was not read. Anything else is in Gaps. Designs are my own derivations from the cited sources and are therefore in Inferences. CSV counts come from a read-only script over the two official CSVs and are labelled "Own check".

## Q1. What do Arp et al., Flood et al., Engelen et al. and similar audits prescribe? (holes 1, 2, 3, 7)

### Takeaway
Flood et al. was accessible and is close to fatal for an unqualified zero-day claim on this dataset: it says TTL and protocol alone separate the classes with 98% accuracy, that the TTL rewrite is trivial, and that "without modification, UNSW NB15 is unsuitable for evaluating the ability of classifiers to generalise between attack categories". Arp et al. supply the procedural rules: isolate test data, define the objective and check learned correlations against it, tune only on validation, and include simple baselines.

### Cited Findings

**Flood, Engelen, Aspinall, Desmet, "Bad Design Smells in Benchmark NIDS Datasets", EuroS&P 2024, pp. 658-675, DOI 10.1109/EuroSP60621.2024.00042 ([record](https://www.research.ed.ac.uk/en/publications/bad-design-smells-in-benchmark-nids-datasets/)). Full text was accessed through the [DistriNet-hosted PDF](https://distrinet.cs.kuleuven.be/news/bad_smells_euros_p_template-4.pdf). All Flood quotes below are [FT] from that copy, which may differ slightly from the IEEE camera-ready.**

- UNSW-NB15 provenance: "UNSW NB15 contains data created using a hardware traffic generator, combined with benign traffic from a cyber range." §2
- TTL and protocol shortcut, §3.2: "As a result of UNSW NB15's testbed, a subset of features are highly performant across multiple attack categories, despite being apparently unrelated to the attacks' underlying mechanisms. In particular, the Protocol and TTL features overlap minimally between the benign and malicious classes and it is possible to separate these classes with 98% accuracy using these features alone."
- The TTL rewrite is already published. §3.2: "we 'convert' all attack flows to UDP (by altering the 'Protocol' and 'RTT' features), and TTL values to match those of benign traffic." Table 3: their heuristic attack scores 1.000 in all three columns (Mi, Mi to Mj, Mi to DT), against 1.000 / 0.790 / 0.166 for AJSMA.
- Interpretation, §3.2: "the performance of our attack is not due to any inherent qualities of malicious traffic. Instead, the large disparity between the benign and attack traffic is the result of data design choices, in the form of protocol and TTL choice in UNSW NB15." And: "as producing perfect adversarial perturbations is trivial, worthwhile comparisons between AJSMA and alternative attack methodologies using UNSW NB15 are impossible."
- Bad Smell 2: "Poor design of simulation testbeds can result in features of outsized importance that are unrelated to the underlying mechanism of an attack. Such highly dependent features reduce the complexity of attack detection and lead to overly optimistic interpretations of classifier performance."
- TTL as fingerprint, §5.1: "Consider UNSW NB15 whose features include the hosts' time-to-live values. This appears to inadvertently fingerprint operating systems and in, say, the Exploits class, the distribution of operating systems among attacked machines differs significantly from that of the machines receiving benign traffic. Consequently, this highly dependent feature simplifies classification. The ratio of TCP to UDP traffic between the benign/attack classes causes similar issues."
- Cross-class generalisation, §3.3: "heavy overlap between many of the attack classes, as well as features that correlate highly with all classes"; "the three most common combinations of forward and backward packets counts for the Exploits class also make up 40% of the Shellcode and Reconnaissance classes, and many of these flows appear to be notionally identical". This "leads to test set leakage in experiments similar to Singla et al.'s".
- Their fix, §3.3: "removing entries from the source dataset that are found in multiple classes, identified via the source and destination packets features", and removing "features that are unjustifiably performant on the malicious data, such as sttl, dttl and synack (specifically, we remove the 'TTL' and 'RTT' features with HDFC values higher than 0.7". Result: the ADA method's gain over the base model fell from 6% to 1.5%.
- Verdict, §3.3: "this demonstrates that, without modification, UNSW NB15 is unsuitable for evaluating the ability of classifiers to generalise between attack categories."
- Labels, §5.1: "the Fuzzing class containing dubious routing attacks. These have no associated CVE and simply alter minor aspects of the protocol, creating flows that are statistically identical to their benign equivalents." §5.2: Shellcode and Benign "coincide heavily due to unrelated DNS traffic"; Generic "predominantly consists of DNS records". §5.1: Reconnaissance is "Portmap at roughly 80.5% with very little variation between flows."
- HDF_C is defined as the maximum single-feature random-forest F1 for class C against background. Table 8 UNSW rows, in column order PDD_C, TC_C, WLC, HDF_C, UGT_C: Generic 0.98/0.92/0.0/1.0/0.98; Exploits 0.89/0.41/0.10/0.88/0.37; Fuzzers 0.93/0.6/0.52/0.66/0.51; DoS 0.91/0.48/0.12/0.90/0.78; Recon 0.95/0.76/0.38/0.95/0.84; Analysis 0.93/0.54/0.21/0.89/0.77; Shellcode 0.97/0.95/0.57/0.69/0.0; Backdoor 0.91/0.48/0.0/0.91/0.82; Worms 0.94/0.46/0.60/0.78/0.0. Read from PDF-extracted text, so column alignment should be rechecked against the PDF before quoting.
- Recommendations, §6.1: "If generalisation is the goal, papers should explicitly define success conditions"; "we recommend avoiding using training and test attack data from the same class and dataset". §6.2: "high F1 scores are not enough to validate a NIDS model's performance"; "If a feature is inexplicably highly discriminative then perhaps it should be discarded"; visualise "a baseline model's 'fragility' — i.e., the ease with which unguided perturbations cause samples to cross the decision boundary."
- Caveat, §8: "imperfect NIDS datasets are still useful tools for researchers and can be completely sufficient for certain tasks."

**Arp et al., "Dos and Don'ts of Machine Learning in Computer Security", USENIX Security 2022. All quotes [FT] from the [arXiv full text](https://arxiv.org/pdf/2010.09470); the [USENIX PDF](https://www.usenix.org/system/files/sec22-arp.pdf) did not parse.**

- P3 data snooping, 57% of 30 papers present, 73% at least partly: "Test snooping occurs when the test set is used for experiments before the final evaluation. This includes preparatory work to identify useful features, parameters, and learning algorithms."
- P3 fix: "test data should be split early during data collection and stored separately until the final evaluation." It also warns that "as the characteristics of publicly available datasets are increasingly exposed, methods developed using this data implicitly leverage knowledge from the test data", so "experiments on well-known datasets should be complemented with experiments on more recent data".
- P4 spurious correlations, 20% present. Its NIDS example: "a large fraction of the attacks in the dataset originate from a certain network region. The model may learn to detect a specific IP range instead of generic attack patterns." Fix: "we recommend clearly defining this objective in advance and validating whether correlations learned by the system comply with this goal", using explanation techniques.
- P5 biased parameters, 10% present: "over-optimistic results can be easily produced by tuning hyperparameters or calibrating thresholds on the test data". Fix: "using a separate validation set for model selection and parameter tuning"; "strict data isolation is already sufficient".
- P6 baselines, 20% present: "simple models should also be considered throughout the evaluation"; "it is critical to check whether non-learning approaches are also suitable". §4.4 shows it for NIDS: on Mirai, a one-feature boxplot rule beats Kitsune (Table 5: AUC 0.998 vs 0.968; TPR at FPR 0.001 of 0.996 vs 0.882).
- P7: measures must respect "imbalanced data or the need to keep a low false-positive rate". P8 base rate: 99% TPR at 1% FPR at class ratio 1:100 "corresponds to 100 false positives for every 99 true positives."
- Prevalence: sampling bias and data snooping "are at least partly present in 90 % and 73 % of the papers"; "Every paper is affected by at least three pitfalls".

**Other audits.**

- Engelen, Rimmer, Joosen (IEEE SPW 2021) audit CICIDS2017 only: problems in "traffic generation, flow construction, feature extraction and labelling"; "more than 20 percent of original traffic traces are reconstructed or relabelled". The extracted text contains zero mentions of UNSW. [FT, abstract section] [PDF](https://lirias.kuleuven.be/retrieve/713070)
- D'hooge et al., DIMVA 2022, say of UNSW-NB15: "The authors realized the potential for destination port to serve as a shortcut and omitted it as a feature from the designated sets", but the sets "do still include a feature named service". [FT] [PDF](https://imec-publications.be/bitstream/handle/20.500.12860/40718/8192.pdf)
- The same paper states the balancing paradox: "If they equalize the proportion of benign and malicious samples on all represented ports, then the discriminating power of the feature is no better than random guessing. If they do not equalize representation across the ports, then the feature quickly rises to yield excellent, but ultimately meaningless models." [FT] [PDF](https://imec-publications.be/bitstream/handle/20.500.12860/40718/8192.pdf)
- D'hooge et al., "Discovering non-metadata contaminant features in intrusion detection datasets" (PST 2022, DOI 10.1109/PST55820.2022.9851974) use "blind generalization" across six datasets and report features that alone exceed 90% balanced accuracy. [AB] [listing](https://researchportal.be/nl/node/9676981)
- Jacobs et al., CCS 2022 ([listing](https://computernetworks-ufrgs.github.io/publications/2022-aiml-for-network-security-the-emperor-has-no-clothes/)): Flood says they "identify specific shortcut artefacts in CIC 17 and UNSW" (Flood §7, [FT]). The closest direct evidence I reached is their [IETF slides](https://irtf.org/anrp/IETF116-ANRP-Jacobs.pdf) [FT, slides]: an nPrintML IDS on CIC-IDS-2017 reports F1 0.99, the Trustee explanation points at TTL bits (Kali "Init TTL = 64", Windows 8.1 "Init TTL = 128"), and validation on 4,047 real UCSB flows labelled by Suricata gives average F1 0.282 (DoS 0.000). That is CIC-IDS-2017, not UNSW-NB15.
- Apruzzese, Laskov, Schneider, EuroS&P 2023: "even a high F1 score may conceal a suboptimal false positive rate, making a given ML solution impractical for realistic deployments". [FT] [PDF](https://arxiv.org/pdf/2305.00550)

### Inferences
- What an examiner will say about hole 1: citing Flood §3.3 verbatim is enough to reject "caught because of behaviour" unless the study shows a TTL-controlled result. Flood recommends cross-class testing (§6.1) but says unmodified UNSW-NB15 cannot support it (§3.3). Both must be answered together.
- Hole 7 cannot be presented as a novel finding, because Flood §3.2 already reports the TTL/protocol rewrite as trivial on UNSW-NB15. The defensible contribution is the sweep, the re-derivation of `ct_state_ttl`, and the problem-space audit (see Q6).
- A nuance for citing: Flood attributes TTL to "operating systems" and mentions "attacked machines", while this project attributes `sttl` 62/254 to attack hosts. The safe wording is "a testbed fingerprint", not a claim about which side's host it identifies.
- Required baselines under Arp P6 and Flood §3.2: a `sttl`-only stump and a `sttl`+`proto` tree, reported beside XGBoost at the same false-alarm rate.
- Flood's HDF_C is cheap to reproduce on the training CSV alone: one random forest per feature per class. It would give this study's own version of Table 8 without touching test data.

### Gaps
- The IEEE camera-ready of Flood was not compared with the DistriNet copy.
- Jacobs et al.'s paper text was blocked, so the UNSW-specific artefacts they found are known only through Flood's one-sentence citation.
- The D'hooge PST 2022 full text was not accessed, so I cannot say whether `sttl` is one of its named contaminants on UNSW-NB15.
- 2025-2026 follow-ons appeared in search but were not read: [IETF NMRG slides on actionable metrics](https://datatracker.ietf.org/meeting/interim-2025-nmrg-01/materials/slides-interim-2025-nmrg-01-sessa-characterizing-nids-datasets-from-bad-design-smells-towards-actionable-metrics-00), [Computers & Security 2025 survey](https://dl.acm.org/doi/10.1016/j.cose.2025.104510), [SCITEPRESS 2026 flow-evaluation paper](https://www.scitepress.org/publishedPapers/2026/144639/pdf/index.html).

## Q2. How should a zero-day test separate behaviour from host or testbed fingerprint? Are within-stratum controls and false-alarm reporting required? (holes 1, 2)

### Takeaway
I found no paper that runs a within-TTL leave-one-attack-out control on UNSW-NB15, so the control below is an adaptation from confound-control methods and Flood's filter. It is feasible here, because about half of test normals share the attack TTLs. A false-alarm rate must be reported with every detection rate, and inside each stratum, or the result is uninterpretable.

### Cited Findings
- Flood §6.1: generalisation is "poorly defined in intrusion detection: along what axes should models generalise?"; the paper asks authors to "explicitly define success conditions". [FT] [PDF](https://distrinet.cs.kuleuven.be/news/bad_smells_euros_p_template-4.pdf)
- Flood §3.3 is the closest published procedure: remove flows shared across classes by packet-count pattern, remove TTL and RTT features with HDF_C above 0.7, and re-measure; the method's advantage fell from 6% to 1.5%. [FT] [PDF](https://distrinet.cs.kuleuven.be/news/bad_smells_euros_p_template-4.pdf)
- Confound-isolating cross-validation "is based on crafting a test set on which the effect of interest is independent from the confounding effect" (Chyzhyk, Varoquaux, Thirion, Milham, PRNI 2018). The same line of work warns that joint train/test deconfounding should only be used for illustration. [AB, package description via search] [PyPI](https://pypi.org/project/confound-prediction/)
- D'hooge's paradox (quoted in Q1) states the logic directly: equalising benign and malicious proportions per value of a shortcut feature removes its discriminating power. [FT] [PDF](https://imec-publications.be/bitstream/handle/20.500.12860/40718/8192.pdf)
- Domain-generalisation evaluation offers the template for held-out environments, including "Leave-one-domain-out cross-validation". [FT] [Gulrajani and Lopez-Paz](https://arxiv.org/pdf/2007.01434)
- False alarms: Arp P7 names "the need to keep a low false-positive rate" as a constraint ([FT](https://arxiv.org/pdf/2010.09470)). Apruzzese et al. define effectiveness as "a high detection rate while raising few false alarms" ([FT](https://arxiv.org/pdf/2305.00550)).

### Inferences

**Own check on the official CSVs (read-only).** Counts of `sttl` by label:

| Split | `sttl` | Normal | Attack |
|---|---|---|---|
| Train | 254 | 11,230 | 103,513 |
| Train | 62 | 2,167 | 15,514 |
| Train | 31 | 39,455 | 0 |
| Train | 0 | 2,859 | 303 |
| Test | 254 | 15,049 | 39,000 |
| Test | 62 | 4,129 | 6,245 |
| Test | 31 | 16,702 | 0 |
| Test | 0 | 987 | 61 |

- 45,245 of 45,332 test attacks (99.81%) carry 62 or 254, matching the project's 99.8%.
- 19,178 of 37,000 test normals (51.8%) also carry 62 or 254, against 13,397 of 56,000 train normals (23.9%). The normal-traffic TTL mix differs by a factor of 2.2 between splits. That is plausibly a large part of the 26% false-alarm problem, and it is not pure label shift. It should be tested, not assumed.
- Test attacks by family within `sttl` 254 / 62: Exploits 5,741 / 5,374; Generic 18,641 / 223; DoS 3,475 / 572; Fuzzers 6,047 / 1; Reconnaissance 3,488 / 7; Analysis 619 / 58; Backdoor 567 / 10; Shellcode 378 / 0; Worms 44 / 0.
- The official CSVs have no `srcip`, `dstip`, `sport`, `dsport`, `stime` or `ltime` columns, so `sttl` is the only observable host-group proxy, and neither a true host-held-out split nor a temporal split is possible.

**Designs.**
- **D1, within-stratum leave-one-attack-out (hole 1).** For each of the 9 attack families, train without it. Score test flows only where `sttl` equals s, for s in {254, 62}. Report detection of the held-out family at s, false-alarm rate among normals at s, and AUROC at s. Fix the threshold from training folds at a preset false-alarm target such as 1% and 5%. Use `sttl`=62 only for families with enough flows: Exploits and DoS, and Generic and Analysis with wide intervals. Report Fuzzers, Reconnaissance, Backdoor, Shellcode and Worms at 254 only. If the model flags most 254 normals, the held-out family is "caught" by the fingerprint. In-stratum false alarms show this directly.
- **D2, cross-fingerprint transfer (holes 1, 2).** Treat `sttl` values as environments, as in leave-one-domain-out. Train on 254 flows only (attacks and normals), test on 62, and swap. Do this for all attacks and with one family held out. Compare with same-stratum performance. Dropping the 3 TTL fields leaves proxies (AUC 0.999), so stratification is the answer, because within one stratum the fingerprint is constant regardless of which features carry it.
- **D3, Flood overlap filter (hole 1).** Before each leave-one-out fit, remove from training every flow whose (`spkts`, `dpkts`) pattern appears in the held-out family, following Flood §3.3. Report detection before and after. Also remove flows identical to held-out flows on all features. Compute the filter on train only.
- **D4, balanced test subset and fingerprint-only baselines (holes 1, 2).** Sample test flows so attack share is equal across the 62 and 254 strata; `sttl`=31 has no attacks, so the flows there cannot be balanced and must be reported separately. Add a `sttl`-only stump and a `sttl`+`proto` tree as baselines. If the 39-feature model does not beat a stump inside the stratum, the behaviour claim fails.
- Hole 2 wording: report fingerprint recoverability as a limit of the dataset, and rest the claim on D1 and D2 rather than on dropping features.

### Gaps
- I found no published within-TTL or within-host evaluation for UNSW-NB15, so D1 and D2 have no direct precedent to compare results with.
- The Chyzhyk full text and its GigaScience follow-up were blocked by a captcha, so the exact sampling algorithm is unverified.
- Stratifying by `sttl` is imperfect, because a TTL value can be shared by many hosts. Without IP addresses, true host grouping cannot be done on these CSVs.

## Q3. How should model and pipeline choices be made without touching the test set when train and test differ? (hole 3)

### Takeaway
Selecting on test macro-F1 is test snooping under Arp P3 and P5, and the bias can match the size of the gains being claimed. The fix is nested selection on training data only, with shift induced in the validation folds on a preset grid, then one frozen run on test. The model-selection method must be stated as part of the method.

### Cited Findings
- Arp P5 (quoted in Q1) names hyperparameter tuning and threshold calibration on test data; the fix is a separate validation set. [FT] [PDF](https://arxiv.org/pdf/2010.09470)
- Cawley and Talbot: over-fitting the model selection criterion has effects "often of comparable magnitude to differences in performance between learning algorithms, and thus cannot be ignored", and some common practices are "susceptible to a form of selection bias". They discuss nested cross-validation as a remedy. [FT, abstract and introduction] [PDF](https://www.jmlr.org/papers/volume11/cawley10a/cawley10a.pdf)
- Gulrajani and Lopez-Paz: "a domain generalization algorithm without a strategy to choose its hyperparameters remains incomplete"; "selecting hyperparameters is a learning problem at least as hard as fitting the model"; test-domain selection is "not ... a valid benchmarking methodology, since it requires access to the test domain". Their methods include training-domain validation and leave-one-domain-out cross-validation. [FT] [PDF](https://arxiv.org/pdf/2007.01434)
- Sugiyama et al.: under covariate shift, standard cross-validation's "unbiasedness is no longer maintained"; importance-weighted cross-validation is proved unbiased. [AB] [JMLR](https://www.jmlr.org/papers/v8/sugiyama07a.html)
- Induced label shift: the artificial prevalence protocol (from Forman 2005) is the standard evaluation for quantifiers, and QuaPy bundles it with model selection. It has been criticised for unrealistic prevalence values and shift magnitudes. [AB] [DMKD 2024](https://link.springer.com/10.1007/s10618-024-01014-1); [QuaPy protocol docs](https://gitea-s2i2s.isti.cnr.it/moreo/QuaPy/src/branch/ieee/docs/source/manuals/protocols.md)
- González, Moreo, Sebastiani find that quantifiers robust to prior shift are not necessarily robust to covariate or concept shift. [AB] [arXiv](https://arxiv.org/html/2310.04565v1)

### Inferences
- **D5, nested selection with induced shift (hole 3).** Use the training CSV only: outer 5-fold CV, inner folds for candidate choice.
  1. Resample each validation fold to a preset grid of attack prevalence, such as {0.1, 0.3, 0.5, 0.7, 0.9}. A generic grid avoids encoding the known test prevalence of 55.1%.
  2. Add a second axis that shifts the TTL mix among normals, from 0.1 to 0.9, because the real shift is not pure label shift (Q2 own check).
  3. Pick the candidate with the best mean macro-F1 across the grid, and report worst-grid-point too.
  4. Freeze the code and configuration, then score test once.
- Report the current 0.575 as "test-selected" and report the D5 result beside it. The difference estimates the selection optimism directly, which answers Cawley's concern with this study's own number.
- Candidates to pass through D5: model family, class-bias values, prior-shift on/off, analyst-feedback on/off. Every choice that was informed by test results belongs in this list, including the feature set.
- The grid must not be tuned after seeing test results. Note in the write-up that the test TTL mix was inspected during this audit, and that the grid was fixed generically for that reason.

### Gaps
- Varma and Simon (2006) on nested CV could not be fetched (redirect to login), so nested CV is cited through Cawley and Talbot only.
- I found no NIDS paper that uses prevalence-protocol validation for selecting a detector, so D5 combines methods from quantification and domain generalisation.

## Q4. Which statistics show a gain is real? (hole 4)

### Takeaway
Use a paired bootstrap of test rows for macro-F1 and false-alarm differences (10,000 resamples for final intervals, 1,000 for screening), McNemar mid-p for paired binary decisions, repeated seeds and training resamples for training variance, and Holm correction across the confirmatory family.

### Cited Findings
- Bouthillier et al.: "As many sources of variation as possible should be randomized"; the decision "should not build solely on comparing average performance but account for variance"; "Resampling techniques such as out-of-bootstrap should be favored instead of fixed held-out test sets". Their criterion requires a result to be both significant and meaningful on P(A>B), with intervals by the non-parametric percentile bootstrap. [FT] [PDF](https://arxiv.org/pdf/2103.03098)
- Resample count, Hesterberg: "r = 1000 resamples is adequate" for quick standard errors or approximate intervals, but "when accuracy matters, r = 10^4 or more samples should be used". [FT] [PDF](https://arxiv.org/pdf/1411.5279)
- Macro-F1 intervals: Takahashi et al. derive large-sample analytical confidence intervals for micro- and macro-averaged F1, which had not been reported before. [AB] [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8936911/)
- McNemar: for algorithms that can be run once, McNemar's test is the only one with acceptable type I error; for algorithms that can be run 10 times, 5x2 cv is recommended. [AB, secondary listing] [Scilit](https://scilit.net/publications/a3ab33f209e4c6e9cc949a55198dc2a7); [Dietterich 1998](https://web.engr.oregonstate.edu/~tgd/publications/dietterich-approximate-statistical-tests-nc1998.pdf)
- McNemar variant: Fagerland et al. recommend the mid-p test, which never exceeded the nominal level in their 9,595 scenarios and was nearly as powerful as the asymptotic test. The exact conditional and continuity-corrected versions performed poorly. [AB] [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3716987/)
- Multiplicity: Holm's step-down procedure compares p-values against α/(k-i) in order of significance. Demšar recommends Wilcoxon and Friedman-based tests, but for comparisons over multiple datasets. [FT] [PDF](https://www.jmlr.org/papers/volume7/demsar06a/demsar06a.pdf)

### Inferences
- **D6, statistical protocol (hole 4).**
  - **Test-sampling uncertainty.** Fix predictions, then bootstrap test rows paired across the methods being compared. Use B = 10,000 for reported intervals and B = 1,000 while screening. Report the paired difference and its interval for macro-F1, 10-class false-alarm rate and binary false-alarm rate. Precomputing confusion counts per resample makes this CPU-cheap.
  - **Small classes.** Worms has 44 test flows, so a resample can distort macro-F1. Stratify the bootstrap by true class and say so in the write-up.
  - **Training variance.** Repeat XGBoost fits with 20 seeds at minimum, then with out-of-bootstrap resampling of the training rows, reusing the per-seed test probabilities. Report mean and spread. Seed-only spread is a lower bound on the variance.
  - **McNemar.** Run mid-p tests separately on normals only (false alarms) and attacks only (detections), because McNemar compares paired binary errors and cannot test macro-F1.
  - **Multiple comparisons.** Define the confirmatory family in advance, for example each pipeline stage against the baseline on macro-F1 and false-alarm rate, then apply Holm. Treat per-class comparisons as exploratory.
- Report a gain only when the interval excludes zero and the size meets a preset practical threshold, following Bouthillier's significant-and-meaningful criterion.

### Gaps
- The γ value Bouthillier suggests for "meaningful" was not extracted, and I did not find a specific seed count recommended in the passages read. The 20-seed floor above is my own engineering choice.
- The Dror et al. significance guide was found, but its treatment of F1 and multiple comparisons could not be confirmed from the snippets. [listing](https://ar5iv.labs.arxiv.org/html/1809.01448)
- Benjamini-Hochberg was not verified in this run. Only Holm is cited.
- No source was found on the number of paired-bootstrap resamples specifically for classifier-difference tests. Hesterberg's guidance is general.

## Q5. How should active-learning gains and prior-shift steps be evaluated without biasing the evaluated set? (holes 5, 6)

### Takeaway
Least-certain querying removes the hardest flows from the scored rows, so the evaluated set gets easier. The fix is to query from one part of the test set and score on another that is untouched, by cross-fitting. The same split answers the prior-shift concern. EM is label-free by design, so its risk is transductive leakage only, which cross-fitting measures.

### Cited Findings
- Active testing: choosing test points based on the training data or the evaluated model introduces sample-selection bias. Importance weighting with stochastic selection restores unbiasedness, while uniform random sampling is unbiased but high-variance at small budgets. [AB] [Kossen et al. 2021](https://arxiv.org/abs/2103.05331); [copy of the ICML paper](https://huggingface.co/datasets/SlowGuess/ICML_2021_OCR/blob/main/activetestingsampleefficientmodelevaluation/full.md)
- Active-learning evaluation pitfalls, Lüth et al., NeurIPS 2023: lack of evaluated data-distribution settings (P1), starting budgets (P2), query sizes (P3), neglect of the classifier configuration (P4) and of alternative training paradigms (P5). Methods should be tested against simpler alternatives. [FT, headings and abstract] [arXiv](https://arxiv.org/pdf/2301.10625)
- Security precedent, TESSERACT: uncertainty sampling picks "a subset of test objects (with unknown labels)", performance is measured by area under time, and labelling cost is reported beside it (for ALG1, in the first performance column of its cost table, AL at 1% with 709 labels gives AUT(F1,24m) 0.708 against 0.577 without updates). [FT] [PDF](https://www.usenix.org/system/files/sec19-pendlebury.pdf)
- EM prior shift: Saerens et al. (2002) give an EM procedure that estimates q(y) "without needing to estimate p(x|y)". Alexandari et al. first "calibrate predictions using the held-out training set, then perform domain adaptation on the calibrated predictions using EM". [FT] [PDF](https://arxiv.org/pdf/1901.06852)
- Garg et al.: the maximum-likelihood label-shift approach "dominates empirically", with consistency conditions that include classifier calibration and an invertible confusion matrix. [FT, abstract] [PDF](https://arxiv.org/pdf/2003.07554)
- Šipka et al. study experimentally how estimate quality depends on test set size. [AB] [arXiv](https://arxiv.org/abs/2106.11695v2)

### Inferences
- **D7, cross-fit analyst feedback (hole 5).**
  1. Split test rows into halves A and B at random, without using labels.
  2. Pick the 5 x 200 least-certain flows from A only, retrain, and score on B only. Swap A and B. Average the two results. Repeat over at least 5 random halves.
  3. Score the baseline on the same B rows, so both methods see identical rows.
  4. Add a random-query baseline, as Lüth requires alternatives, and report the labelling budget, as TESSERACT does.
  5. Quantify the current bias directly: compare the baseline model on all test rows with the same model on the current remaining rows. The difference is the easier-rows effect, with no retraining involved.
- **D8, cross-fit prior shift (hole 6).** Estimate the prior on half A and apply it to half B, then swap. Compare the in-place EM, cross-fit EM and oracle-prior results, and report the differences. With about 41,000 flows per half, I expect the in-place versus cross-fit gap to be small, but it must be measured. A small gap converts this hole into a one-line result. Calibrate on held-out training data before EM, following Alexandari.
- Label the deployment assumption: applying EM to a batch of flows is legitimate only if real deployment also sees batches. The split-half result supports this.

### Gaps
- I did not find a paper specifically auditing query-then-score-on-the-remainder in intrusion detection. The bias argument comes from the active-testing work on sample-selection bias.
- Lüth et al. does not, in the sections I read, prescribe a disjoint evaluation set.
- Whether TESSERACT's labelled objects are excluded from later AUT windows was not confirmed from the passages read.
- The original Saerens et al. paper was not read directly. Its method is cited through Alexandari et al.
- No literature was found on cross-fitting EM prior-shift estimates. D8 is a straightforward application of split-sample logic.

## Q6. What makes a tabular NIDS evasion realistic? What is known about TTL normalisation and hop-count defences, and which UNSW-NB15 features can an attacker control? (hole 7)

### Takeaway
Pierazzi's four constraints are the standard checklist. A TTL rewrite is one of the easier evasions to make real, since a source host can set it directly, but the claim still needs reachability, joint plausibility and a normaliser test. Flood already showed that the evasion is trivial, so the claim must be about the audit rather than the attack's novelty.

### Cited Findings
- Pierazzi et al. name four problem-space constraints that "it is fundamental to explicitly define": "Available transformations", "Preserved semantics", "Plausibility (or Inconspicuousness)" and "Robustness to preprocessing", and they introduce side-effect features. [FT] [PDF](https://arxiv.org/pdf/1911.02142). Note for citing: this arXiv version's abstract lists "absent artifacts" while its body lists "Robustness to preprocessing".
- Apruzzese et al.: "attacks at the problem-space are more representative of a realistic scenario", and "The only way in which an adversary could perform a real feature-space attack is by manipulating the conversion of the raw traffic data into its feature representation, which requires full power on the ML component." [FT] [PDF](https://arxiv.org/pdf/2106.09380)
- TTL is settable by attackers: Nmap's `--ttl` "Sets the IPv4 time-to-live field in sent packets to the given value." [FT] [Nmap docs](https://nmap.org/book/man-bypass-firewalls-ids.html)
- Han et al.'s traffic morphing changes inter-arrival times, TTL values, connection requests and payload padding. The perturb-ability paper maps this to UNSW-NB15 features: `sttl`, `dur`, `Sjit`, `Sintpkt`, `Sload`, `Stime`, `Ltime`, `tcprtt`, `synack`, `ackdat`, `sbytes`, `smeansz`, `dbytes`, `Dload`, `Spkts`, `Dpkts`. [FT] [PDF](https://arxiv.org/pdf/2409.07448)
- The perturb-ability score gives features inaccessible to the attacker a PS of 0 and treats PS of at least 0.87 as highly perturbable; defences select or mask features accordingly. [FT] [PDF](https://arxiv.org/pdf/2409.07448)
- Normaliser: Handley, Paxson and Kreibich's traffic normaliser lists the IP normalisation "Raise TTL to configured value". [FT, table row only] [USENIX](https://static.usenix.org/events/sec01/full_papers/handley/handley_html/node19.html)
- Hop-count filtering relies on the idea that an attacker can forge any IP header field but cannot falsify the number of hops, which a server can infer from TTL; it recognises close to 90% of spoofed packets. [AB] [Jin et al.](https://www.eecis.udel.edu/~hnw/paper/hcf.pdf)
- UNSW `ct_state_ttl` is defined as "No. for each state (6) according to specific range of values for source/destination time to live (10) (11)", so it depends on TTL. [FT] [dictionary in PDF](https://arxiv.org/pdf/2409.07448)
- Flood's heuristic attack also changes `Protocol` and `RTT`, showing that the published version goes beyond TTL alone. [FT] [PDF](https://distrinet.cs.kuleuven.be/news/bad_smells_euros_p_template-4.pdf)

### Inferences

**Attacker control of the official 42 features.** This is my own reasoning from the feature definitions, not a published classification.

| Control | Features | Reason |
|---|---|---|
| Source host, direct | `sttl`, `swin`, `stcpb` | Header values the sender sets |
| Source host, indirect | `sbytes`, `smean`, `spkts`, `dur`, `sinpkt`, `sjit`, `sload`, `rate`, `sloss` | Padding and pacing; many can only move one way |
| Application behaviour | `proto`, `service`, `trans_depth`, `ct_flw_http_mthd`, `is_ftp_login`, `ct_ftp_cmd`, `response_body_len` | Depends on the attack's protocol use; changing it may break the attack |
| Multi-flow counts | `ct_srv_src`, `ct_dst_ltm`, `ct_src_ltm`, `ct_src_dport_ltm`, `ct_dst_sport_ltm`, `ct_dst_src_ltm`, `ct_srv_dst`, `ct_state_ttl` | Depend on neighbouring flows, so per-flow edits are not self-consistent; `ct_state_ttl` depends on TTL |
| Path or victim | `dttl`, `dwin`, `dtcpb`, `dbytes`, `dmean`, `dpkts`, `dload`, `dloss`, `dinpkt`, `djit`, `synack`, `ackdat`, `tcprtt`, `state`, `is_sm_ips_ports` | Set by the victim or by network conditions, or fixed by addressing |

- **D9, problem-space audit of the rewrite (hole 7).**
  - **Available transformations:** source TTL only, by setting initial TTL. Treat `ct_state_ttl` as a side-effect feature, as the project already re-derives it.
  - **Preserved semantics:** the initial TTL must be large enough to reach the target. Without a known testbed topology, state this as an assumption and rerun with several sensor-to-target hop counts.
  - **Plausibility:** test the rewritten joint distribution, not only marginal `sttl`. Train an Isolation Forest or density model on training normals and compare rewritten-attack scores with held-out normals.
  - **Robustness to preprocessing:** simulate a normaliser by setting `sttl` to one constant in train and test. Compare with the TTL-free model, and report the detection and false-alarm cost.
  - **Hop-count check:** the CSVs have no source addresses, so per-source hop-count filtering cannot be implemented here. Say so as a limitation.
- Comparing with Flood §3.2 directly would be useful: add their protocol and RTT edits beside the TTL-only edit, to show how much of the evasion is TTL alone.
- A TTL-free model that remains accurate on D1 and D2 is the strongest defence available, because it removes the attacker's cheapest lever and does not depend on the fingerprint.

### Gaps
- The Handley paper's discussion of TTL ambiguity was not retrievable; only the normalisation-table row was confirmed.
- The text of the hop-count filtering PDF could not be extracted, so its details come from search snippets.
- The per-feature perturb-ability classes for UNSW-NB15 could not be extracted from the figure or table, so the control table above is my own.
- I found no study that empirically validates a TTL-rewrite evasion against a live UNSW-NB15-style detector with real packets. It cannot be done here because no packet regeneration is possible.

## Q7. How should a feature ranking from a 20,000-row sample be validated? (hole 8)

### Takeaway
A single 20,000-row ranking has no measured stability. Repeat the ranking over many subsamples on the training set only, report a stability measure with a confidence interval, and show that the top-5 conclusion holds on all 175,341 training rows and inside TTL strata.

### Cited Findings
- Nogueira, Sechidis, Brown (JMLR 2018) define stability as robustness of the selected feature set to variations in the training data, and provide a measure that supports confidence intervals and hypothesis tests. [FT, abstract and introduction] [PDF](https://www.jmlr.org/papers/volume18/17-514/17-514.pdf)
- Arp P3 classifies "preparatory work to identify useful features" on the test set as test snooping. [FT] [PDF](https://arxiv.org/pdf/2010.09470)
- Cawley and Talbot link selection bias to the feature-selection bias seen by Ambroise and McLachlan (2002). [FT] [PDF](https://www.jmlr.org/papers/volume11/cawley10a/cawley10a.pdf)

### Inferences
- **D10, ranking stability (hole 8).**
  1. Use the training CSV only. Draw at least 50 subsamples of 20,000 rows, stratified by class, and rank features by mutual information in each.
  2. Report the Nogueira stability of the top-5 and top-10 sets with a confidence interval, and how often each feature enters the top 5.
  3. Rank once on all 175,341 training rows and compare with the subsample consensus.
  4. Rerun inside `sttl`=254 only. If the top features change, the ranking was partly a fingerprint ranking, as Flood §6.2 warns.
  5. Repeat the "top-5 is about as good as all 42" comparison under D1, because that comparison inherits any fingerprint effect.

### Gaps
- Kuncheva's stability index and Saeys-style ensemble selection were not checked in this run.
- No source was found that sets a minimum sample size for mutual-information ranking on data of this shape, so the 50-repeat count is my own choice.

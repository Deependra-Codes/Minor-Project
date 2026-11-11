# What reviewers and examiners expect on the Results and Discussion slides of an ML intrusion-detection project on UNSW-NB15

Scope and tags. These notes extend `research_notes/Literature survey for project deck/` and `research_notes/UNSW NB15 detector hardening/evaluation_rigor.md`. Bibliographic details already verified there (Arp, Flood, Engelen, Apruzzese SoK, Pendlebury, Zoghi, Disha, Divekar, Talukder, Sarhan, Layeghy) are not repeated. **[FT]** means the quote was string-matched in a full-text copy extracted in this session. **[PN]** means the fact is taken from an earlier project note and was not re-read. New bibliographic records checked on Crossref this session:
- R. Sommer and V. Paxson, "Outside the Closed World: On Using Machine Learning for Network Intrusion Detection," *2010 IEEE Symp. Security and Privacy*, pp. 305–316, doi: 10.1109/SP.2010.25 — [Crossref](https://api.crossref.org/works/10.1109/SP.2010.25)
- G. Apruzzese, P. Laskov, E. Montes de Oca, W. Mallouli, L. Búrdalo Rapa, A. V. Grammatopoulos, and F. Di Franco, "The Role of Machine Learning in Cybersecurity," *Digital Threats: Research and Practice*, vol. 4, no. 1, pp. 1–38, Mar. 2023, doi: 10.1145/3545574 — [Crossref](https://api.crossref.org/works/10.1145/3545574). Full text read from [arXiv 2206.09707](https://arxiv.org/pdf/2206.09707).
- H. Hindy et al., "A Taxonomy of Network Threats and the Effect of Current Datasets on Intrusion Detection Systems," *IEEE Access*, vol. 8, pp. 104650–104675, 2020, doi: 10.1109/ACCESS.2020.3000179 — [Crossref](https://api.crossref.org/works/10.1109/ACCESS.2020.3000179). Full text read from [arXiv 1806.03517](https://arxiv.org/pdf/1806.03517), whose current version carries the IEEE Access title.
- D. Kus et al., "A False Sense of Security? Revisiting the State of Machine Learning-Based Industrial Intrusion Detection," *Proc. 8th ACM Cyber-Physical System Security Workshop (CPSS '22)*, pp. 73–84, 2022, doi: 10.1145/3494107.3522773 — [Crossref](https://api.crossref.org/works/10.1145/3494107.3522773); [arXiv 2205.09199](https://arxiv.org/pdf/2205.09199)
- A. S. Jacobs, R. Beltiukov, W. Willinger, R. A. Ferreira, A. Gupta, and L. Z. Granville, "AI/ML for Network Security: The Emperor has no Clothes," *Proc. ACM CCS 2022*, pp. 1537–1551, doi: 10.1145/3548606.3560609. The DOI and page 1537 were read from the PDF header. Full text was read from a [course-hosted copy](https://gangw.cs.illinois.edu/class/cs562/papers/exp-network-ccs22.pdf). This copy carries the ACM header, but I did not compare it with the ACM version.
- K. Jerabek, J. Luxemburk, R. Plny, J. Koumar, J. Pesek, and K. Hynek, "When Simple Model Just Works: Is Network Traffic Classification in Crisis?", arXiv:2506.08655, Jun. 2025. This is a preprint; no peer-reviewed venue was verified. — [arXiv](https://arxiv.org/pdf/2506.08655)

Project facts below come from the brief or from `/Users/singh.deependra-int/Desktop/Minor-Project/CLAUDE.md`. They are not re-derived. The CLAUDE.md rule "every number from results/" still applies to anything placed on a slide.

---

## Q1. Which metrics are mandatory, and why is accuracy alone insufficient on imbalanced data?

### Takeaway
The security-ML literature agrees on a non-negotiable pair: **detection rate (TPR, recall) and false-alarm rate (FPR), reported at the same operating point**. Two more items are expected: **per-class results** (a confusion matrix or per-class F1), plus **macro-F1** for the 10-class task. A threshold-free summary such as **AUC** is welcome, but Arp et al. say it should be bounded to tractable FPRs, and it never replaces the DR/FAR pair. Accuracy is acceptable only as a secondary number. On the UNSW-NB15 test file it also has an unusual floor: attacks are the majority (55.1%), so labelling everything "attack" already scores 55.1% accuracy.

### Cited Findings
- Arp et al., pitfall P7 "Inappropriate Performance Measures", present in 33% of the 30 reviewed papers: "it is typically insufficient to report just a single performance value, such as the accuracy, because true-positive and false-positive decisions are not observable." [FT] — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- Arp P7 on multi-class: "various security-related problems deal with more than two classes, requiring multi-class metrics… Common strategies, such as macro-averaging or micro-averaging are known to overestimate and underestimate small classes." [FT] — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- Arp P7 recommendation: "we recommend considering the practical deployment of a learning-based system and identifying measures that help a practitioner assess its performance… these measures typically differ from standard metrics, such as the accuracy or error." [FT] — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- Arp P8 "Base Rate Fallacy" (10% present): "99 % true positives are possible at 1 % false positives. Yet, if we consider the class ratio of 1:100, this actually corresponds to 100 false positives for every 99 true positives." [FT] — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- Arp P8 recommendation, in full: use "precision and recall as well as related measures, such as precision-recall curves"; when minority prevalence is inflated, "other measures like Matthews Correlation Coefficient (MCC) are more suitable"; "ROC curves and their AUC values are useful measures for comparing detection and classification approaches… we recommend considering the curves only up to tractable false-positive rates and to compute bounded AUC values"; and "discussing false positives in relation to the base rate of the negative class, which enables the reader to get an understanding of the workload induced by false-positive decisions." [FT] — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- Arp Fig. 2 caption: on an imbalanced dataset, "Only the precision-recall curve conveys the true performance"; "Given the ROC curve alone, the performance appears excellent, yet the low precision reveals the true performance." [FT] — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- Apruzzese, Laskov and Schneider (SoK, EuroS&P 2023), §7.2 recommendations: "As recommended by Arp et al. [8], at least two 'classification' performance metrics should be computed (we used tpr and fpr), which is trivial to accomplish." They also recommend measuring training and testing runtime. [FT] — [arXiv 2305.00550](https://arxiv.org/pdf/2305.00550)
- The SoK appendix justifies its metric choices: FPR "because any security system must exhibit low rates of false alarms"; TPR because "our primary focus is on intrusion detection"; and "Due to the base rate fallacy [8], we only use Acc to assess the multi-classification capabilities for the malicious classes." Footnote 21 adds: "In real scenarios, even a 0.0001% can be significant: a single false negative can compromise a system, whereas the fpr must be close to 0." [FT] — [arXiv 2305.00550](https://arxiv.org/pdf/2305.00550)
- SoK headline: "even a high F1 score may conceal a suboptimal false positive rate, making a given ML solution impractical for realistic deployments." [FT, also PN] — [arXiv 2305.00550](https://arxiv.org/pdf/2305.00550)
- Apruzzese et al., DTRAP 2023: "accuracy can be misleading in the presence of imbalanced data distributions, which is typical in cyber-threat detection because malicious activities tend to be rare events." Its Table 1 says Detection Rate "measures the capacity of identifying attacks, but it does not consider false alarms", and FPR is "Useful for measuring the amount of false alarms". Footnote 19: "a FPR of 1%: it may appear low, but if the environment generates 300k alarms… such FPR corresponds to 3000 false alarms." [FT] — [arXiv 2206.09707](https://arxiv.org/pdf/2206.09707)
- Hindy et al., IEEE Access 2020: "In order for an IDS to be considered effective, high detection rate and low false positive rate are key aspects to consider… depending only on detection rate as the only evaluation metric doesn't reflect an IDS performance." Its recommendations say "metrics - other than accuracy - should be considered… For example, FP and Recall should be reported. Furthermore, the geometric mean should be used with imbalanced datasets", and "Relying on the recorded loss and accuracy without measuring proposed evaluation metrics may result in misleading assessments." [FT] — [arXiv 1806.03517](https://arxiv.org/pdf/1806.03517)
- Engelen, Rimmer and Joosen (SPW 2021) on the CICIDS2017 authors' benchmarks: "the lack of per-class performance measurements, such as a confusion matrix or per-class F1-score, does not allow to fully assess utility… Providing only aggregated precision, recall and F1-score for a given highly imbalanced dataset obscures effectiveness of the ML algorithms for different attack classes." [FT] — [KU Leuven PDF](https://lirias.kuleuven.be/retrieve/713070)
- Sommer and Paxson (S&P 2010), §III-B "High Cost of Errors": "A false positive requires spending expensive analyst time examining the reported incident only to eventually determine that it reflects benign underlying activity. As argued by Axelsson, even a very small rate of false positives can quickly render an NIDS unusable." §IV-C: "limiting false positives must be a top priority for any anomaly detection system", and "without a clear objective no anomaly detection system can achieve a tolerable amount of false positives without unacceptably compromising on its detection rate." [FT] — [author PDF](https://www.icir.org/robin/papers/oakland10-ml.pdf)
- The UNSW-NB15 authors compared five classifiers "in terms of accuracy and false alarm rates" (Moustafa & Slay 2016). [PN] — [OpenAlex abstract](https://api.openalex.org/works/doi:10.1080/19393555.2015.1125974)
- Flood et al. §6.2: "high F1 scores are not enough to validate a NIDS model's performance." [PN] — [DistriNet PDF](https://distrinet.cs.kuleuven.be/news/bad_smells_euros_p_template-4.pdf)
- Per-class results expose what aggregates hide on this exact split. On the official files, Random Forest gets F1 0% on Analysis and 7% on Backdoor (Divekar et al.). [PN] — [arXiv 1811.05372](https://arxiv.org/abs/1811.05372)
- Official test-file composition: 45,332 attacks and 37,000 normals. Zoghi and Serpen report "790 out of 45,332 attack records" missed and "1,022 of 37,000 Normal records" falsely flagged. [FT] — [arXiv 2205.06177](https://arxiv.org/pdf/2205.06177). The share is 45,332 / 82,332 = 55.1%, matching the project's "true 55.1%" (CLAUDE.md).

### Inferences
- **Minimum metric set for the one Results slide, in priority order:**
  1. Binary detection and FAR at one stated threshold. Baseline: 98.2% / 26.2%. Final: 97.3% / 15.5%.
  2. 10-class macro-F1, with the 10-class FAR beside it. Baseline: 0.505 / 24.3%. Final: 0.577 / 19.7%.
  3. Per-class F1 or the confusion matrix. A mini-bar on the slide or a backup slide is enough, as long as Analysis, Backdoor and Worms are visible.
  4. Binary AUC as the threshold-free check: 0.983 to 0.987 (CLAUDE.md).
  5. The test base rate (55.1% attacks) in a footnote.

  Accuracy may appear only as a secondary column, paired with the ceiling (93.60%).
- **Why accuracy misleads here, in one line:** the test file is 55.1% attack, so the "flag everything" rule already scores 55.1% accuracy at 100% FAR. Accuracy also mixes the 26.2% FAR on normals with the 98.2% detection on attacks.
- **Illustrative arithmetic.** These are my numbers from the rounded rates, not from `results/`. Check them against `results/` before using them. The baseline (98.2% DR, 26.2% FAR) implies binary accuracy ≈ (0.982×45,332 + 0.738×37,000) / 82,332 ≈ 87.2%. The final binary setting (97.3% / 15.5%) implies ≈ 91.6%. The cross-fitted halves and the 2,000 labelled flows may change the exact figures.
- **The base-rate point runs the other way in deployment.** In real networks attacks are rare. Jerabek et al. note "real environments typically have ratio << 1%" ([arXiv 2506.08655](https://arxiv.org/pdf/2506.08655)). So a FAR of 15.5% would bury an analyst in alerts there. The Discussion slide should say this plainly: the result is a benchmark comparison, not a deployable operating point (see Q4).
- **On the 10-class task, macro-F1 is the right headline,** because it weights Worms (small) the same as Generic (large). Arp's caveat that macro-averaging can "overestimate" small classes is the reason to show per-class F1 next to it, not to hide macro-F1.
- **Red flags on metrics (reviewer view):**
  - accuracy or weighted-F1 as the only headline;
  - detection without FAR, or FAR without the detection at the same threshold;
  - AUC alone;
  - no per-class table on a 10-class task;
  - precision quoted on the attack-majority test set as if it held in deployment;
  - no base rate stated.

### Gaps
- The Apruzzese DTRAP footnote also claims that "an Accuracy of 99.99% can be obtained by only detecting 1 malicious sample (out of 10)" in a 9,990/10 dataset. The arithmetic gives (9,990 + 1) / 10,000 = 99.91%. Do not quote that number. The 300k-alarm example is arithmetically fine.
- I found no source that prescribes macro-F1 specifically for UNSW-NB15. The recommendation rests on Arp's multi-class remark and Engelen's per-class requirement.
- Bounded (partial) AUC: Arp recommends it, but I did not check whether `results/` contains a partial-AUC figure.

---

## Q2. What makes a comparison with prior work fair on UNSW-NB15?

### Takeaway
A fair comparison holds five things fixed:
1. **The same files** (official 175,341 / 82,332 split).
2. **The same task** (binary or 10-class, never mixed).
3. **The same metric pair at a stated operating point** (DR + FAR, or macro-F1).
4. **No test-set tuning.**
5. **Comparators grouped by protocol.**

Random-split and cross-validation numbers on UNSW-NB15 are systematically higher. One paper shows this on the same model: 95.08% accuracy at 2.97% FAR under 10-fold CV against 91.31% at 8.60% FAR on the official files. Even the strongest official-split paper mixes the two protocols in its comparison table. That table is the template of what not to do.

### Cited Findings
- **Same model, two protocols.** Tama and Rhee (Neural Computing and Applications, 2019) ran gradient-boosted machines on UNSW-NB15. Zoghi and Serpen summarise the result: GBM "provided 95.08% accuracy and 2.97% false alarm rate using 10-fold cross-validation and the accuracy of 91.31% and false alarm rate of 8.60% using the Hold-Out method on the original UNSW-NB15 train and test subsets." [FT, secondary: quoted from Zoghi & Serpen's preprint] — [arXiv 2205.06177](https://arxiv.org/pdf/2205.06177)
- **Mixed-protocol comparison table.** Zoghi and Serpen's Table 10 lists Tama and Rhee [46] with the cross-validation figures (accuracy 95.08%, FPR 2.97%), not the official-split ones. The same table includes [47], which "used 5-fold cross-validation without resampling to generate the test and training subsets". Both sit beside Zoghi's own official-split result. [FT] — [arXiv 2205.06177](https://arxiv.org/pdf/2205.06177)
- **The strongest verified official-split binary result.** Zoghi and Serpen report detection 98.26% and FAR 2.76% (1,022 / 37,000). It comes after two post-hoc algorithms that revise "the final classification decision in the testing phase" using prediction errors measured "during the validation phase". The authors say Algorithm #2 computes errors "for the test subset regardless of values for the real target variables", so it is label-free but transductive on test predictions. [FT] — [arXiv 2205.06177](https://arxiv.org/pdf/2205.06177). Before the post-hoc step, an earlier project note derived FAR 6.64% at detection 91.60% and macro-F1 0.4889 from their confusion matrix. [PN] — `research_notes/UNSW NB15 detector hardening/gain_methods.md`
- **Other official-split comparators.** Disha and Waheed (DT, 20 GIWRF features): FPR 16.84% with the full feature set and 9.14% with 20 features, binary. [PN] — [open PDF](https://cybersecurity.springeropen.com/counter/pdf/10.1186/s42400-021-00103-8). Divekar et al.: per-class F1 on the official files; macro-F1 by project arithmetic is RF 0.467 and DT 0.495. [PN] — [arXiv 1811.05372](https://arxiv.org/abs/1811.05372). Jiang et al.: 77.16% multiclass accuracy on the official partition. [PN] — [IEEE Access PDF](https://ieeexplore.ieee.org/ielx7/6287639/8948470/08998253.pdf)
- **Non-comparable headline numbers.** Talukder et al. report 99.95% (ET) after random oversampling *before* the 10-fold split. [PN] — [arXiv 2401.12262](https://arxiv.org/abs/2401.12262). Sarhan et al. use a 70/30 re-split and drop TTL features. [PN] — [arXiv 2101.11315](https://arxiv.org/abs/2101.11315)
- **Why random splits inflate scores.** Jerabek et al. report: "most datasets contain over 50% redundant samples (identical packet sequences), which frequently appear in both training and test sets due to common splitting practices. This redundancy can lead to overestimated model performance." [FT] — [arXiv 2506.08655](https://arxiv.org/pdf/2506.08655). Flood et al. say of homogeneous attack traffic: "standard, randomised train/test splits result in data leakage. No papers in our overview commented on this or amended their evaluation process." [FT] — [DistriNet PDF](https://distrinet.cs.kuleuven.be/news/bad_smells_euros_p_template-4.pdf)
- **The "benchmark lottery".** Apruzzese et al. (DTRAP) warn that assessments "may consider unfair comparisons that inflate the results to favor a given ML solution", and that "many research papers simply focus on providing 'better numbers' than past work, overlooking the assumptions made by such past work… any result that stems from unrealistic scenarios is of questionable value." [FT] — [arXiv 2206.09707](https://arxiv.org/pdf/2206.09707)
- **Same settings for method and baseline.** The SoK says a paper must evaluate "(i) the proposed method, and (ii) a suitable baseline for comparison—both of which should be assessed in the same settings." [FT] — [arXiv 2305.00550](https://arxiv.org/pdf/2305.00550)
- **Simple and non-learning baselines.** Arp P6: "simple models should also be considered throughout the evaluation… it is critical to check whether non-learning approaches are also suitable." [FT] — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- **Test isolation.** Arp P3/P5, already in earlier notes: "test data should be split early… and stored separately until the final evaluation"; and "over-optimistic results can be easily produced by tuning hyperparameters or calibrating thresholds on the test data". [PN] — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- **Random test sets are not enough.** Kus et al. conclude that "the currently used (traditional) evaluation methodology, mainly focusing on recall, precision, or F1-score metrics on a randomly chosen test set, is insufficient." [FT] — [arXiv 2205.09199](https://arxiv.org/pdf/2205.09199)
- **A conflicting claim about stationarity.** Divekar et al. write: "Data stationarity is maintained between the training and test sets in NB15; as seen in Table III, both have similar distributions". Their Table III compares class proportions only. [FT] — [arXiv 1811.05372](https://arxiv.org/pdf/1811.05372). The project measured a within-class change instead: normals on sttl 62/254 make up 23.9% of training and 51.8% of test (CLAUDE.md). The two claims address different quantities and are not a direct contradiction.

### Inferences
- **Comparison table for the Results slide (or a backup slide).** Columns: Study | Split | Task | Detection | FAR | Macro-F1 | Note. Rows:
  - project baseline;
  - project final;
  - Zoghi & Serpen, official binary, before and after post-hoc: 91.60% / 6.64% / 0.489 and 98.26% / 2.76% / n.r.;
  - Disha & Waheed, official binary: FPR 9.14%, detection not in notes;
  - Divekar et al., official 10-class: macro-F1 about 0.47–0.50 by arithmetic;
  - Tama & Rhee, official hold-out 91.31% accuracy / 8.60% FAR, against CV 95.08% / 2.97%.

  Put Talukder (99.95%) in a separate shaded row labelled "random re-split + oversampling before split: not comparable".
- **Be honest about where the project loses.** On binary FAR the project does not lead: 15.5% at 97.3% detection, against Zoghi's 2.76% at 98.26% and Tama & Rhee's 8.60% hold-out FAR. A reviewer will see this at once, so the slide must say it. The project's comparative strength is 10-class macro-F1 on the official split: 0.577 final and 0.505 baseline, against 0.489 (Zoghi, pre-post-hoc) and about 0.47–0.50 (Divekar). That comparison is made without test labels for tuning.
- **Compare at matched operating points.** FARs at different detection rates cannot be ranked. If `results/` has the ROC, report the project's FAR at 91.60% detection, so it sits beside Zoghi's pre-post-hoc point. This follows Arp's advice to read curves at tractable FPRs.
- **Disclose that the project's own pipeline is transductive.** EM and the class bias use unlabelled test-half predictions, and the analyst labels come from the test halves. Zoghi's post-hoc step is in the same family. A fair slide footnote states that both use unlabelled test predictions and that the project additionally uses 2,000 analyst labels. CLAUDE.md gives the no-label variant: binary FAR 16.0% at 96.1% detection, 10-class macro-F1 0.547.
- **Red flags in comparisons (reviewer view):**
  - random-split or CV numbers in the same column as official-split numbers;
  - binary results set against 10-class results;
  - accuracy-only comparators;
  - "SOTA" claims built on a cherry-picked metric;
  - comparator numbers copied without checking their split;
  - no simple or non-learning baseline.

### Gaps
- I could not open Tama and Rhee's paper (Neural Comput. Appl. 31(4):955–965, 2019, per Zoghi's reference list), so the 95.08/2.97 and 91.31/8.60 figures are second-hand. Their DOI was not verified.
- An aggregator page ([emergentmind](https://www.emergentmind.com/topics/unsw-nb15)) cites an official-split binary pipeline with 97.95% detection and 27.73% false alarms using 19 features. That would be a near-twin of the project's 98.2% / 26.2% baseline. I could not find the primary source in one targeted search, so the figure is not used.
- Disha and Waheed's detection rate at FPR 9.14% is not in the earlier notes, so their operating point is incomplete.
- Zoghi's macro-F1 after the post-hoc step was not derived.

---

## Q3. Which evaluation pitfalls do security-ML papers flag, and how should a project that avoids them say so in one line?

### Takeaway
Reviewers check the Arp et al. list (P1–P10), the Apruzzese pragmatic-assessment items (two metrics, same settings, repetitions, runtime), Engelen's per-class rule, Sommer and Paxson's demand to *understand* errors, and Flood's TTL/protocol shortcut on UNSW-NB15. Arp found that only 22% of pitfall instances were discussed in the papers. A slide that names each pitfall and its countermeasure in one line therefore stands out. The project's TTL experiment is a stress test of a *known* artefact (Flood 2024), not a discovery, and the slide must say so.

### Cited Findings
- Arp prevalence: the pitfalls affect "between 17 % and 90 % of the selected papers. Each paper suffers from at least three of the pitfalls and only 22 % of instances are accompanied by a discussion in the text." Their stated tone: "Our objective here is not to blame researchers for stepping into pitfalls but to raise awareness." [FT] — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- Arp P1 (sampling bias): "it is common practice to rely on synthetic data or to combine data from different sources, both of which can introduce bias… In any case, limitations of the used dataset should be openly discussed." [FT] — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- Arp P2 (label inaccuracy): "labels should be verified whenever possible, for instance, by manually investigating false positives or a random sample"; "instances with uncertain labels must not be removed from the test data"; and "changes in adversary behavior may alter the ratio between different classes over time… introducing a bias known as label shift." [FT] — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- Arp P4 (spurious correlations), P5 (biased parameters), P6 (baselines): quotes in [PN] `evaluation_rigor.md` Q1 — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- Arp P9 (lab-only evaluation, 47% present): "Many learning-based systems in security are evaluated solely in laboratory settings, overstating their practical impact… closed-world setting with limited diversity and no consideration of non-stationarity." [FT] — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- Flood et al. on UNSW-NB15: "the Protocol and TTL features overlap minimally between the benign and malicious classes and it is possible to separate these classes with 98% accuracy using these features alone"; they themselves rewrote "TTL values to match those of benign traffic"; and "without modification, UNSW NB15 is unsuitable for evaluating the ability of classifiers to generalise between attack categories." [PN] — [DistriNet PDF](https://distrinet.cs.kuleuven.be/news/bad_smells_euros_p_template-4.pdf)
- A TTL shortcut in another NIDS dataset. Jacobs et al. reproduced an nPrintML IDS on CIC-IDS-2017 at "a 0.999 F1-score". Their extracted tree showed "the top nodes rely on bits of the IP TTL field of the packets to separate the Benign class from the others", because attacks came from outside hosts running Kali Linux (initial TTL 64) and Windows 8.1 (128). They call this "underspecification", which shows up as "shortcut learning, presence of spurious correlations, and vulnerability to out-of-distribution samples." [FT] — [CCS'22 copy](https://gangw.cs.illinois.edu/class/cs562/papers/exp-network-ccs22.pdf)
- Sommer and Paxson §IV-D2 "Understanding results": "The most important aspect of interpreting results is to understand their origins… Researchers need to manually examine false positives. If when doing so one cannot determine why the system incorrectly reported a particular instance, this indicates a lack of insight." Their cautionary tale is a tank detector that "had simply learned to detect the color of the sky". [FT] — [author PDF](https://www.icir.org/robin/papers/oakland10-ml.pdf)
- Sommer and Paxson on splitting: subdividing "can work well if it is performed in advance of the actual study… the splitting must be unbiased with regards to the features the anomaly detection system examines." [FT] — [author PDF](https://www.icir.org/robin/papers/oakland10-ml.pdf)
- Apruzzese SoK repetitions: with large training sets, "we recommend at least 3x3 repetitions (i.e., changing E and T three times each)"; with small ones, "at least 10x10". [FT] — [arXiv 2305.00550](https://arxiv.org/pdf/2305.00550)
- Apruzzese DTRAP on protocol: "Meaningful assessments must consider the realistic distribution of data and take into account the (likely) temporal shift. Traditional cross-validation techniques… should be used only for tuning." [FT] — [arXiv 2206.09707](https://arxiv.org/pdf/2206.09707)
- Engelen per-class rule: see Q1. [FT] — [KU Leuven PDF](https://lirias.kuleuven.be/retrieve/713070)

### Inferences
- **One-liners for the slide, one per pitfall.** Each line uses only project facts from CLAUDE.md.

| Pitfall (source) | One line for the slide |
|---|---|
| P3 data snooping / P5 test tuning (Arp) | "Model, thresholds and query rule chosen on training data only; test split into two halves, each scored by settings fixed on the other." |
| P6 baselines (Arp; SoK "same settings") | "XGBoost picked on a training hold-out over other learners; all methods scored on the same official test file." |
| P7/P8 metrics, base rate (Arp; SoK) | "Detection and false alarms at one threshold; macro-F1 for 10 classes; test is 55.1% attacks, real traffic far fewer." |
| P4 spurious correlation / shortcut (Arp; Flood; Jacobs) | "Known TTL artefact tested: attack sttl set to 31 drops detection 98.2% to 0.23%; TTL-free model 97.9%." |
| P2 label quality (Arp; Engelen) | "Identical flows with different labels cap 10-class accuracy at 93.60%; twins kept in test, not removed." |
| P2 label shift (Arp) | "Attack share re-estimated without labels (EM): 61–64% against true 55.1%." |
| P9 lab-only (Arp; Sommer & Paxson) | "Single 2015 testbed; no live-traffic validation (stated limitation)." |
| Repetitions (SoK 3×3) | "Means over three split seeds × two test halves; range shown." |
| Per-class (Engelen) | "Per-class F1 / confusion matrix shown; Analysis and Backdoor have label twins." |

- The CLAUDE.md wording "Known artefact (Flood et al. 2024)" is the right framing. The project's contribution is the measured size of the evasion and the TTL-free control, not the discovery that TTL is a shortcut.
- "Twins kept in test, not removed" is backed directly by Arp's "instances with uncertain labels must not be removed from the test data". Cite it if an examiner asks why the project did not deduplicate.
- The SoK asks for "3x3 repetitions (changing E and T)". The project varies the test partition (seeds 42–44 × two halves), but I have no evidence that it resamples the training set. Call it "3 seeds × 2 halves" and do not claim 3×3.
- **Consolidated red-flag checklist (what examiners attack):**
  - test data used for any choice (features, model, threshold, EM settings, query rule);
  - random re-split or oversampling before the split;
  - accuracy-only or F1-only headline with no FAR;
  - no per-class results;
  - comparison with random-split SOTA;
  - TTL or other testbed artefacts not addressed;
  - "zero-day" claims on UNSW-NB15 without a TTL-controlled result (Flood says cross-category generalisation is unsupported unmodified);
  - single run with no spread;
  - no simple baseline;
  - no limitations or threat-model statement;
  - errors not explained in traffic terms (Sommer & Paxson).

### Gaps
- No source states how a *slide* (as opposed to a paper) should compress pitfalls. The one-liner format is my inference from Arp's 22%-discussion finding.
- I did not verify in `ids/` or `results/` that a TTL-only or sttl+proto baseline was reported. Earlier notes recommend one (Arp P6, Flood §3.2).

---

## Q4. How should a project present binary accuracy or FAR that is worse than literature headlines when its evaluation is stricter?

### Takeaway
Lead with the protocol, then the numbers. Put matched-protocol comparators next to them. Quantify what the stricter protocol costs, citing the published same-model gap. Then name the one place the project is honestly behind (Zoghi's binary FAR). Published critiques use calm, non-accusatory wording: "inflated", "over-optimistic", "false sense of security", "near-perfect … but". Pair the critique with a constructive claim, so the slide does not read as an excuse.

### Cited Findings
- Kus et al. abstract: "reported near-perfect detection rates of machine learning-based intrusion detection might create a false sense of security"; "detection rates dropping to between 3.2 % and 14.7 % for some types of attacks". Conclusion: classifiers "are largely unable to successfully detect unknown attacks… despite scoring high in widely-used performance metrics. Thus, the results reported by related work can lead to a false sense of security for practitioners." [FT] — [arXiv 2205.09199](https://arxiv.org/pdf/2205.09199)
- Pendlebury et al. (TESSERACT): "Published F1 scores of up to 0.99" are "inflated due to two pervasive sources of experimental bias". [PN] — [arXiv 1807.07838](https://arxiv.org/pdf/1807.07838)
- Apruzzese DTRAP: "The result is that all papers propose ML methods that achieve near-perfect performance—but what is the practical impact of all such researches?" [FT] — [arXiv 2206.09707](https://arxiv.org/pdf/2206.09707)
- Apruzzese SoK, footnote 26, on reporting weaker settings: "Even if the performance with the 'small' T is subpar, it would not subtract to the paper's contribution." Its closing line: "meeting the requirements for our pragmatic assessment is well within the reach of most researchers." [FT] — [arXiv 2305.00550](https://arxiv.org/pdf/2305.00550)
- Flood et al.: "pernicious" flows "preventing classifiers from achieving perfect accuracy, instead presenting near-perfect accuracy. The former implies that classification may be trivial whilst the latter does not, justifying the use of complex ML architectures." [FT] They also concede that "imperfect NIDS datasets are still useful tools for researchers and can be completely sufficient for certain tasks." [PN] — [DistriNet PDF](https://distrinet.cs.kuleuven.be/news/bad_smells_euros_p_template-4.pdf)
- Jerabek et al.: "Although 100% accuracy is often viewed as the theoretical upper bound… it is not achievable for many of the datasets. The true upper limit is often lower, leaving the researchers unknowingly chasing higher performance scores despite the inherent data limitations." [FT] — [arXiv 2506.08655](https://arxiv.org/pdf/2506.08655)
- Arp's tone guide: "all of the papers analyzed provide excellent contributions… Our objective here is not to blame researchers." [FT] — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- The same-model protocol gap is 95.08% to 91.31% accuracy and 2.97% to 8.60% FAR, from CV to the official files (Tama & Rhee via Zoghi). [FT, secondary] — [arXiv 2205.06177](https://arxiv.org/pdf/2205.06177)
- Cross-dataset collapse: models trained elsewhere reach at most 9.63% F1 on NF-UNSW-NB15. [PN] — [arXiv 2205.04112](https://arxiv.org/abs/2205.04112)

### Inferences
- **Suggested Results-slide phrasing** (numbers from CLAUDE.md; check against `results/`): "Official UNSW-NB15 split, no test-set tuning: binary detection 97.3% at 15.5% false alarms; 10-class macro-F1 0.577 (baseline 0.505). Random-split papers report 99%+, but the same model loses about 4 accuracy points and triples its false alarms when moved from cross-validation to the official files [Tama & Rhee, via Zoghi]."
- **Address the strongest rival in a footnote, not by omission.** Suggested wording: "Zoghi & Serpen report 2.76% FAR on the official split after a post-hoc test-phase step; before it, 6.64% FAR at 91.6% detection and macro-F1 0.489. Our 10-class macro-F1 is higher; our binary FAR is not."
- **Turn the worse number into the finding.** The project can explain *why* its FAR is high, and the literature rarely does. False alarms sit almost entirely on sttl 62/254: 99.98% of them. Those values carry 51.8% of test normals against 23.9% of training normals. Out-of-fold FAR on those normals is 31.2% in training against 50.5% on test (CLAUDE.md). This is Sommer and Paxson's "understand their origins" standard in action. Present it as the Discussion slide's first point.
- **A pattern for the takeaway headline:** "[Lower] headline because [stricter protocol]; [quantified] what drives the gap; [one thing] only labels fix." For example: "False alarms are a traffic-shift problem: label-free steps move the threshold, only analyst labels improve the detector (AUC 0.983 to 0.987)" (CLAUDE.md).
- **Avoid these phrasings:** "outperforms the state of the art" (it does not on binary FAR); "competitive with 99% methods" (protocols differ); "near-perfect"; and adjectives about other authors' rigour. Arp, Kus and Apruzzese all critique protocols, not people.

### Gaps
- No source found gives a template for B.Tech or viva slides on negative comparisons. The phrasing patterns are taken from research papers.
- The "triples its false alarms" wording rests on the second-hand Tama & Rhee figures (2.97% to 8.60%). If those cannot be confirmed in the primary paper, say "rises from about 3% to about 9%" with the secondary citation, or drop the line.

---

## Q5. How should data-quality ceilings, shortcut features and distribution shift appear in the Discussion?

### Takeaway
Show each as one bounded, quantified fact with a precedent citation:
- **Ceiling.** Identical flows with different labels cap 10-class accuracy at 93.60% and macro-F1 at 0.785–0.788. Draw it as a dashed line on the results chart. Precedent: Jerabek et al.'s "maximum achievable accuracy".
- **Shortcut.** TTL rewrite to 31 takes detection from 98.2% to 0.23%; the TTL-free model stays at 97.9%. Precedent: Flood et al. and Jacobs et al.
- **Shift.** Test normals moved onto sttl 62/254: 23.9% in training against 51.8% in test, with FAR on them 31.2% against 50.5%. Precedent: Apruzzese DTRAP, Sommer & Paxson, Arp P2 and P9.

Each item should say what it limits and what the project did about it.

### Cited Findings
- **Maximum achievable accuracy, defined.** Jerabek et al. "define a dataset metric called maximum achievable accuracy". It assumes a perfect model that classifies all unique samples and all single-class duplicates correctly and, "for each 'cluster' of duplicates with conflicting labels (Ci), it predicts the most frequent class… this metric provides an upper bound on the maximum achievable classification accuracy." Eq. 1: Max Acc = (N_unique + N_same + Σ_i #Maj(C_i)) / N. [FT] — [arXiv 2506.08655](https://arxiv.org/pdf/2506.08655)
- Jerabek et al. on what it means: "duplications mixed across multiple classes practically create a multi-label problem. Yet, hardly anyone in the traffic classification domain has ever acknowledged this." "For some datasets, this upper bound can be as low as 93%." [FT] — [arXiv 2506.08655](https://arxiv.org/pdf/2506.08655)
- Jerabek et al. on UNSW-NB15 in their own packet-sequence representation (random splits, not the CSV features): max accuracy 99.17% against the best baseline's 98.31%. In their Table 6, 60.30% of malicious samples are "mixed with benign" and the estimated "Minimal FPR" is 2.65%. They comment: "duplicate samples among both benign and attack classes will inevitably cause a high number of false positives." [FT] — [arXiv 2506.08655](https://arxiv.org/pdf/2506.08655)
- Flood et al. on class overlap in UNSW-NB15: "the three most common combinations of forward and backward packets counts for the Exploits class also make up 40% of the Shellcode and Reconnaissance classes, and many of these flows appear to be notionally identical." Fuzzers contains routing attacks "statistically identical to their benign equivalents". [PN] — [DistriNet PDF](https://distrinet.cs.kuleuven.be/news/bad_smells_euros_p_template-4.pdf)
- Zoghi and Serpen's preprint abstract: "Analysis of the dataset suggests that it suffers from class imbalance and class overlap in the feature space." [FT] — [arXiv 2205.06177](https://arxiv.org/pdf/2205.06177)
- Arp P2: keep uncertain-label instances in test, and treat label shift as a known bias. See Q3. [FT] — [arXiv 2010.09470](https://arxiv.org/pdf/2010.09470)
- Shortcut: Flood's 98% TTL+protocol separation and the published TTL rewrite [PN]; Jacobs' CIC-IDS-2017 TTL-bit shortcut and the underspecification framing [FT] — [Flood PDF](https://distrinet.cs.kuleuven.be/news/bad_smells_euros_p_template-4.pdf); [Jacobs copy](https://gangw.cs.illinois.edu/class/cs562/papers/exp-network-ccs22.pdf)
- Flood on TTL as a fingerprint: TTL "appears to inadvertently fingerprint operating systems" [PN]; and "If a feature is inexplicably highly discriminative then perhaps it should be discarded" [PN] — [DistriNet PDF](https://distrinet.cs.kuleuven.be/news/bad_smells_euros_p_template-4.pdf)
- Sommer and Paxson §III-D, "Diversity of Network Traffic": "Even within a single network, the network's most basic characteristics—such as bandwidth, duration of connections, and application mix—can exhibit immense variability." [FT] — [author PDF](https://www.icir.org/robin/papers/oakland10-ml.pdf)
- Sommer and Paxson on ground truth: "One must collect ground-truth via a mechanism orthogonal (unrelated) to how the detector works." Inspecting a random sample is acceptable when there are too many false positives. [FT] — [author PDF](https://www.icir.org/robin/papers/oakland10-ml.pdf)
- Apruzzese DTRAP: "only few papers… consider the concept drift, which is intrinsic in cybersecurity"; "Meaningful assessments must consider the realistic distribution of data and take into account the (likely) temporal shift." [FT] — [arXiv 2206.09707](https://arxiv.org/pdf/2206.09707)
- Jacobs et al. list "an inherent inability for out-of-distribution (o.o.d.) generalizations (i.e., test data distribution is different from training data distribution)" as a form of underspecification. [FT] — [Jacobs copy](https://gangw.cs.illinois.edu/class/cs562/papers/exp-network-ccs22.pdf)

### Inferences
- **Ceiling.** On the results bar chart, draw a dashed line at 93.60% for 10-class accuracy and a shaded band at 0.785–0.788 for macro-F1. Label it "max achievable: identical flows, different labels". Cite Jerabek et al. for the concept, and say it was computed on the project's CSV features. The project's ceiling (93.60%) sits right at the low end Jerabek report ("as low as 93%"). Frame it as remaining headroom: final macro-F1 0.577 against a ceiling bracket of 0.785–0.788. Note that Analysis (91%) and Backdoor (90%) are the classes with twins (CLAUDE.md).
- **Shortcut.** Use two numbers and one sentence: "Attack TTL set to 31: detection 98.2% to 0.23%. Model without TTL: 97.9%, immune. Known artefact [Flood 2024]; same mechanism seen in CIC-IDS-2017 [Jacobs 2022]." Add the scope limit: only 11 sttl values occur in training, and the sweep has 8 levels (CLAUDE.md). That keeps the claim bounded.
- **Shift.** A small two-bar figure works well here: share of normals on sttl 62/254 (train 23.9%, test 51.8%) beside FAR on those normals (out-of-fold train 31.2%, test 50.5%). The caption should read: "normal traffic changed, not only the mix". This is what separates covariate or concept change from pure label shift. It explains why EM, which corrects label shift only, overestimates the attack share (61–64% against 55.1%). It also explains why only analyst labels raise AUC. Cite Apruzzese DTRAP (shift must be considered) and Arp P2 (label shift).
- **Limitations, in one line each.** Single 2015 synthetic testbed (Arp P1, P9; Sommer & Paxson diversity). Attack-majority test set, so FAR would be costlier in deployment (Arp P8). Analyst labels are simulated from dataset labels, which are themselves noisy (Arp P2; Sommer & Paxson orthogonal ground truth). The TTL-evasion threat model is a single-feature rewrite (Apruzzese DTRAP 2022, in earlier notes).
- **Order on the Discussion slide:** (1) why FAR is high (shift); (2) why the ceiling caps 10-class results (twins); (3) why TTL results need a control (shortcut); (4) what labels buy against label-free steps; (5) limitations. Items 1–3 explain the Results slide; items 4–5 set up the conclusion.

### Gaps
- Jerabek et al. is an arXiv preprint (June 2025). I did not find a peer-reviewed version. Its UNSW-NB15 numbers use packet sequences and random splits, so they cannot be set against the project's 93.60%. Only the *concept* transfers.
- I found no peer-reviewed paper that reports a conflicting-label accuracy ceiling for the UNSW-NB15 CSV features on the official split. The project's 93.60% appears to be original, but I cannot rule out an unindexed prior report.
- I found no source that separates covariate shift from label shift on UNSW-NB15. Divekar's "stationarity is maintained" claim covers class proportions only.

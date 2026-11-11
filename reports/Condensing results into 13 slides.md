# Make every fixed page prove one claim

Condense the project by giving each of the nine spoken pages in the template (Problem Statement through Conclusion) **one full-sentence claim backed by one block of evidence**. Then place each finding on the page whose marking criterion it serves:
- **Challenges & Limitations:** the data facts. These are the imbalance, the 93.60% label-twin ceiling, the move of test normals onto attack TTL values, and the TTL shortcut.
- **Proposed Methodology:** the pipeline diagram and one EM equation.
- **Experiments:** the protocol and the metric formulas.
- **Results:** a 4×4 table (baseline, class-balanced HistGB, label-free pipeline, final with 2,000 labels), followed by a strip revealed on a click for TTL evasion, unseen attack types and feature selection.
- **Discussion:** the explanation of why only analyst labels improve the detector, next to the same-split literature.

Everything else goes to backup slides after Thank You, and each backup slide gets its own claim headline. What the panel must still see is:
- detection and false-alarm rate at one threshold;
- 10-class macro-F1 with its own false-alarm rate;
- the simple class-balanced baseline that nearly matches the final binary false-alarm rate;
- an explicit statement that no test labels were used for tuning;
- the plain admission that binary false alarms trail the same-split literature, while 10-class macro-F1 is above the comparators derived from published per-class results.

Rubrics that publish criterion weights give **40-60% of marks to methodology, experiments and results**. Title, Content, References and Thank You earn nothing directly. Together they should take well under a minute. The design evidence is uneven. Assertion-evidence slides and the multimedia principles rest on controlled studies, but no study tests a deck with one slide per section, and the font floors and number budgets are expert consensus. Two figures in the project brief are single-seed values. The three-seed means are **26.7% and 18.8%** false alarms at baseline detection, not 26.9% and 18.9%.

## Methodology, experiments and results earn most of the marks

IIIT Ranchi publishes who marks, not what a slide must contain. Clause 12.4 of the B.Tech Ordinance splits the project grade into **supervisor 40%, written report assessed by the board 20%, and board assessment 40%**. A seminar and a viva are compulsory ([IIIT Ranchi Ordinance](https://iiitranchi.ac.in/docs/syllabi/B.TechOrdinance.pdf)). The 2026-27 calendar sets the minor-project evaluation for 16-17 December 2026 ([calendar](https://iiitranchi.ac.in/docs/updates/N140726124830.pdf)). NIT Jamshedpur's 2025 regulations use the same 40/20/40 wording word for word ([NIT Jamshedpur](https://nitjsr.ac.in/backend/uploads/recents/ordinance/UG_new.pdf)). This suggests the board marks the seminar as a whole, without a published sheet of criteria. The explicit criteria therefore have to come from universities that do publish them. MAKAUT gives:

| Criterion | Marks |
|---|---|
| Problem definition | 10 |
| Literature review | 15 |
| Methodology | 20 |
| Implementation/experimentation | 25 |
| Results and analysis | 15 |
| Report | 10 |
| Viva and presentation | 5 |

Source: [MAKAUT](https://makautexam.net/aicte_details/CourseStructure4/Sample%20Format%20of%20Project%20Report.pdf). VTU's 15-minute final presentation covers "introduction, methodology, results & discussion, conclusion, recommendations, references" ([VTU](https://vtu.ac.in/wp-content/uploads/2025/11/00.-Guidelines-for-Project-work-.pdf)). Across these sheets, the technical sections carry 40-60% of the marks and literature 10-15%. Delivery is a small share.

The descriptors in these rubrics tell each page what to show:
- **Literature Survey.** MAKAUT's top band is "Deep synthesis, identifies gaps, well-organized". Its third band is "Basic review, descriptive" ([MAKAUT](https://makautexam.net/aicte_details/CourseStructure4/Sample%20Format%20of%20Project%20Report.pdf)).
- **Challenges & Limitations.** SREC Warangal scores the "limitations of the existing systems" ([SREC](https://srecwarangal.ac.in/cse/course-cse/Assessment%20Methods%20(Rubric)-Major%20Project.pdf)).
- **Proposed Methodology.** MAKAUT's top band is "Well-structured, replicable, justified, with diagrams". SREC's low band is "Modular approach not adopted".
- **Experiments.** VTU asks for "Measurement Parameters", "Measurement Method" and "Error Sources and Mitigation".
- **Results.** SREC's top band requires "All defined objectives are achieved". Every objective on the Introduction page therefore needs a visible answer on a main page.
- **Discussion.** MAKAUT asks for "implications, limitations, and comparison with literature" ([MAKAUT](https://makautexam.net/aicte_details/CourseStructure4/Sample%20Format%20of%20Project%20Report.pdf)). VTU asks for "agreements, deviations, or improvements over existing work" ([VTU](https://vtu.ac.in/wp-content/uploads/2025/11/00.-Guidelines-for-Project-work-.pdf)).
- **Viva.** MAKAUT's viva sheet gives 30 of 100 marks to understanding of the project and 25 to fundamentals. Its low band is "Unable to justify choices". So every page needs one choice the student can defend from first principles: why XGBoost, why macro-F1, why EM.

The four frame pages (Title, Content, References, Thank You) score nothing, but they can still lose marks. They also conflict with expert advice. The IIT Madras CSE presentation checklist asks for "the full title and the complete author list" and endorses "agenda/outline-slides for transitioning". It also says a standalone "Thank you" slide "has no use" ([IIT Madras checklist](https://www.cse.iitm.ac.in/~krishna/presentation-checklist.pdf)). Zanibbi's defence advice says "Do not use an 'overview' slide" ([Zanibbi](https://www.cs.rit.edu/~rlaz/files/DefenseTalkAdvice.pdf)). The template settles the argument, because both pages must exist. Pass the Content page in about ten seconds. Then give the Thank You page a job: it stays on screen during questions, so it should repeat the three claims.

The IIT Madras checklist also sets "#total slides ≤ #allotted minutes" ([IIT Madras checklist](https://www.cse.iitm.ac.in/~krishna/presentation-checklist.pdf)). The template is really a **nine-page talk with four frame pages**. At about one minute per slide ([Naegle 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009554); [IEEE RFID 2017](https://2017.ieee-rfid.org/oral-paper-presentation-guidelines/)), with extra time for Methodology and Results, it runs 9-12 minutes. IIIT Ranchi's slot length is still unknown.

## One claim and one evidence block per page, revealed in builds

A fixed page per section conflicts with two pieces of advice. Naegle's Rule 6 breaks a multipanel figure into "1 panel per slide" ([Naegle 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009554)). Mayer's segmenting principle also favours splitting material, and it held in 7 of 7 tests with d = 0.67 ([Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)). The way out is to keep one claim per page: everything else on the page is evidence for that claim, and dense pages are revealed in steps (builds) rather than all at once.

Garner and Alley's controlled study shows that this works:
- **Design.** 110 engineering students heard the same narration. One group saw assertion-evidence slides with a sentence headline of at most two lines and a graphic on every slide. These slides averaged **21.2 words** against 41.5 on the conventional slides. On 8 of the 11 slides, parts of the graphic appeared on cue.
- **Outcome.** The assertion-evidence group showed better comprehension, fewer misconceptions and lower perceived load. Ten days later it scored **7.77 against 5.52** out of 10 (d = 0.89) ([Garner & Alley 2013](https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf)).
- **Limit for a results talk.** Immediate recall of facts and statistics did not improve: 3.80 against 4.14, not significant. So the one number the panel should remember must sit in the headline and be said aloud.

Two more of Mayer's principles shape every page:
- **Coherence.** Cutting extraneous material held in **18 of 19 tests (d = 0.86)**. It works best in a talk paced by the speaker. Anything not spoken about should leave the slide.
- **Signalling.** Cues that highlight the key material give d = 0.70, but only "when visual and verbal signals are used sparingly" ([Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)). That means one highlighted cell, bar or row per page.

Capacity sets the budget for each page. Kosslyn et al. plan around **about four units in working memory**, and each unit can itself hold about four items. In their audit of 140 real slideshows, 91% had a list longer than four bullets, 51.4% had table entries too small to read, and 31.4% had a slide holding more than can be read aloud in about a minute ([Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)). Naegle caps a slide at about six elements ([Naegle 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009554)). Kosslyn's rules also say when to use a table: "when specific values are important". Use a bar graph for differences between point values and a line graph for trends. A table larger than the point needs is a violation ([Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)). The working limit that follows is about **16 visible numbers per page, two of them emphasised**, in a table no larger than 4×4. This is an extrapolation from the four-units-of-four idea, not a tested threshold.

Type sizes depend on the slide format, so check the template's slide size before choosing any font. Alley's rules, as reproduced in a Northeastern course guide, are:
- headlines at 28 pt, at most two lines;
- body text at 18-24 pt;
- reference listings at 12-14 pt, not bold;
- lists of two to four items ([Northeastern guide citing Alley](https://course.khoury.northeastern.edu/cs7976f19/Materials/Slide-guidelines.html)).

Kosslyn flags any text that is not "greater than 20 point" ([Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)). PowerPoint's widescreen slide is 13.333 × 7.5 in, and the "On-screen Show (16:9)" format is 10 × 5.625 in ([Microsoft](https://support.microsoft.com/en-us/powerpoint/change-the-size-of-your-powerpoint-slides)). At 1920 px wide, 1 pt is therefore 2.0 px on the first format and about 2.67 px on the second. The same "12 pt" is a third larger on screen in the 10-inch format.

The project's slide charts already meet the floor if they are placed at their native size. The generator draws 26 pt figure text at 100 slide pixels per figure inch, so the text lands at 36 px, or 18 pt on a 13.333-inch slide ([slide_charts.py](../scripts/slide_charts.py)).
- **Half-width charts** can share a page with a table or text. These are the feedback curve, the compact TTL sweep, the selection curve, the class-mix chart (840-1000 px wide) and the confusion matrix (920 px).
- **Full-width charts** fill the whole body (1660 px). These are the recall-gain and zero-day charts, so they belong in backup.

Equations follow the same rule as numbers. Li advises that an audience can remember "(at most) seven distinct pieces of notation", that notation used fewer than three times should be deleted, and that every equation on a slide is "meant to be read by the audience" ([Li 2023](https://sangmino.github.io/Documents/r45.pdf)). Mayer's pre-training principle (10 of 10 tests, d = 0.78) supports naming the concepts before the equation appears ([Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)). So the Methodology page carries one EM equation, with a plain-language gloss next to it.

Finally, keep the template's section name as a small label above each claim headline. The panel can still tick off sections, and the headline still argues. No source tests this pairing. IUST Kashmir allows minor format changes "with the approval of supervisor" ([IUST](https://iust.ac.in/departmentcontent/DOCSE/documents/638683147323080680.pdf)), so confirm with the guide.

## A page-by-page blueprint for the 13-page template

The table gives each page's claim, the evidence it must keep, what moves to backup, and its time. Every project number comes from `results/`. Pipeline numbers are means over split seeds 42-44.

| # | Page | Example claim headline | Must keep on the page | Moves to backup | Time |
|---|---|---|---|---|---|
| 1 | Title | Full title naming dataset and task | Name, roll number, guide and designation, CSE, IIIT Ranchi, PR-4101, December 2026 | — | 0:15 |
| 2 | Content | — | The 11 section names, one line each, not talked through | — | 0:10 |
| 3 | Problem Statement | A detector that catches 98.2% of attacks still flags 26.2% of normal flows | The two numbers, large; what, why and who in at most three lines; scope: official split, flow features, offline | — | 1:00 |
| 4 | Introduction | The official UNSW-NB15 split tests a detector on traffic that has changed | 175,341 training and 82,332 test flows, 42 features, 9 attack types plus Normal; half-width class-mix chart (Worms: 130 training flows); four numbered objectives, each tagged with the page that answers it | Dataset statistics | 0:45 |
| 5 | Literature Survey | No surveyed study measures UNSW-NB15's label ceiling or tests label-shift correction on intrusion traffic | 15 rows × 4 template columns in three bands; split and metric in every Findings cell; four highlighted rows; protocol footnote | Full 21-row table | 1:15 |
| 6 | Challenges & Limitations | Four properties of UNSW-NB15 limit any detector before modelling starts | Four tiles: imbalance; label twins (93.60% ceiling); shift (normals on sttl 62/254: 23.9% of training, 51.8% of test); TTL shortcut (Flood et al. [11]). Each tile names the pipeline stage that answers it | Per-class ceilings | 1:00 |
| 7 | Proposed Methodology | Every test flow is scored by settings fixed without its labels | Block diagram with arrows, including the feature-selection box; one EM equation with a gloss; tools line | Hyperparameters, cross-fit detail | 2:00 |
| 8 | Experiments | Model, thresholds and query rule were chosen on training data only | Split sizes and the 55.1% test attack share; two cross-fitted halves × seeds 42-44; hold-out model choice (macro-F1 0.620 vs 0.607); formulas for detection rate, FAR and macro-F1; experiments E1-E4 | Model-choice table | 1:00 |
| 9 | Results | 2,000 analyst labels cut binary false alarms from 26.2% to 15.5% at 97.3% detection | 4×4 table; second build with tiles for TTL evasion, unseen attack types and feature selection; footnote on ceiling and seeds | Full ladder, per-class results, TTL sweep, per-type zero-day, selection curves | 2:30 |
| 10 | Discussion | Label-free steps only move the threshold; analyst labels improve the detector | Why (31.2% vs 50.5%; EM 61-64% vs 55.1%); AUC and false alarms at matched detection; same-split literature line; one line of limits | Feedback curve, group sensitivity | 1:30 |
| 11 | Conclusion and Future Work | The project separates data limits, testbed artefacts and real gains | Three contributions with one number each; two or three future items tied to the stated limits | — | 0:45 |
| 12 | References | — | Numbered IEEE-style list, 12-14 pt, two columns, dataset entry | Full IEEE entries | 0:05 |
| 13 | Thank You | — | Name, roll number, "Questions?", the three claim lines as a backdrop for questions | Backups follow | 0:00 |

Sources for the numbers in the table: [results.csv](../results/results.csv), [ttl_free.csv](../results/ttl_free.csv), [class_counts.csv](../results/class_counts.csv), [ceiling.csv](../results/ceiling.csv), [ttl_shift.csv](../results/ttl_shift.csv), [model_choice.csv](../results/model_choice.csv), [ladder_seeds.csv](../results/ladder_seeds.csv), [diagnosis.csv](../results/diagnosis.csv) and [em_estimates.csv](../results/em_estimates.csv).

The page times total about **12 minutes 15 seconds**. That fits a 14- or 15-minute slot if the rehearsed talk uses about 85-90% of it. For a 10-minute slot, cut to about nine minutes:
- Literature, Challenges, Experiments and Problem Statement to 0:45 each;
- Introduction and Conclusion to 0:30 each;
- Methodology to 1:20, Results to 1:50 and Discussion to 1:15.

The Challenges page is the key to the condensation. The template puts it before the method, so it should hold properties of the *data and the field*, not the project's own limits. Panels penalise "confusing own-project limits with field challenges" (an inference drawn from the SREC and MAKAUT descriptors above). The project's diagnostic findings are largely measurements of the dataset that need no model:
- **Imbalance.** Worms has 130 of 175,341 training flows ([class_counts.csv](../results/class_counts.csv)).
- **Label twins.** Identical flows carrying different labels cap 10-class accuracy at **93.60%** and macro-F1 at **0.785-0.788**. 91.4% of Analysis and 90.2% of Backdoor test flows have such a twin ([ceiling.csv](../results/ceiling.csv)).
- **Shift.** Normal flows on sttl 62/254 make up **23.9%** of training normals but **51.8%** of test normals. Those two values carry 99.8% of test attacks ([ttl_shift.csv](../results/ttl_shift.csv)).
- **TTL shortcut.** Flood et al. found that "the Protocol and TTL features overlap minimally between the benign and malicious classes" and separate them with 98% accuracy ([Flood et al.](https://distrinet.cs.kuleuven.be/news/bad_smells_euros_p_template-4.pdf)).

Putting these four facts on page 6 frees the Results page for outcomes. Labelling each tile with the stage that answers it gives the panel a thread into the Methodology page:
- imbalance → macro-F1 as the headline metric, plus the class-bias step;
- shift → EM per tree-leaf group, plus analyst feedback;
- shortcut → the 39-feature model without TTL;
- ceiling → a yardstick for every 10-class number.

The Introduction's objectives must match the main pages one to one. A deck that answered its feature-selection and unseen-attack objectives only in backup would fail the SREC "all objectives achieved" test. Four objectives are enough, each tagged with the page that answers it:

| Objective | Answered on |
|---|---|
| O1: select features and build binary and 10-class detectors on the official split | Experiments and Results |
| O2: explain where false alarms come from and what caps accuracy | Challenges and Discussion |
| O3: cut false alarms under shift, first without labels and then with a small analyst budget | Results and Discussion |
| O4: test robustness to TTL rewriting and to attack types never seen in training | Results, second build |

The existing 23-slide content file ([ppt-content.md](../docs/ppt-content.md)) maps onto the template as follows:

| Current slide(s) | Template destination |
|---|---|
| 1 (Title) | Page 1 |
| 2 (Problem) | Page 3 |
| 3-4 (Research questions, Dataset) | Page 4 |
| 5-6 (Literature, Gap) | Page 5 |
| 7 (Methodology) | Page 7 |
| 8 (Experimental setup) | Page 8 |
| 9-11 (Ceiling and false-alarm diagnosis) | Pages 6 and 10, details to backup |
| 12-18 (TTL, baselines, feature selection, improvement, rare classes, never-seen attacks) | Results table and strip, details to backup |
| 19 (Bootstrap) | Backup |
| 20-21 (Conclusion, Limitations) | Pages 10 and 11 |
| 22-23 (References, Thank you) | Pages 12 and 13 |

## Results and Discussion must put the weak number beside the strong one

The security-ML literature agrees on the minimum metric set. Arp et al. warn that "it is typically insufficient to report just a single performance value, such as the accuracy" ([Arp et al.](https://arxiv.org/pdf/2010.09470)). Apruzzese, Laskov and Schneider recommend computing at least two classification metrics, true-positive and false-positive rates, "which is trivial to accomplish" ([Apruzzese et al. SoK](https://arxiv.org/pdf/2305.00550)). Engelen et al. note that aggregate scores on an imbalanced dataset "obscure effectiveness" for individual attack classes ([Engelen et al.](https://lirias.kuleuven.be/retrieve/713070)).

Accuracy has an unusual floor on this test file. **55.1% of its 82,332 flows are attacks**, so labelling every flow "attack" already scores 55.1% accuracy, at a 100% false-alarm rate ([class_counts.csv](../results/class_counts.csv)). The Results page therefore shows detection and false alarms at the same threshold, plus 10-class macro-F1 with its own false-alarm rate. Accuracy is relegated to backup.

| Detector, official test file | Binary detection | Binary false alarms | 10-class macro-F1 | 10-class false alarms |
|---|---|---|---|---|
| XGBoost baseline | 98.2% | 26.2% | 0.505 | 24.3% |
| Class-balanced HistGB | 96.8% | 15.7% | 0.502 | 40.4% |
| Label-free pipeline | 96.1% | 16.0% | 0.547 | 19.1% |
| + 2,000 analyst labels | 97.3% | **15.5%** | **0.577** | 19.7% |

The two baseline rows are single deterministic runs ([results.csv](../results/results.csv)). The pipeline rows are means over split seeds 42-44 and two cross-fitted halves. The final 10-class macro-F1 ranges from 0.575 to 0.579 and its false-alarm rate from 17.2% to 22.4% ([ladder_seeds.csv](../results/ladder_seeds.csv)).

The class-balanced HistGB row is the one most decks would leave out, and it is the one this deck most needs. On binary false alarms alone it nearly matches the final pipeline (15.7% against 15.5%). A panel member who finds that in backup will assume it was hidden. Shown on the slide, it lets the presenter make the real argument in one sentence: the gain is in the 10-class task, where the pipeline reaches 0.577 macro-F1 at 19.7% false alarms against 0.502 at 40.4%. Arp et al. name "Inappropriate Baseline" as a pitfall ([Arp et al.](https://arxiv.org/pdf/2010.09470)), and this row answers it.

The second build adds three tiles, one per robustness objective:
- **TTL rewrite.** Rewriting attack sttl to 31 drops XGBoost detection from **98.2% to 0.23%**. The 39-feature model without TTL keeps **97.9%** before and after ([evasion.csv](../results/evasion.csv)).
- **Unseen attack types.** In a leave-one-attack-out test with HistGB, **8 of 9** held-out types are detected at 90% or more, with false alarms up to 26.4%. Fuzzers reaches only 41.3% ([zero_day.csv](../results/zero_day.csv)).
- **Feature selection.** Ten mutual-information features give 10-class macro-F1 of 0.432 against 0.438 with all 42 under the same ranker. In the binary task they raise false alarms from 26.6% to 29.3% ([results.csv](../results/results.csv)).

A footnote on the page carries the ceiling (93.60% accuracy, 0.785-0.788 macro-F1). That way, 0.577 reads as progress toward a measured limit, not toward 1.0.

The Discussion page carries the "why" in three blocks, each revealed in turn.

**Block 1: why label-free correction cannot fix the false alarms.** The same model flags **31.2%** of normals on attack TTLs out-of-fold in training, but **50.5%** on test ([diagnosis.csv](../results/diagnosis.csv)). The normal traffic itself changed, not only the class mix. EM assumes only the mix changed, so it estimates a **61-64%** attack share against the true 55.1% ([em_estimates.csv](../results/em_estimates.csv)).

**Block 2: the matched-detection evidence.** This is the comparison that proves the headline:

| Variant | AUC | False alarms at 98.2% detection |
|---|---|---|
| Baseline | 0.983 | 26.2% |
| Label-free steps | 0.982 | 26.7% |
| Analyst labels alone | 0.987 | 18.8% |
| Random labels, same budget (seed 42 only) | 0.985 | 24.6% |

Sources: [ladder_seeds.csv](../results/ladder_seeds.csv), [improvement.csv](../results/improvement.csv). AUC does not move under the label-free steps, so they slide along the existing ROC curve. Labels chosen by the margin rule change the curve, and random labels at the same budget do much less.

**Block 3: one line against the same-split literature, written so it cannot be read as an excuse.**
- **Where the project trails.** Zoghi and Serpen report 98.26% detection at **2.76%** false alarms on the official split. This comes after a post-hoc step in the test phase, and the false alarms are 1,022 of 37,000 normal flows ([Zoghi & Serpen](https://arxiv.org/pdf/2205.06177)). Disha and Waheed report a false-positive rate of 9.14% with 20 selected features ([Disha & Waheed](https://cybersecurity.springeropen.com/counter/pdf/10.1186/s42400-021-00103-8)).
- **Where the project leads.** On 10 classes, Divekar et al.'s per-class F1 on the official files implies a Random Forest macro-F1 near 0.47. This figure was derived by the project; it is not a published number ([Divekar et al.](https://arxiv.org/abs/1811.05372)).
- **Suggested wording:** "Our 10-class macro-F1 is higher; our binary false-alarm rate is not."
- **Not comparable.** Talukder et al.'s 99.95% follows random oversampling before the cross-validation split ([Talukder et al.](https://arxiv.org/abs/2401.12262)). It goes in a shaded "not comparable" note, not in the comparison.

The limits line names four bounds:
- **One testbed.** Arp et al. found lab-only evaluation in 47% of reviewed papers ([Arp et al.](https://arxiv.org/pdf/2010.09470)).
- **Simulated analysts.** The analyst labels are simulated from the dataset's own labels.
- **Transductive adaptation.** EM and the class bias read unlabelled test-half flows.
- **Base rate.** The test file is attack-majority, while Jerabek et al. note that real environments "typically have ratio << 1%" ([Jerabek et al.](https://arxiv.org/pdf/2506.08655)).

Avoid "outperforms the state of the art", "competitive with 99% methods" and "near-perfect". The critiques cited here question protocols, not people. Arp et al. write that their aim "is not to blame researchers" ([Arp et al.](https://arxiv.org/pdf/2010.09470)).

The Experiments page should state the countermeasures to these pitfalls in a few short lines, because examiners check exactly these. Arp et al. found that only **22% of pitfall instances** were discussed in the papers they reviewed ([Arp et al.](https://arxiv.org/pdf/2010.09470)), so even short lines set the deck apart. Three lines are enough:
- "Model, thresholds and query rule chosen on training data; each test half adapted from the other half's unlabelled flows."
- "Detection and false alarms at one threshold; macro-F1 for 10 classes; test file 55.1% attacks."
- "Means over 3 split seeds × 2 halves; twins kept in test."

The last line rests on Arp et al.'s rule that "instances with uncertain labels must not be removed from the test data" ([Arp et al.](https://arxiv.org/pdf/2010.09470)). Do not describe the design as the SoK's "3x3 repetitions" ([Apruzzese et al. SoK](https://arxiv.org/pdf/2305.00550)). The project varies the test partition only.

Several figures need one consistent form before any of them reaches a slide. A number that disagrees with itself is the fastest route to a "doubtful content" mark.

| Figure in the brief or earlier drafts | What `results/` shows | Use on slides |
|---|---|---|
| 26.9% false alarms at baseline detection, label-free | Seed 42 only; three-seed mean 26.7% (26.7-26.9) | 26.7% |
| 18.9% false alarms at baseline detection with labels | Labels-only row, seed 42; mean 18.8% (18.8-18.9) | 18.8%, labelled "labels alone" |
| AUC 0.987 | Labels-only mean 0.9869. Full final pipeline: 0.9865, with 20.3% false alarms at matched detection | Quote the labels-only row; do not round the final AUC |
| Random-label control 24.6% | Seed 42 only | Footnote "seed 42" |
| No-TTL final pipeline: 14.3% at 96.9%, macro-F1 0.564 | Seed 42 only | Backup, with footnote |
| "10 features ≈ 42" | 0.432 vs 0.438 with the same ranker; other 42-feature runs give 0.436-0.452 | Name the comparison used |

Sources: [ladder_seeds.csv](../results/ladder_seeds.csv), [improvement.csv](../results/improvement.csv), [results.csv](../results/results.csv).

## Literature and References survive as 14-point maps; backups hold the rest

No source endorses a readable 15-row table on one slide. Kosslyn et al. flag "complex tables", tables that show more than the point needs, and entries too small to read, the last in 51.4% of slideshows ([Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)). The layout arithmetic decides the font, assuming about 400 pt of body height on a 13.333-inch slide:
- **At 14 pt,** a row with padding is about 23 pt high, so a header plus 15 rows fits.
- **At 18 pt,** 16 rows overflow.
- **Line length.** At 14 pt each row holds roughly **120 characters across all four template columns**, so every cell must stay at about four to seven words on one line.

The page should therefore work as a map of the field rather than a reading exercise:
- cells at 14 pt, not bold;
- rows grouped into three bands;
- four highlighted rows that are the only ones spoken;
- the gap stated in the headline.

That last point matches MAKAUT's top band for literature, "Deep synthesis, identifies gaps" ([MAKAUT](https://makautexam.net/aicte_details/CourseStructure4/Sample%20Format%20of%20Project%20Report.pdf)). Each Findings cell names its split and metric, so the panel can see which numbers are comparable. The 15 rows below come from 21 references already checked against Crossref or official proceedings, and their findings were matched in each paper's text. Highlight [5], [7], [11] and [18].

| Study | Key Focus | Tools/Techniques | Findings |
|---|---|---|---|
| *UNSW-NB15 detection and feature selection* | | | |
| [1] [Moustafa 2015](https://doi.org/10.1109/MilCIS.2015.7348942) | Benchmark dataset | IXIA traffic; Argus, Bro-IDS | 2.54 M records, 49 features, 9 attack types |
| [3] [Divekar 2018](https://doi.org/10.1109/CCCS.2018.8586840) | Per-class benchmark | Classic ML, SMOTE | Official split: RF F1 Analysis 0%, Backdoor 7% |
| [4] [Kasongo 2020](https://doi.org/10.1186/s40537-020-00379-6) | XGBoost feature selection | XGB importance, 19 of 42; DT | DT binary 90.85% (reported) |
| [5] [Disha 2022](https://doi.org/10.1186/s42400-021-00103-8) | Embedded feature selection | GIWRF, 20 features; DT | Official split: FPR 16.84% → 9.14% |
| [6] [Yin 2023](https://doi.org/10.1186/s40537-023-00694-8) | Filter-wrapper selection | IG + RF, RFE; MLP | 42 → 23 features; 84.24%, half test file |
| [7] [Zoghi 2024](https://doi.org/10.1002/cpe.8242) | Overlap and imbalance | Bagging, XGBoost; thresholds | Detection 98.26%, FAR 2.76% (post-hoc) |
| *Why published scores mislead* | | | |
| [8] [Sarhan 2022](https://doi.org/10.1007/s11036-021-01843-0) | Standard NetFlow features | 43 features; ET; TTL dropped | 70/30 re-split: Worms detection 5.26% |
| [9] [Talukder 2024](https://doi.org/10.1186/s40537-024-00886-w) | Imbalanced big data | Oversampling, PCA; ET | 99.95%, oversampled before split |
| [10] [Layeghy 2023](https://doi.org/10.1016/j.compeleceng.2023.108692) | Cross-dataset shift | ET, RF, LSTM; SHAP | Trained elsewhere: F1 at most 9.63% |
| [11] [Flood 2024](https://doi.org/10.1109/EuroSP60621.2024.00042) | Dataset design flaws | Audit of 7 datasets | TTL + protocol alone: 98% accuracy |
| [12] [Arp 2022](https://www.usenix.org/conference/usenixsecurity22/presentation/arp) | ML-in-security pitfalls | Review of 30 papers | Every paper has 3 or more pitfalls |
| [14] [Apruzzese 2023](https://doi.org/10.1109/EuroSP57164.2023.00042) | Deployment-aware assessment | 46-paper review | High F1 can hide high false alarms |
| *Methods the pipeline uses* | | | |
| [15] [Chen 2016](https://doi.org/10.1145/2939672.2939785) | Gradient tree boosting | XGBoost | 17 of 29 Kaggle 2015 winners |
| [16] [Saerens 2002](https://doi.org/10.1162/089976602753284446) | New priors, no refit | EM on posteriors | Adjusted outputs raise accuracy |
| [18] [Alexandari 2020](https://proceedings.mlr.press/v119/alexandari20a.html) | Calibrated label shift | BCTS + EM | CIFAR10 weight error 0.01049 → 0.00037 |

The footnote under the table should read: "Yin evaluates on half the test file; Sarhan and Talukder re-split; project results are means over three random test-half splits." That single line answers the likely first question, why the literature's numbers are higher. Keep the novelty claim narrow: the project "applies calibrated EM and margin-based analyst queries to UNSW-NB15's official-split shift, and measures the label-conflict ceiling". Do not claim "first". The survey ran no full keyword sweep of 2025 papers, and the label-shift papers it cites were tested on images, not on intrusion traffic ([Alexandari et al.](https://proceedings.mlr.press/v119/alexandari20a.html)).

The References page faces the same arithmetic. In two columns at 12 pt, roughly 15-18 one-line entries fit in each column. Full IEEE entries do not fit on one line in a half-width column. The IEEE guide asks for every author up to six, and "et al." only beyond six ([IEEE Reference Guide](https://journals.ieeeauthorcenter.ieee.org/wp-content/uploads/sites/7/IEEE_Reference_Guide.pdf)). The workable compromise is:
- one shortened numbered line per reference on the slide, covering the 15 table rows, Settles [19] and Nogueira [20] cited on the Methodology page, and a UNSW-NB15 dataset entry;
- the full IEEE list in the report and on a backup page.

The guide should confirm the shortened form. On every content page, put an author name with "[n]" next to the claim it supports, for example "Flood et al. [11]". This keeps citations consistent and follows Naegle's rule to credit a source "at the time you make it" ([Naegle 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009554)).

Backups absorb everything the nine pages dropped, and they cost no talk time. Zanibbi advises moving unpresented results "behind your final presentation slide" ([Zanibbi](https://www.cs.rit.edu/~rlaz/files/DefenseTalkAdvice.pdf)). Naegle wants such slides to make sense without narration ([Naegle 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009554)). Each backup therefore gets its own claim headline and answers one predictable question:

| Predictable question | Backup content | Source |
|---|---|---|
| Which step contributes most? | The full 10-row ladder | [ladder_seeds.csv](../results/ladder_seeds.csv) |
| Why did Analysis get worse? | Confusion matrix and per-class ceilings (Analysis 0.262, Backdoor 0.271 F1). Analysis recall falls from 11.4% to 4.7% under the final pipeline (seed 42) | [confusion_multiclass.csv](../results/confusion_multiclass.csv), [recall_gain_multiclass.csv](../results/recall_gain_multiclass.csv) |
| Is TTL a shortcut? | The TTL sweep, plus a TTL-only HistGB baseline that flags 51.8% of normals at 99.9% detection | [results.csv](../results/results.csv) |
| Do you detect zero-days? | Per-type zero-day result: 7 of 9 without TTL | [zero_day.csv](../results/zero_day.csv) |
| Why feature selection? | Selection curves and Nogueira stability of 0.86-1.00 | [ranking_stability.csv](../results/ranking_stability.csv) |
| Why XGBoost? | Model choice on a training hold-out | [model_choice.csv](../results/model_choice.csv) |
| Where do the labels come from? | Feedback curve with the random-label control | [improvement.csv](../results/improvement.csv) |
| Did test data leak? | Cross-fitting diagram | — |
| Why 8 groups? | Two groups score better on test (13.8% against 17.7% false alarms, seed 42), but choosing by test would be tuning | [group_sensitivity.csv](../results/group_sensitivity.csv) |
| Is the gain significant? | Family-corrected bootstrap intervals, seed 42: binary false alarms −10.4 points [−10.9, −9.9]; 10-class macro-F1 +0.073 [0.055, 0.093] | [bootstrap.csv](../results/bootstrap.csv) |
| Why does your tree differ from Disha's? | Disha's 42-feature tree reports 16.84% false positives; the project's tree shows 25.28%. The gap has not been reproduced, and the slide should say so | [results.csv](../results/results.csv) |

If the department enforces exactly 13 pages, keep these backups in a separate appendix file.

## Conclusion

The fixed template changes the condensing problem. The question is no longer which findings to drop but which page each finding belongs on. The Challenges page is the slot most decks waste. Here it can hold the project's diagnostic findings as measured facts about the data, which leaves the Results page free for one table and lets Discussion argue instead of list. The riskiest page is Results, because the simple class-balanced baseline sits within 0.2 points of the final binary false-alarm rate. The fix is to put that row on the slide yourself and win on the 10-class columns.

Two answers that the web cannot give will change the layout more than any further reading. One is the slot length, which decides whether the nine spoken pages run at 1:00 or 1:20 each. The other is the template's slide size, which decides whether 14 pt literature cells project as 28 px or 37 px. The project report carries 20% of the grade and needs the same reconciled numbers. Ask the guide both questions, then rehearse the Results and Discussion pages against the backup table above as a mock viva.

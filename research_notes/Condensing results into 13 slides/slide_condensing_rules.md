# Condensing a results-heavy ML talk into 13 slides (one slide per section)

Scope: evidence-based rules for fitting dense quantitative content onto one slide per section (Problem, Introduction, Literature, Challenges, Method, Experiments, Results, Discussion, Conclusion, References) in a fixed university template, for a 10-15 minute student talk plus viva.

Source-quality note: the strongest evidence is (a) Garner & Alley's controlled study of assertion-evidence slides (IJEE 2013, read in full), (b) Mayer's 2023 summary of multimedia-learning meta-analyses (read in full), and (c) Kosslyn et al.'s 2012 audit of 140 real slideshows against psychology-based rules (read in full). Most font-size and timing numbers come from university accessibility pages, conference speaker guides and practitioner guides. They are consensus guidance, not experiments. Items marked "(search summary)" were seen only as search-result text, not as a fetched page.

## 1. What does slide-design research say about one message per slide and dense results slides?

### Takeaway
Give every slide one sentence-headline that states its claim, and support it with visual evidence, not bullets. In a controlled study this design improved deep comprehension, lowered perceived load and improved 10-day recall. It did not improve immediate recall of isolated facts and statistics. So the one number you want remembered must be in the headline and said aloud. Cutting extraneous material is the best-supported multimedia principle (18 of 19 tests, d = 0.86).

### Cited Findings
**Assertion-evidence (Alley, Garner)**
- Garner & Alley (IJEE vol. 29, no. 6, pp. 1564-1579, 2013) compared 110 engineering students: 59 saw assertion-evidence (AE) slides and 51 saw common-practice slides. Both groups heard the same 1,000-word narration about how MRI works. The AE group showed "superior comprehension and fewer misconceptions" and "lower perceived cognitive load", and recalled more at the delayed post-test — [Garner & Alley 2013, IJEE](https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf)
- Design used in that study: 11 AE slides with "no more than two lines for the sentence assertion headlines", a relevant graphic on every slide, and "as few words as possible" in the body. AE slides had a mean of 21.2 words per slide. Common-practice slides had 41.5. On 8 slides, parts of a graphic appeared on cue as the narration reached them — [Garner & Alley 2013](https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf)
- Timing in that study: the talk lasted 8 minutes for 11 slides (about 44 s per slide). The narration averaged 141 spoken words per minute — [Garner & Alley 2013](https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf)
- Effect sizes:
  - Inference and simulation questions: F(1,110) = 11.25, p < 0.01, partial eta-squared = 0.09.
  - Delayed (10-day) test: AE mean 7.77 vs common-practice mean 5.52 out of 10, t(93) = 4.34, p < 0.001, Cohen's d = 0.89.
  - Source: [Garner & Alley 2013](https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf)
- Important limit for a results talk: on immediate "recall of facts and statistics" (5 items), the common-practice group scored 4.14 and the AE group 3.80. The difference was not significant. The authors write that AE students were "no less likely to recall factual, statistical or explicitly presented" information — [Garner & Alley 2013](https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf). The earlier 2011 ASEE conference version reported that common-practice viewers were more likely to recall simple statistics immediately — [ASEE 2011 paper (search summary)](https://peer.asee.org/17510)
- Penn State's research page lists the study series. A 2013 ASEE paper (Aippersbach, Alley & Garner) found that student *presenters* who built AE slides understood their own content better than those who used topic-subtopic slides — [Penn State, Scientific Presentations research](https://writing.engr.psu.edu/research.html)
- Alley's slide rules, as reproduced in a Northeastern course guide (citing Alley 2013):
  - 28 pt headline, at most two lines.
  - 18-24 pt body text.
  - 12-14 pt, not bold, for reference listings.
  - Lists of "two, three, or four items".
  - The audience should read "no more than 20 words per minute".
  - At least half an inch of white space below the headline.
  - Source: [Northeastern CS7976 slide guidelines](https://course.khoury.northeastern.edu/cs7976f19/Materials/Slide-guidelines.html)

**Mayer's multimedia principles (meta-analytic medians, Mayer 2023 chapter, APA Division 2 / STP)**
- Multimedia principle (words plus graphics beat words alone): median d = 1.35 — [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Coherence (exclude extraneous material): 18 of 19 tests, d = 0.86. The effect is strongest when the lesson is system-paced, which a live talk is, and when the extraneous material is interesting rather than neutral (so-called "seductive details") — [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf). An older 2012 Cambridge Handbook chapter reported 10 of 11 tests with d = 1.32, so the published figures differ by edition — [Cambridge Handbook chapter (search summary)](https://www.cambridge.org/core/books/abs/cambridge-handbook-of-multimedia-learning/principles-for-reducing-extraneous-processing-in-multimedia-learning-coherence-signaling-redundancy-spatial-contiguity-and-temporal-contiguity-principles/C98AB3A6CE760DD63C048936EA0B3B44)
- Signaling (cues that highlight the essential material and its organisation): 26 of 28 tests, d = 0.70; visual signals such as arrows or spotlighting: 11 of 12 tests, d = 0.71. It works best for complex material and "when visual and verbal signals are used sparingly" — [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Redundancy (do not add on-screen text that repeats narrated graphics): 8 of 12 tests, d = 0.10 only. The effect shrinks or reverses when on-screen text is short or reworded, when the talk is slow, or when the words are in the learner's second language — [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Spatial contiguity (put labels next to what they describe, not in a separate caption): 9 of 9 tests, d = 0.82 — [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Segmenting (present in segments rather than as one continuous unit): 7 of 7 tests, d = 0.67, with stronger effects for complex material and fast-paced lessons — [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Pre-training (teach the names and characteristics of key concepts first): 10 of 10 tests, d = 0.78; it may not help high-prior-knowledge learners — [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Mayer treats d > 0.40 as educationally important, following Hattie — [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)

**Cognitive load in real slide decks (Kosslyn et al. 2012)**
- In 140 real slideshows (research, education, government and business), "not a single slideshow" was flawless. Limited-capacity and discriminability rules were broken in every slideshow under the strict criterion — [Kosslyn et al. 2012, Frontiers in Psychology 3:230](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)
- Common violations (strict criterion; Study 1 counted a whole slideshow as violating if one slide did):

  | Violation | Slideshows |
  |---|---|
  | More than four bullets in one list | 91% |
  | Bullet sentence longer than two lines | 91% |
  | Slide holds more than can be read aloud in about 1 min | 31.4% |
  | Table entries too small to read easily | 51.4% |
  | Viewers expected to read a complex table | 18.6% |
  | Table shows more than needed to make the point | 13.6% |

  Source: [Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)

**Practitioner consensus**
- Naegle, "Ten simple rules for effective presentation slides" (PLOS Comput Biol 2021):
  - Rule 1: "one central objective" per slide.
  - Rule 3: make the heading the message, not a label such as "Results".
  - Rule 4: include only points you will discuss.
  - Rule 6: a manuscript's multipanel figure "should often be broken into 1 panel per slide".
  - Rule 8: the takeaway must be clear to a distracted viewer.
  - Source: [Naegle 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009554)

### Inferences
- A one-slide-per-section deck clashes with Naegle's "one panel per slide" and Mayer's segmenting principle. The fix is one claim per slide: put the section's single message in the headline, and let everything else on the slide be evidence for that claim. Where a slide must hold several pieces, use builds (reveal parts as you talk), as Garner & Alley did on 8 of 11 slides. This is the only way to segment without adding slides.
- For the Results slide, AE alone does not make numbers stick (no gain on immediate recall of statistics). So state the key comparison as numbers in the headline sentence, and say it aloud.
  - Illustration only (numbers from the project CLAUDE.md, to be checked against results/): "Analyst labels cut binary false alarms from 26.2% to 15.5% while detection stays at 97.3%".
- Signaling should be used sparingly: one highlighted cell, bar or row per slide, in one accent colour.
- Checkable rules derived from this question:
  - (R1) Each of the 10 section slides has a full-sentence headline of at most 2 lines.
  - (R2) No section slide is text-only. Literature and References are the exceptions, and the Literature table counts as visual evidence.
  - (R3) Body text on content slides is about 20-25 words (AE study mean: 21.2).
  - (R4) At most one visual highlight per slide.
  - (R5) Anything not spoken about is cut or moved to backup (coherence principle).

### Gaps
- No study tested assertion-evidence on dense ML results slides or one-slide-per-section decks specifically. The Garner/Alley evidence uses an MRI explainer with novice students.
- Garner & Alley's sample was 110 students in one session at one university, so generality is limited.

## 2. How many numbers or data points can an audience take in from one slide? Table or chart for headline results?

### Takeaway
Plan around about 4 chunks in working memory. Hierarchy can stretch this to about 4 groups of up to 4 items each. Keep about 6 or fewer visual elements per slide. Use a small table when the audience needs exact values (a few headline metrics compared across 2-4 methods). Use a chart when the message is a pattern, trend, ranking or exception, or when there are more than a handful of values.

### Cited Findings
- Kosslyn et al.'s "limited capacity" principle: "We can hold in working memory only about four such units" (citing Cowan 2001). Each unit can itself hold about four units, so hierarchical grouping raises the total. They flag "more than four perceptual units ... in one panel of a graphic" (16.4% of slideshows) and lists with more than four items (91%) — [Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)
- Naegle advises to "keep the total number of elements on the slide to 6 or less" (attributed to David Phillips) — [Naegle 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009554)
- Alley: lists of 2-4 items; audience reads at most 20 words per minute — [Northeastern slide guidelines citing Alley 2013](https://course.khoury.northeastern.edu/cs7976f19/Materials/Slide-guidelines.html)
- Kosslyn's table and graph rules (each rule's violation rate in 140 slideshows):

  | Rule | Violation rate |
  |---|---|
  | Present a table "when specific values are important" | 0.7% |
  | Use a bar graph "to illustrate differences between specific point values" | 1.4% |
  | Use a line graph for trends or a continuous x-axis | 9.3% |
  | Do not show a table with more than the point needs | 13.6% |
  | Do not expect viewers to read a complex table | 18.6% |
  | Table entries large enough to read | 51.4% |
  | Grid lines in tables larger than 2 x 2 | 15.0% |

  Source: [Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)
- Stephen Few's rule: tables work best when used "to look up individual values" and when "the values must be expressed precisely". Graphs are better for showing "meaningful trends, patterns, and exceptions". Large tables make "individual comparisons ... harder". Few gives no numeric cut-off — [Few material, Georgia Tech course notes (search summary)](https://www.cc.gatech.edu/~stasko/4460/14/Notes/few-lect-public.pdf); [Few, IBM/Cognos white paper (search summary)](https://public.dhe.ibm.com/software/data/sw-library/cognos/pdfs/whitepapers/wp_visual_communications_core_design_principles.pdf)
- Schwabish, "Ten Guidelines for Better Tables" (J. Benefit-Cost Analysis 11(2):151-178, 2020): tables suit cases needing exact values. They are not the best way to show a lot of data compactly, but a well-designed table helps readers find specific numbers and spot outliers — [Schwabish 2020, Cambridge Core (search summary)](https://www.cambridge.org/core/journals/journal-of-benefit-cost-analysis/article/abs/ten-guidelines-for-better-tables/74C6FD9FEB12038A52A95B9FBCA05A12)
- Garner & Alley: a talk built around graphics did not lower immediate recall of statistics, but it did not raise it either — [Garner & Alley 2013](https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf)
- Shengwu Li (Harvard economics, 2023): "Less than half of what you plan to say should be on the slides". Slides are for material "better conveyed visually than verbally (graphs, tables ...)" or "must be stated exactly" — [Li 2023, How to give an economic theory talk](https://sangmino.github.io/Documents/r45.pdf)

### Inferences
- Results-slide budget: one headline sentence carrying 1-2 key numbers, plus one evidence block. Pick one of:
  - a small table of at most 3-4 rows (methods or stages) by at most 3-4 columns (metrics), so 9-16 cells, grouped into about 4 rows that are read as units;
  - one chart with at most 4 series or bars groups.
  This matches Kosslyn's "4 units of 4" hierarchy. It is an extrapolation, not a tested threshold.
- Table vs chart decision:
  - Use a table for headline metrics where exact values matter and the comparison is across a few methods. Example: accuracy, macro-F1 and false-alarm rate for baseline, label-free and with-labels methods. Bold the winning cell.
  - Use a chart for many classes (e.g., per-class F1 over 10 classes), sweeps (e.g., detection versus TTL value, with 8 levels), trade-off curves (ROC, detection versus false alarms) or distributions.
  - A 10 x 10 confusion matrix is a "complex table". Show it as a heatmap, highlight only the 2-3 confused cells, or move it to backup.
- Checkable rules:
  - (R6) At most 6 visual elements per slide (headline, chart or table, at most 2 callouts, footnote).
  - (R7) At most about 16 numbers visible on the Results slide, with at most 2 numbers emphasised.
  - (R8) Any table larger than 4 x 4 on a main slide is converted to a chart or moved to backup.
  - (R9) Bar charts for point comparisons; line charts only for ordered or continuous x-axes.
  - (R10) Every number on the slide is spoken or deleted (coherence principle).

### Gaps
- No source gives an experimentally derived maximum count of numbers per slide. The "4" comes from working-memory research (Cowan 2001, via Kosslyn) and the "6 elements" from a practitioner (Phillips, via Naegle).
- Few's book *Show Me the Numbers* and Gelman et al.'s "turning tables into graphs" were not fetched. No numeric table-versus-graph boundary was found.

## 3. Minimum readable font sizes for projected slides (pt and px at 1920x1080), including dense tables and reference lists

### Takeaway
The minimums are as follows, with the 1920-pixel-wide equivalents given in the conversion below:
- Headline: 28 pt (Alley); accessibility guides ask 32-36 pt.
- Body: 18-24 pt (24 pt is the most common accessibility minimum; Kosslyn uses "greater than 20 pt").
- Tables and chart labels: the same as body text where possible.
- Reference listings: Alley permits 12-14 pt, not bold. No source endorses 10 pt.

Points are relative to slide size. On PowerPoint's 13.333 x 7.5 in widescreen slide rendered at 1920 px wide, 1 pt = 2 px.

### Cited Findings
- Microsoft: PowerPoint's default Widescreen (16:9) slide is 13.333 x 7.5 in. "On-screen Show (16:9)" is 10 x 5.625 in. The two look the same in Normal view because PowerPoint adjusts zoom — [Microsoft Support](https://support.microsoft.com/en-us/powerpoint/change-the-size-of-your-powerpoint-slides)
- Alley (via Northeastern): 28 pt headline; 18-24 pt body; 12-14 pt non-bold for reference listings — [Northeastern slide guidelines](https://course.khoury.northeastern.edu/cs7976f19/Materials/Slide-guidelines.html). The Penn State AE checklist gives the same sizes and a bold sans-serif such as Calibri — [AE checklist (search summary)](https://mycourses.aalto.fi/pluginfile.php/1938299/mod_page/content/15/AE-checklist.pdf)
- Kosslyn et al. flag words that are not "greater than 20 point" as a legibility violation (66.4% of slideshows) and "entries in a table ... too small to be read easily" (51.4%) — [Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)
- University accessibility guides (all seen as search summaries):
  - Indiana University: at least 24 pt, possibly more in a large auditorium — [IU](https://accessibility.iu.edu/creating-content/documents/powerpoint/index.html)
  - University of Washington: at least 24 pt sans-serif — [UW](https://doit.uw.edu/knowledge-base/how-can-you-make-your-presentation-accessible/)
  - Newcastle University: 24 pt is a "good minimum" — [Newcastle](https://services.ncl.ac.uk/itservice/help-services/accessibility-advice/designingaccessiblecontent/guidance/fontsize)
  - Texas A&M: 32 pt minimum for headings and line spacing of 1.5x — [TAMU](https://accessibility.tamu.edu/how-to/presentations/index.html)
  - UC Merced: 36 pt headings — [UC Merced](https://accessibility.ucmerced.edu/node/321)
  - Deque: at least 18 pt, with 20 or 24 pt better — [Deque](https://audit.deque.com/?p=28802)
- Conference speaker guides:
  - IEEE RFID 2017: "typically 18-20 point fonts should be used" — [IEEE RFID 2017](https://2017.ieee-rfid.org/oral-paper-presentation-guidelines/)
  - Other IEEE-affiliated guides range from at least 20 pt to at least 24 pt for regular rooms — [IEEE conference guides (search summary)](https://ist2021.ieee-ims.org/presentation-guidelines/)
- Peyton Jones, Hughes & Launchbury ("How to give a good research talk"): typeset slides should use "at least 17pt". This is a 1993 source, older than the 2010-2026 window — [Peyton Jones handout (search summary)](https://john.cs.olemiss.edu/~hcc/researchMethods/notes/PeytonJones/Giving_talk_handout.pdf)
- Li 2023: the font is right for the seminar room "only if it looks too large on your computer". Li also cites evidence that statements in larger fonts are better remembered (Ball et al. 2014) — [Li 2023](https://sangmino.github.io/Documents/r45.pdf)
- No WCAG rule sets a minimum font size for slides; WCAG covers contrast — [search summary of accessibility guides](https://accessibility.iu.edu/creating-content/documents/powerpoint/index.html)

### Inferences
- Conversion: a 13.333 in slide is 960 pt wide (13.333 x 72), so at 1920 px, 1 pt = 2.0 px. On a 10 in "On-screen Show" slide (720 pt wide), 1 pt = 2.67 px at 1920 px. This is arithmetic from the Microsoft dimensions. It is not the CSS rule of 1 pt = 1.333 px.

  | Use | pt | px on 13.333 in slide @1920 | px on 10 in slide @1920 |
  |---|---|---|---|
  | Reference list (Alley floor) | 12 | 24 | 32 |
  | Reference list (Alley upper) | 14 | 28 | 37 |
  | Absolute body floor (Deque, IEEE RFID) | 18 | 36 | 48 |
  | Kosslyn threshold | 20 | 40 | 53 |
  | Accessibility body minimum | 24 | 48 | 64 |
  | Alley headline | 28 | 56 | 75 |
  | Accessibility headline (TAMU / UC Merced) | 32-36 | 64-72 | 85-96 |

- Check the fixed template's slide size first (Design > Slide Size). The same "12 pt" is about 33% larger on screen on a 10 in slide than on a 13.333 in slide. Google Slides decks and older templates are often 10 in wide, but this was not verified for this template.
- A practical floor for dense content: 14 pt is the lowest size any source endorses for any slide text, and only for reference listings (Alley). 10 pt has no support. Literature-table cells at 12-14 pt are at the reference-listing floor. They should be presented as "for reading later", with only the highlighted rows spoken. Kosslyn's "table entries too small" violation applies otherwise.
- Checkable rules:
  - (R11) Headline at least 28 pt.
  - (R12) Body, chart axis labels and results-table cells at least 18 pt, and 20-24 pt where space allows.
  - (R13) Literature-table cells and references at least 12 pt (aim for 14 pt), not bold.
  - (R14) Nothing below 12 pt on any slide, including chart tick labels and footnotes.
  - (R15) No all-caps, all-italic or underlined text (Kosslyn: 80.7% of slideshows used all-caps, all-italic or all-bold; 46.4% used underlining).

### Gaps
- No experimental study fixes a pt minimum. All figures are guidance. Real legibility depends on room depth and projector size, which none of the sources quantify in a usable formula.
- No source gave a specific minimum for dense tables apart from "same as body" or Kosslyn's qualitative "large enough".

## 4. Fitting a 15+ row literature survey onto one slide; what a one-slide reference list should look like

### Takeaway
No source endorses a readable 15-row table on one slide. Kosslyn flags "complex tables" and tables that show "more than ... needed". The defensible compromise has three parts:
- Make the table a scannable map of the field, with a few short columns, one line per row, and cells of at least 12-14 pt.
- Make the headline the gap that the table proves.
- Visually highlight the 3-4 rows you will actually talk about.

The full table goes in the report or a backup slide. References use the 12-14 pt non-bold format in a compact one-line style.

### Cited Findings
- Kosslyn et al.: "Viewers are expected to read a complex table" (18.6% of slideshows); "Tables show more than the information needed to make the point" (13.6%); "Entries in a table are too small to be read easily" (51.4%); tables larger than 2 x 2 should have grid lines — [Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)
- Alley: reference listings at 12-14 pt, not bold — [Northeastern slide guidelines citing Alley 2013](https://course.khoury.northeastern.edu/cs7976f19/Materials/Slide-guidelines.html)
- Naegle Rule 5: give credit consistently; add the reference "at the time you make it" — [Naegle 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009554)
- Mayer's signaling principle: highlighting and spotlighting help (visual signals: 11 of 12 tests, d = 0.71), especially for complex material and when used sparingly. Spatial contiguity: put labels next to what they describe (9 of 9 tests, d = 0.82) — [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Schwabish 2020: Guideline 1 is to offset column headings from the table body. A well-designed table helps readers find specific numbers and spot outliers — [Schwabish 2020 (search summary)](https://www.cambridge.org/core/journals/journal-of-benefit-cost-analysis/article/abs/ten-guidelines-for-better-tables/74C6FD9FEB12038A52A95B9FBCA05A12)
- Zanibbi (RIT): move slides you will not present behind the final slide, and use them when the committee asks — [Zanibbi 2014](https://www.cs.rit.edu/~rlaz/files/DefenseTalkAdvice.pdf)

### Inferences
- Geometry check (my arithmetic; assumptions stated):
  - A 13.333 x 7.5 in slide is 960 x 540 pt. After a title band of about 1.2 in and margins, about 400 pt of height remains.
  - Row height is about font size x 1.2 plus about 6 pt of padding. At 12 pt that is about 20 pt per row; 16 rows (header plus 15) take about 330 pt and fit. At 14 pt it is about 23 pt per row, about 365 pt, which fits. At 18 pt it is about 28 pt per row, about 440 pt, which does not fit.
  - So a 15-row table forces 12-14 pt and one line per row.
  - Width: at 14 pt, an average character is about 7 pt (a rough sans-serif estimate). About 880 pt of usable width therefore gives roughly 120 characters per row across all columns.
- Suggested column budget (one line each):
  - Ref ("Author Year", about 15 characters)
  - Feature selection / method (about 25 characters)
  - Dataset (about 10 characters)
  - Best metric (about 10 characters)
  - Gap / limitation (about 30 characters)
  - Optionally, a tick-mark column for "addresses shift / FAR / zero-day".

  Tick columns compress better than prose, and the eye can scan a column of ticks.
- Group rows into 3-4 bands, for example by method family. Use light grid lines or banding (Kosslyn). Highlight the 3-4 rows that you speak to. Put the gap in the headline, for example: "No prior UNSW-NB15 work reports false-alarm rate under traffic shift" (illustration only; the claim must be verified against the survey).
- Reference slide format:
  - One line per reference: short form "Author et al., Venue Year".
  - 12-14 pt, not bold, two columns if needed.
  - Numbered to match on-slide citations [n]. Short inline citations sit next to the claim on each slide (spatial contiguity).
  - Full bibliographic entries go in the report or the backup slides.
  - At 12 pt in two columns, roughly 15-18 lines per column fit in the 400 pt body height (same row arithmetic), so 30+ short references are physically possible. 15-20 is the readable target.
- Checkable rules:
  - (R16) Literature table: at most 6 columns, one line per row, cells at least 12 pt (aim for 14 pt), column headers visually offset.
  - (R17) At most 4 highlighted rows, and the headline states the gap.
  - (R18) Full table copy in backup.
  - (R19) References at 12-14 pt, not bold, one line each, numbered and matched to on-slide [n] markers.

### Gaps
- No source specifically addresses one-slide literature surveys or one-slide reference lists for student talks. The rules above are extrapolated from Kosslyn, Alley and Mayer plus layout arithmetic.
- The row-height and character-width numbers are estimates and must be checked in the actual template.

## 5. Time per slide for a 10-15 minute student talk; using backup/appendix slides for viva questions

### Takeaway
The consensus is about 1 minute per content slide (Naegle; IEEE RFID: "no more than 1 slide per minute"). Some guides allow 2 minutes per slide. Thirteen slides in 10-15 minutes averages 46-69 s per slide, which matches the Garner & Alley study's pace (11 slides in 8 minutes). Weight the time toward Method and Results. Every source that discusses questions recommends backup slides placed after the final slide.

### Cited Findings
- Naegle Rule 2: a slide "should take 1 minute or less to discuss"; "a 20-minute presentation should have somewhere around 20 slides". Rule 8: "keep a slide at the end of your slide deck" with details for questions — [Naegle 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009554)
- IEEE RFID 2017: "Typically, the expected pace is no more than 1 slide per minute" in a 17-minute talk plus 3-5 minutes of Q&A. "Additional slides could be prepared to support possible answers to attendees' questions" — [IEEE RFID 2017](https://2017.ieee-rfid.org/oral-paper-presentation-guidelines/)
- Li 2023: "As a rule of thumb, each slide takes two minutes"; "Cut content rather than rush. Rushed content is not remembered anyway" — [Li 2023](https://sangmino.github.io/Documents/r45.pdf)
- Zanibbi (RIT, 2013/2014):
  - He once held 1 slide per 2 minutes as the maximum, but saw a strong talk with nearly 2 slides per minute. He now judges by comfortable pace and clear organisation.
  - "Do not use an 'overview' slide."
  - "Use extra slides to prepare for questions ... move them behind your final presentation slide", including "results that you don't present in the main talk".
  - Source: [Zanibbi 2014](https://www.cs.rit.edu/~rlaz/files/DefenseTalkAdvice.pdf)
- Garner & Alley's study talk: 11 slides in 8 minutes at 141 spoken words per minute — [Garner & Alley 2013](https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf)
- Kosslyn et al. flag slides that hold "more than what can be read aloud in about 1 min" (31.4% of slideshows) — [Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)
- Peyton Jones et al.: no contents slide; start with the content itself — [Peyton Jones handout (search summary)](https://john.cs.olemiss.edu/~hcc/researchMethods/notes/PeytonJones/Giving_talk_handout.pdf)
- A university defense lecture advises at most 1 slide per 2 minutes — [awe-hnu defense lecture (search summary)](https://awe-hnu.github.io/lectures/AW/23WT/defense/index.html)
- A CMU library guide notes that backup slides help when committee members ask about details — [CMU library guide (search summary)](https://guides.library.cmu.edu/c.php?g=883178)

### Inferences
- Suggested time split for 13 slides, as a sketch (not sourced), totalling about 12-13 min:

  | Slide(s) | Time |
  |---|---|
  | Title | 15 s |
  | Problem | 60 s |
  | Introduction | 45 s |
  | Literature | 75 s |
  | Challenges | 60 s |
  | Method | 120 s |
  | Experiments | 60 s |
  | Results | 120-150 s |
  | Discussion | 75 s |
  | Conclusion | 45 s |
  | References | 5 s (do not speak to it) |
  | Thank-you / Q&A | 0 s |
  | The 13th slide | depends on template |

  For a 10 min slot, trim Literature, Challenges and Discussion first.
- At 141 words per minute, a 60 s slide carries about 140 spoken words. With Alley's limit of 20 read words per minute, that is about 20 words on screen.
- Backup ("viva") slides go after the References or Thank-you slide and are not counted in the 13. Candidates from what was cut:
  - full 10 x 10 confusion matrix
  - per-class F1 table
  - full 15+ row literature table
  - hyperparameter and hold-out selection table
  - ablation tables (no-TTL run, label budget)
  - TTL-sweep detail
  - zero-day per-attack table
  - dataset statistics
  - equation derivations
  - threats to validity

  Give each backup slide an assertion headline so it can be shown cold in answer to a question (Naegle Rule 8: understandable without narration).
- Checkable rules:
  - (R20) Rehearsed total is at most 85-90% of the slot.
  - (R21) No content slide over 2.5 min; average about 1 min.
  - (R22) No agenda/overview slide.
  - (R23) At least one backup slide for each anticipated viva question, placed after the final slide, each with an assertion headline.

### Gaps
- No NeurIPS, ACM or university-specific (IIIT Ranchi) speaker guide was found. NeurIPS/ACM pages were not located in this pass.
- No controlled study compares 1 versus 2 minutes per slide. All timing advice is practitioner consensus.

## 6. Keeping math (equations) readable on Method and Problem slides

### Takeaway
Show an equation only if the audience must read it. Define each symbol on the slide and aloud, and introduce key terms before the equation (pre-training principle: 10 of 10 tests, d = 0.78). Keep the total notation in the talk to about 7 symbols or fewer, drop symbols used fewer than 3 times, colour-code the parts you discuss, and pause. Derivations go to backup.

### Cited Findings
- Li 2023:
  - "Your audience can remember (at most) seven distinct pieces of notation"; "Delete notation that you use fewer than three times".
  - If a symbol has not appeared for several slides, restate it in words (e.g., "the arrival rate λ").
  - Talk notation must be "aurally distinct", unlike paper notation.
  - "All equations on slides are meant to be read by the audience. Pause"; if you say "don't look at the equation ...", you "should have deleted that equation".
  - "Never put up equations to 'show that the proof was difficult'".
  - Use colour to highlight parts of expressions.
  - "If you have enough equations that Beamer is easier to use, you have too many equations".
  - Source: [Li 2023](https://sangmino.github.io/Documents/r45.pdf)
- Mayer's pre-training principle (teach names and characteristics of key concepts first): 10 of 10 tests, d = 0.78. Signaling and highlighting: d = 0.70-0.71. Spatial contiguity (labels next to the parts they describe): d = 0.82 — [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Peyton Jones et al.: equations are among the things "difficult to communicate by voice" and so belong on slides. Follow a definition with examples of what it captures. "People can take in only very little information from slides" — [Peyton Jones handout (search summary)](https://john.cs.olemiss.edu/~hcc/researchMethods/notes/PeytonJones/Giving_talk_handout.pdf)
- Kosslyn's limited-capacity principle (about 4 units in working memory) — [Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)
- Alley/Northeastern: avoid showing code unless vital to the argument; the same logic applies to derivations — [Northeastern slide guidelines](https://course.khoury.northeastern.edu/cs7976f19/Materials/Slide-guidelines.html)

### Inferences
- Problem slide: at most 1 equation, stating the objective in words plus symbols. Example: "minimise false-alarm rate subject to detection at least x" or "estimate the test attack prior π without labels". Each symbol has a short label directly beside or under it.
- Method slide: show the pipeline as a diagram (boxes and arrows) as the evidence, with at most 1-2 key equations attached to the box they belong to.
  - Example: the EM prior update, or the calibration step.
  - Colour-code each term to the box colour, and give each term an inline label (spatial contiguity, signaling).
  - Build the diagram step by step if there are more than 4 stages.
- Equations get at least 18 pt for symbols, with subscripts and superscripts at least 14 pt. Use the same font as the body or LaTeX rendered at matching size. This follows the body-text floor; no source gives an equation-specific size.
- The "1-2 equations per slide" rule appeared in search results but could not be traced to a fetched source (see Gaps).
- Checkable rules:
  - (R24) At most 7 distinct symbols across the whole talk.
  - (R25) Each symbol is defined on the slide where it first appears and again if reused 3 or more slides later.
  - (R26) At most 2 displayed equations per slide, each one spoken through.
  - (R27) No derivations on main slides; they go to backup.
  - (R28) Every equation has a plain-language gloss beside it.

### Gaps
- No controlled experiment on equations in slides was found. The guidance is practitioner advice (Li, Peyton Jones) plus general multimedia principles.
- The often-repeated "no more than 1 or 2 equations per slide" appeared in search summaries without a fetched, attributable source. Treat it as unverified consensus.
- MIT CommLab, Stanford, Purdue OWL and NeurIPS/ACM speaker pages on math slides were not retrieved in this pass.

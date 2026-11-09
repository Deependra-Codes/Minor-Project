# Structuring an ML project talk for a faculty panel

Cited Findings were opened at source (PDF text extraction; web pages via fetch-tool extracts). The rest is under Gaps.

## What do panels score?

### Takeaway
Rubrics weight the work and its validation above delivery, but do score slide order, time fit and whether conclusions follow.

### Cited Findings
- IIT Madras CSE B.Tech viva sheet, May 2018: work quality 60, report 20, presentation and viva 20 — [IITM](https://www.cse.iitm.ac.in/~rupesh/service/btp2014/BTP.pdf)
- External 60, internal 40. Guide scores "Technical Knowledge and Awareness" — [MIT Muzaffarpur](https://www.mitmuzaffarpur.org/wp-content/uploads/2020/04/Rubrics-for-B.Tech-Project-MIT-Muz.pdf)
- Outcomes weigh 15/25/50/10. The 50 is technical work; its largest criterion, investigation, needs "proper, method, validation and conclusion" for top band. Communication is 10. Top completion band needs "conclusions drawn are appropriate". Literature and problem formulation are half of the 15 — [Jorhat, Electrical](https://jecassam.ac.in/wp-content/uploads/2024/01/Project-Assessment-rubrics.pdf)

### Inferences
- Slides are the panel's evidence for the work mark. Prioritise validity over polish.

### Gaps
- No IIIT Ranchi or AICTE-issued rubric found. Ask the coordinator for scheme and slot length. Three rubrics are not representative.

## Slide count and backups

### Takeaway
Use about one main slide per minute, plus 3 to 5 backups.

### Cited Findings
- "About one slide per minute is a good pace" — [Ernst](https://homes.cs.washington.edu/~mernst/advice/giving-talk.html)
- 15 minutes: 14 to 16 slides (1 title, 3 setup, 9 evidence, 2 closing) plus 3 to 5 backups. Its ML example moves hyperparameters, full ablations and per-dataset results to backup — [Editage](https://www.editage.com/blog/how-to-make-a-conference-presentation-slides-templates-examples/) (commercial blog)
- Top band requires "an adequate number of slides to complete the presentation within the time specified" — [Jorhat](https://jecassam.ac.in/wp-content/uploads/2024/01/Project-Assessment-rubrics.pdf)

### Inferences
- Cut 23 to 12 for 12 minutes: title; false-alarm example with result preview; gap; method; detector; false-alarm cause; ceiling; TTL evasion; label-free moves only threshold; analyst labels; limitations; contributions.
- Budget: problem and gap 2 min, method 1.5, findings 6.5, limitations 1, close 1.
- For 10 minutes, merge gap into problem and merge the two adaptation slides.
- Backups: feature selection, zero-day, per-class tables, TTL sweep, TTL-free model, hyperparameters, related-work detail.

### Gaps
- No source gives per-section minutes; the budget is my derivation.

## Order

### Takeaway
Open with a concrete problem, preview the result, then build. One related-work slide.

### Cited Findings
- "Your first slide after the title slide should be motivation"; "Never start your talk with an outline slide"; end on contributions, not future work — [Ernst](https://homes.cs.washington.edu/~mernst/advice/giving-talk.html)
- "Always provide a preview of your results" (Bellemare, quoted). Literature "Really, really minimal" — [Goldstein and Evans](https://blogs.worldbank.org/impactevaluations/making-short-presentation-based-your-research-11-tips) (economics; conflicts with Jorhat scoring literature)
- Limitation placed after results, before implications — [Editage](https://www.editage.com/blog/how-to-make-a-conference-presentation-slides-templates-examples/)
- Report's top band wants future extensions "well specified" — [MIT Muzaffarpur](https://www.mitmuzaffarpur.org/wp-content/uploads/2020/04/Rubrics-for-B.Tech-Project-MIT-Muz.pdf)

### Inferences
- One gap-focused related-work slide after the problem satisfies the rubric without a survey.
- Fold future work into the limitations slide, never the closer.

### Gaps
- Sources read give no related-work placement. No panel-specific evidence on problem-first versus result-first.

## Negative findings

### Takeaway
Present each limit as a measured finding: scope, cause, why the claim survives.

### Cited Findings
- "1 honest limitation and the 1-line reason it does not sink the claim"; "Naming the weakness first removes its power in Q and A" — [Editage](https://www.editage.com/blog/how-to-make-a-conference-presentation-slides-templates-examples/)
- When a check fails, explain "what's up and why we should or should not worry" — [Goldstein and Evans](https://blogs.worldbank.org/impactevaluations/making-short-presentation-based-your-research-11-tips)

### Inferences
- Ceiling and TTL evasion are results, with evidence slides. State unprompted that label-free steps only move the threshold.

### Gaps
- No study found showing disclosure raises panel scores. Negative-results sources were not opened.

## Penalised mistakes

### Takeaway
Rubrics penalise disorder, imprecise slides and doubtful content.

### Cited Findings
- Low band: "Content is doubtful and information is not presented in a proper order"; slides "not precise, not sequential" — [Jorhat](https://jecassam.ac.in/wp-content/uploads/2024/01/Project-Assessment-rubrics.pdf)
- Reading verbatim; fitting a whole paper; "3 lines of text for a bullet point is always too much" — [Ernst](https://homes.cs.washington.edu/~mernst/advice/giving-talk.html)
- Alley advocates a sentence headline (two lines maximum) with visual evidence, and claims "significantly more comprehension and retention" — [workshop deck](https://writing.engr.psu.edu/eye_presenting.pdf)

### Inferences
- Rewrite each title as the claim its figure proves.

### Gaps
- Alley's primary studies not opened, so no effect size is given.

## Viva preparation

### Takeaway
Rehearse aloud. When stuck, repeat the question and admit the limit.

### Cited Findings
- Repeat the question; say "I don't know" rather than make up an answer; rehearse predictable and unpredictable questions — [Ernst](https://homes.cs.washington.edu/~mernst/advice/giving-talk.html)
- Mock viva; stock phrases buy time; "defend your reasons politely but firmly" — [Scoles, Edinburgh](https://blogs.ed.ac.uk/teaching-matters/vive-ing-la-viva-how-to-answer-viva-questions/) (PhD audience)

### Inferences
- Pair each likely attack (leakage, real-traffic validity, baseline choice) with a backup slide.
- Script: repeat, state what was measured, state what was not, offer follow-up.

### Gaps
- No Indian undergraduate viva guide opened.

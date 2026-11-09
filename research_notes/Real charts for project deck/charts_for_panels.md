# Real charts for the project deck

Tags: [V] page fetched, quoted text returned. [S] search snippet only. [Sib] marked verified in a sibling note, not re-fetched.

## Which charts belong, and where

### Takeaway
No Indian rubric found names ML plots; they ask for results, analysis and a block diagram.

### Cited Findings
- IUST CSE lists "Architecture/Use Case Diagram/Block diagram" [Sib] — [IUST](https://iust.ac.in/departmentcontent/DOCSE/documents/638683147323080680.pdf)
- IARE lists "Results and analysis"; MAIT "Result and their engineering significance" [Sib] — [IARE](https://www.iare.ac.in/sites/default/files/news/Guidelines_for_B.Tech_Project-April_2020.pdf); [MAIT](https://cse.mait.ac.in/images/pdf/MINOR_PROJECT_REPORT_Formate.pdf)
- JNNCE grades results partial, complete, or analysed with inferences [S] — [JNNCE](https://jnnce.ac.in/naac/criteria2/2.5.1/12rubrics%20%282%29.pdf)

### Inferences
- Main, full width: pipeline strip (12.3x2.1 in); TTL sweep (label 98.2% and 0.23% on the line); recall dumbbell (sort by gain); zero-day bars (highlight Fuzzers).
- Main, two-thirds: class distribution (sorted bars); twin-flow conflict (redraw, no slide version; highlight Analysis, Backdoor); feature selection (label lines directly, no legend); feedback curve (first to cut).
- Backup: 10-class matrix first (redraw, below); binary variants; full metric tables.
- Omit ROC: none exists.

### Gaps
- No Indian guideline found naming confusion matrix, ROC or learning curves. No formal ML reporting standard checked.

## Imbalanced plots and the 10x10 matrix

### Takeaway
Lead with per-class recall and macro-F1. The dumbbell carries the matrix diagonal, so the matrix goes to backup.

### Cited Findings
- PR plots "strongly" recommended; ROC "can be deceptive" on imbalanced data. Binary study only [V] — [Saito](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0118432)
- Macro-averaging can highlight infrequent classes but may "over-emphasize" their low performance; `normalize='true'` divides by rows; `precision_recall_curve` is "restricted to the binary case" [V] — [scikit-learn](https://scikit-learn.org/stable/modules/model_evaluation.html)

### Inferences
- `results/confusion_multiclass.png` is row-normalised but alphabetical; cell text lands near 7-8 pt (pixel estimate).
- At 5.8 in tall, a cell is about 32 pt. "0.98" at 18 pt needs 35 pt; "98" needs 20. Print integer percent, blank under 10, group confused classes, outline Analysis as DoS (40) and Backdoor as DoS (43).

### Gaps
- No source on showing 10x10 matrices in talks.

## Chart size and adjacent text

### Takeaway
Fill the content area; keep three short lines at most beside a chart.

### Cited Findings
- One objective per slide; "6 or less" elements; "large font sizes (including figure legends)" [V] — [Naegle](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009554)
- "each type of support medium requires a different figure" [V] — [Rougier](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003833)
- "Always look at scaled-down versions"; test from across the room. Not slide-specific [V] — [Wilke](https://clauswilke.com/dataviz/small-axis-labels.html)

### Inferences
- Content area about 12.3x5.8 in. `ttl_sweep` fits 12.3x4.2; `zero_day`, `recall_gain` 12.3x4.9; `class_mix`, `feedback`, `selection` 8.3-8.9 wide, leaving a 3.4-4 in text column.

### Gaps
- No source gives a chart-area percentage or point size.

## Chart versus table

### Takeaway
Chart for pattern, short table for exact discrete comparison, not both.

### Cited Findings
- "For a presentation, you should almost always use a graph" [V] — [McDonald](https://stats.libretexts.org/Bookshelves/Applied_Statistics/Book%3A_Biological_Statistics_(McDonald)/07%3A_Miscellany/7.03%3A_Presenting_Data_in_Tables)
- Partly conflicting: table when "Exact numerical values are what the reader needs". "Never present the same data in both" without specific reason, for example exact crossover [V] — [Compton](https://eng.libretexts.org/Workbench/Engineering_Orientation_kOa5oWbJC8/12%3A_Engineering_Communication/12.06%3A_Graphs_and_Tables)

### Inferences
- Keep a 3-4 row model table on main; full tables in backup. No table beside the dumbbell.

## Charts per slide and takeaway marking

### Takeaway
One chart, sentence title, one highlight.

### Cited Findings
- "1 panel per slide"; title states "exactly the message" [V] — [Naegle](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009554)
- Sentence headline, two lines at most [S] — [AE checklist](https://mycourses.aalto.fi/pluginfile.php/1938299/mod_page/content/15/AE-checklist.pdf)
- A figure "can have only one title" [V] — [Wilke](https://clauswilke.com/dataviz/figure-titles-captions.html)

### Inferences
- Remove in-image titles such as "multiclass: final model".

### Gaps
- No source caps graphs per slide.

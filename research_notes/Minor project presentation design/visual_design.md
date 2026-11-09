# Visual Design for Projected Data Slides

[V] = page opened, read through a summarising fetch tool. [S] = search snippet only.

## Assertion-evidence

### Takeaway
State the claim as a sentence headline and prove it visually. Evidence is positive but mostly from the method's authors.

### Cited Findings
- Headlines are "succinct messages", supported by "visual evidence rather than bulleted lists" [V] — [Alley](https://www.assertion-evidence.com/)
- Garner & Alley 2013, same narration: higher essay scores; higher on higher-order multiple-choice only; higher on all question types after one week [V, secondary] — [WashU](https://ctl.wustl.edu/in-powerpoint-its-the-headline-that-makes-the-difference/)
- 110 students, fewer misconceptions, lower perceived load [S; unconfirmed in [paper](https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf)]
- Earlier experiment: positive trend, "not statistically significant" [S] — [ASEE](https://peer.asee.org/assertion-evidence-slides-appear-to-lead-to-better-comprehension-and-recall-of-more-complex-concepts.pdf)
- One idea per slide, heading states message, about one minute each, almost never text-only [V] — [Naegle 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009554)

### Inferences
- Every title is a full-sentence finding; the body is one figure proving it.

### Gaps
- Alley's numeric specs unverified, including the two-line headline limit I recall; the homepage gives none.
- Paper statistics unread (no PDF extractor). Independent replication not found.

## Font size and text amount

### Takeaway
Sources put the floor between 18 and 24 pt.

### Cited Findings
- Projected: "about 24 points" minimum [V] — [Penn State](https://accessibility.psu.edu/legibility/fontsize)
- 18 pt or larger, sans serif [V] — [Microsoft](https://support.microsoft.com/en-us/office/make-your-powerpoint-presentations-accessible-to-people-with-disabilities-6f7772b2-2f33-4bd2-8ca7-dae3b2b3ef25)
- 20 absolute minimum [S] — [UF/IFAS](https://edis.ifas.ufl.edu/publication/WC104/pdf); 32 title, 24/20/18 body levels [S] — [Waterloo](https://ece.uwaterloo.ca/~dwharder/Presentations/Guidelines/VisualAids/TextFormat/Size/)
- About six elements or fewer; large fonts "including figure legends"; no italics, underlining, all-caps [V] Naegle
- Thicker lines, bigger text, no vertical text [V] — [Rougier 2014](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003833)

### Inferences
- My synthesis: title 28-32 pt, body 24, figure and table text at least 18. Render figures at final slide size.

### Gaps
- No controlled font-threshold study found.

## Wide results tables

### Takeaway
Show only what the claim needs, highlight key rows, keep the full table in backup.

### Cited Findings
- People "can easily manage large tables"; slides are poor for performance data [V] — [Tufte](https://www.edwardtufte.com/notebook/powerpoint-does-rocket-science-and-better-techniques-for-technical-reports/); conflicts with Naegle's element limit
- Show only what you will discuss; backup slides for Q&A [V] Naegle
- No vertical lines or lines between rows; right-align numbers, equal decimals; align headers with data [V] — [Wilke](https://clauswilke.com/dataviz/figure-titles-captions.html)
- Highlight outliers with coloured text or cells [S] — [Schwabish](https://policyviz.com/2021/03/02/three-things-you-can-do-to-make-your-data-tables-more-visual/)

### Inferences
- Tufte addresses self-paced documents, so the conflict is mostly medium.
- From 10x6, keep the 3-4 columns the claim uses. Bold and tint baseline and final rows; grey the rest. If the claim is change, use a chart.

### Gaps
- Schwabish's full paper not retrieved. No table-versus-chart projector study found.

## Colour and contrast

### Takeaway
Use WCAG ratios as minimums, never colour alone, and only the darker Okabe-Ito colours on white.

### Cited Findings
- Text 4.5:1; large text (18 pt, or 14 pt bold) 3:1 [V] — [WCAG 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- Needed graphic parts 3:1, waived if labels carry the same information [V] — [WCAG 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
- Colour must not be the only means [V] — [WCAG 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- Okabe-Ito palette; 3-5 categories best; red-green diverging scales fail; avoid rainbow; test in a simulator [V] — [Wilke](https://clauswilke.com/dataviz/color-pitfalls.html)
- Dark on light in lit rooms [V] — [W3C](https://www.w3.org/WAI/teach-advocate/accessible-presentations/)

### Inferences
- My calculation on white: #0072B2 5.19, #D55E00 3.87, #009E73 3.42, #CC79A7 3.06 pass 3:1; #56B4E9 2.31, #E69F00 2.25, #F0E442 1.32 fail. Only blue passes for small coloured text.
- Highlight with blue and vermilion; grey the rest. Confusion matrices: single-hue sequential scale with values printed in cells.

### Gaps
- No projector contrast-loss measurements found. Wong (Nature Methods) paywalled; Nature and Science figure guidance not accessed.

## Chart annotation

### Takeaway
Label directly and grey everything except the message.

### Cited Findings
- Avoid legends; name lines at endpoints; pair colour with shape [V] — [Wilke](https://clauswilke.com/dataviz/redundant-coding.html)
- Highlight against grey or black [V] Rougier; one panel per slide [V] Naegle

### Inferences
- TTL sweep: shade bands, print values at key points. Dumbbells: label endpoints, sort by gain. Pipeline: highlight new stages.

### Gaps
- No experimental evidence gathered on direct labelling.

## Speaker notes, figures, citations

### Takeaway
Notes carry reading instructions and removed detail; citations stay on the slide.

### Cited Findings
- Say everything on the slide, including graphics; extra detail goes in notes or handouts [V] W3C
- Add references when making the slide; article omits speaker notes [V] Naegle
- Key points, transitions [S] — [Virginia Tech](https://canvas.vt.edu/courses/99222/modules/items/742546)
- Unique titles; manual chart alt text; check reading order [V] Microsoft

### Inferences
- Notes hold claim, how to read the figure, 2-3 points, source file, transition, likely question. The .pptx makes notes the written record.
- Use a short author-year footer at 18 pt.

### Gaps
- No peer-reviewed source on note content or citation position found.

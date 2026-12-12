# Image rubric

Checks drawn from the Data Visualization Style Guide (`style-guide.md`). Each row says what to look for in the image, when it passes, how serious a failure is, and where the reasoning lives. "Guide" points to a section number or a confirmed decision (D1 to D18) in the guide's section 19.

Severity: **Critical** = can mislead or excludes readers; **Major** = clear departure that weakens the chart; **Minor** = polish.

Status values to use in the report: **PASS**, **FAIL**, **WARN** (partly met, or a judgement call), **N/A** (the check does not apply to this chart), **CANNOT ASSESS** (needs information the image cannot show).

Contents: Purpose and text, Chart choice, Axes and scales, Labels and legends, Colour and accessibility, Maps, Tables, Dashboards and layout, Equity and ethics, Brand, Not assessable from an image.

## Purpose and text

| ID | Look for | Passes when | Sev | Guide |
|---|---|---|---|---|
| PT-1 | Title | States the finding or the question the data answers, short, active, sentence case, left-aligned with the plot | Minor (Major if the title is missing) | §6, D14 |
| PT-2 | Subtitle or equivalent | Says what is shown: measure, units, period, geography | Major | §6 |
| PT-3 | Source line | A source with publication or dataset, agency or authors, and a date; "Authors' analysis" for own work | Major | §6 |
| PT-4 | Notes and caveats | Sample size, exclusions, estimates, definitions where they matter | Minor | §6, §16 |
| PT-5 | Estimated or forecast values | Drawn and labelled differently from observed data | Major | §4.2, §16 |
| PT-6 | One message | One question and one main message; the key element is the most salient thing | Major | §1 |
| PT-7 | Chart out of context | Title, labels and notes tell the story if the image is copied elsewhere | Minor | §6 |

## Chart choice

| ID | Look for | Passes when | Sev | Guide |
|---|---|---|---|---|
| CH-1 | Chart type vs data relationship | Type suits the comparison, trend, part-to-whole, correlation, distribution or map being shown | Major | §3 |
| CH-2 | Pie or donut | Slices sum to 100%; ideally 2 to 3 slices, 5 at most; no 3-D, tilt, gloss or explosion; not several pies used to compare; first slice at 12 o'clock, largest first | Major (Critical if 3-D or exploded) | §4.4, D2 |
| CH-3 | 3-D, shadows, ornament | None | Major | §1, §4.1 |
| CH-4 | Dual axes | Absent, unless one quantity is shown in two units | Major | §4.14, D7 |
| CH-5 | Stacked bars | About 3 to 5 segments; not used to show how parts change over time; segments labelled | Minor | §4.1, D10 |
| CH-6 | Number of lines | About 4 coloured lines (up to 6 only if the rest are grey context) | Major | §4.2, D4 |
| CH-7 | Line charts | Used for time or ordered continuous data, not unordered categories; no smoothing except forecasts | Major | §3, §4.2 |
| CH-8 | Area and stacked area | Zero baseline, no more than 2 overlapping series, about 5 to 6 stacked series at most, largest at the bottom | Major | §4.3 |
| CH-9 | Scatter and bubble | Bubbles sized by area; overlap handled with outlined semi-transparent points; only needed points labelled | Minor | §4.5, D17 |
| CH-10 | KPI or big number | Has a label, unit, time scope and some context; not overloaded | Minor | §4.6 |
| CH-11 | Small multiples | Same chart type, size, scales and axis ranges; meaningful order | Major | §4.8 |
| CH-12 | Dot plot, slope, dumbbell | Two dots per group (three for a dumbbell); slope only for two time points | Minor | §4.11 |
| CH-13 | Unfamiliar chart types | Explained for the audience | Minor | §3 |

## Axes and scales

| ID | Look for | Passes when | Sev | Guide |
|---|---|---|---|---|
| AX-1 | Bars, columns, area, histogram baseline | Value axis starts at zero | Critical | §5, D1 |
| AX-2 | Truncated line or scatter axis | Truncation is visible (lowest value labelled, axis break, or no strong baseline) and not used to exaggerate | Critical (if hidden) | §5, D1 |
| AX-3 | Intervals and direction | Equal tick intervals; time left to right; no unlabelled inversion; log scales labelled | Major | §5 |
| AX-4 | Gridlines and axis lines | Light, thin, few; an axis or axis title removed only if direct labels and units make it redundant | Minor | §5, D8 |
| AX-5 | Order | Sorted by value, or in natural order; "Other", "Unknown" last | Minor | §4.1, §5 |
| AX-6 | Bar width and gap | Bars clearly wider than gaps (gap about 25 to 50% of bar width); not very thin | Minor | D18 |
| AX-7 | Comparable charts | Share axis ranges and scales | Major | §5 |

## Labels and legends

| ID | Look for | Passes when | Sev | Guide |
|---|---|---|---|---|
| LB-1 | Direct labels vs legend | Direct labels where they fit; legend only as a fallback, in data order; never a legend alone | Minor | §6, D5 |
| LB-2 | Text orientation and overlap | Horizontal text, no overlapping labels, labels close to the data | Minor | §5, §8 |
| LB-3 | Units | Stated once (subtitle, axis or tick labels); scale words instead of strings of zeros | Major | §6, §12 |
| LB-4 | Legibility | All text readable at the image's native size; clear hierarchy (title, subtitle, labels, source) | Major | §8, D9 |
| LB-5 | Abbreviations and numbers | Defined; consistent rounding and separators; K, M, B used consistently | Minor | §12 |
| LB-6 | Annotations | Key points, outliers and events explained concisely | Minor | §6 |
| LB-7 | Plain language | No jargon or code names in labels | Minor | §12 |

## Colour and accessibility

Run `scripts/analyze_image.py` before judging these and look at the simulated images.

| ID | Look for | Passes when | Sev | Guide |
|---|---|---|---|---|
| CL-1 | Number of categorical colours | About 5 or fewer per chart; otherwise grouped or small multiples | Major | §7.2, D3 |
| CL-2 | Purposeful colour | Grey for context with one accent for emphasis; same variable keeps the same colour; no colour per bar without meaning | Major | §7.2, D12 |
| CL-3 | Contrast | Text at 4.5:1 (3:1 if large) and marks, lines and bars at 3:1 against the background; light text on white is a common failure | Critical for text under 3:1, otherwise Major | §7.3 |
| CL-4 | Not colour alone | Every series has at least one non-colour cue (direct labels first, then dash or marker, patterns last); colour pairs do not collapse in the CVD and greyscale simulations | Critical | §7.3, D6 |
| CL-5 | Red and green | Not the only good-or-bad signal; no red for positive | Major | §7.4, D11 |
| CL-6 | Palette type | Sequential for ordered data, categorical for unordered, diverging only with a meaningful midpoint; no rainbow; no graduated palette for unordered or demographic groups | Major | §7.1, §7.2 |
| CL-7 | Stereotype colours | No pink/blue for gender, skin-tone colours for racial groups | Major | §7.2, §11.2 |
| CL-8 | Adjacent colours | Touching segments separated by a thin gap or keyline when contrast is low | Minor | §7.2 |
| CL-9 | Dark or light mode | Ramps still read on the background used | Minor | §7.2 |

## Maps

| ID | Look for | Passes when | Sev | Guide |
|---|---|---|---|---|
| MP-1 | Map justified | Geography matters to the story | Minor | §13 |
| MP-2 | Choropleth | Rates not raw totals; a small number of bins; legend explains bins; no-data shown distinctly | Major | §13 |
| MP-3 | Area distortion | Tile, hex or proportional symbols considered where size misleads | Minor | §13 |
| MP-4 | Completeness | Territories and groups that belong are not omitted | Minor | §13 |

## Tables

| ID | Look for | Passes when | Sev | Guide |
|---|---|---|---|---|
| TB-1 | Alignment | Text left, numbers right (decimal-aligned), headers not centred | Minor | §14 |
| TB-2 | Rules | Light rules or spacing; no zebra striping; no heavy borders | Minor | §14, D13 |
| TB-3 | Notes | Numbered title, source, notes, symbols defined | Minor | §14 |

## Dashboards and layout

| ID | Look for | Passes when | Sev | Guide |
|---|---|---|---|---|
| LY-1 | Hierarchy | Most important content top-left; summary then detail; KPI cards at the top | Major | §9 |
| LY-2 | Density | About 7 to 10 data elements at most; no busy backgrounds; no nested cards | Major | §9 |
| LY-3 | Consistency | Equal-importance charts equal in size; consistent spacing and frame | Minor | §9 |
| LY-4 | Comparison | Charts to be compared sit side by side with shared scales | Major | §9 |

## Equity and ethics

| ID | Look for | Passes when | Sev | Guide |
|---|---|---|---|---|
| EQ-1 | Group labels and order | People-first terms; no "Other" for people; majority group not automatically first; missing groups noted | Major | §11.2 |
| EQ-2 | Framing | No deficit framing (everyone compared with the best group); systems named rather than individuals blamed | Minor | §11.2 |
| EQ-3 | Uncertainty and small samples | Uncertainty shown where it matters; small-n subgroups flagged | Major | §16 |
| EQ-4 | Icons | Varied, dignified, not stereotyped; scaled without distorting data | Minor | §11.2 |
| EQ-5 | Simplification | Nothing that carries context, uncertainty or equity detail was removed | Major | D15 |

## Brand (principles only)

| ID | Look for | Passes when | Sev | Guide |
|---|---|---|---|---|
| BR-1 | Palette | Small role-based set; data colours separate from status colours | Minor | §17.1 |
| BR-2 | Type | One versatile sans family, few weights, clear roles | Minor | §17.2 |
| BR-3 | Frame | Consistent title, subtitle, notes and source structure; logo placement consistent and not louder than the data | Minor | §17.3 |

## Not assessable from an image

Always list these under "Could not assess" with a one-line reason, unless the user supplied the information:
- Alt text, text alternatives, an accompanying data table or CSV (§11.1)
- Keyboard access, focus order, screen-reader behaviour, tooltips, filters, animation, strobing (§10, D16)
- Responsive behaviour across screen sizes (§9)
- Accuracy of the data, the correctness of the source, and whether sampling or methods are sound
- Exact pixel sizes of text when the image has been rescaled (judge legibility instead)
- Whether a colour is the organisation's sanctioned brand colour

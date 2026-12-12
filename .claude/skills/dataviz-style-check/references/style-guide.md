# Data Visualization Style Guide

A synthesis of published data visualization style guides and design-system pages: 73 of the markdown files in `data_visualization_style_guide/` were read, and about 60 of them contained usable rules (see the Appendix). Where the sources agree, the guide states a rule. Where they disagree materially, the guide marks the topic **D#**, applies a confirmed default, and explains the conflict and the reasoning in [section 19, Discussion](#19-discussion-resolving-contradictions-in-the-sources).

Brand palettes and brand typefaces are treated as principles only (section 17). No organization's specific brand colours, hex codes or font names are carried into this guide.

## How to use this guide

- **It is a guide, not a rulebook.** Nearly every source says this. Follow the rule by default, deviate on purpose, and be able to say why.
- **Numbers are defaults.** Thresholds (maximum slices, lines, colours, font sizes) differ across sources. Where the spread is wide, the number here is the confirmed default and is flagged.
- **Print and screen differ.** Sizes given in points are for print, and pixels are for screen. Do not mix them.

## Contents

1. Core principles
2. Process and workflow
3. Choosing a chart
4. Chart-type rules
5. Axes, scales, baselines, gridlines, ordering
6. Titles, labels, legends, annotations, sources
7. Color
8. Typography
9. Layout and dashboards
10. Interaction and motion
11. Accessibility and inclusive, equitable design
12. Numbers, text and language
13. Maps
14. Tables
15. Storytelling and communication
16. Ethics, uncertainty and privacy
17. Brand principles (palettes and typefaces)
18. Pre-publication checklist
19. Discussion: Resolving contradictions in the sources
- Appendix: Sources and gaps

---

## 1. Core principles

1. **Start with purpose.** Decide what question the visual answers, who it is for, and what they should do or understand. Each visual answers one question and carries one main message.
2. **Ask whether it should be a chart at all.** A sentence, a single large number or a table is often better. Use a table when exact values or lookup matter. Do not use a visualization for decoration.
3. **Be accurate first.** Aesthetics are secondary. Proportions, scales and encodings must stay faithful to the data. A visualization fails if the viewer cannot decode it correctly.
4. **Know the audience.** Match chart types, precision and jargon to their data literacy, device and time available. Prefer familiar chart types when literacy is unknown. Explain unfamiliar ones.
5. **Make the message the most salient thing.** The key trend, comparison or number should be what the eye finds first. Everything else supports it.
6. **Remove what does not help.** Cut non-data ink, ornament, 3-D, shadows and redundant labels. Keep what aids comprehension and context. See D15 for the limit of this principle.
7. **Be consistent.** The same variable keeps the same colour, order and treatment across every chart in a publication or dashboard. Consistency builds trust and speeds reading.
8. **Be transparent.** Show source, date or last update, geography, units and caveats such as missing data, sampling and estimation.
9. **Design for everyone by default.** Accessibility (contrast, non-colour cues, text alternatives, plain language) is part of the design, not a final pass. Accessible design helps all users.
10. **Choose settings deliberately.** Do not rely on software defaults. Treat the guide as a starting point and make conscious choices where you deviate.

---

## 2. Process and workflow

**Plan**
1. Write down the audience, the question, the key message, the action wanted and the delivery channel (print, slide, web, dashboard, social).
2. Identify the format: static report, interactive dashboard, infographic or data story. Dashboards track timely data. Infographics and stories carry narrative and context.
3. Clean and explore the data first. Know where it came from, who is included and excluded, and what is missing.
4. Sketch or wireframe before building. For dashboards, get feedback on the mock-up from 2 to 5 likely users, including analysts who know the data.

**Build**
5. Start in grayscale or a single colour. Add colour only to emphasize.
6. Choose the chart from the data relationship (section 3), then apply the chart-type rules (section 4).
7. Use templates, themes and tokens where they exist. Export or preview at final size early, because plot-panel previews misrepresent text size and layout.
8. Write alt text and the title/subtitle/source while building, not at the end.

**Check**
9. Run the checklist in section 18.
10. Test with real data at the extremes (1 to 2 points, 100+ points, mostly zeros, spiky outliers), on target devices and zoom levels, and with a colour-vision simulator and greyscale.
11. Get a second reader to state the takeaway. If it differs from your intent, revise.
12. For work about people or communities, run the equity review in section 11.

**Maintain**
13. Review dashboards regularly. Colours, thresholds and metrics drift as data and audiences change.
14. Treat the style guide as a living document and collect feedback.

---

## 3. Choosing a chart

Choose by the relationship the reader needs to see. Charts are suggestions: there is no one-to-one mapping of data type to chart type, and a bar chart often works. When two types fit, pick the one the audience reads fastest.

| Goal | First choices | Also consider | Avoid or use with care |
|---|---|---|---|
| **Compare categories / rank** | Bar (horizontal for long labels), ordered column | Dot plot, lollipop, bullet | Line (reads as time), pie |
| **Change over time** | Line; column for few periods | Slope (two points), sparkline, area, connected scatterplot, bump (rank) | Many series on one line chart; stacked columns when time is the point |
| **Part-to-whole** | 100% stacked bar; stacked bar | Treemap (hierarchy), waffle (percentages), donut/pie (see D2) | Pie for comparison; multiple pies; exploded slices |
| **Correlation / relationship** | Scatterplot | Bubble (third variable), connected scatterplot (two series over time), heatmap | Dual axes (see D7) |
| **Distribution** | Histogram, density | Box plot, strip plot, beeswarm, violin (large n), frequency polygon, fan/confidence interval | Box plot alone for complex shapes |
| **Deviation from a reference** | Diverging bar | Diverging stacked bar (survey sentiment), surplus/deficit area | Colour pairs that fail for colour-blind readers |
| **Magnitude of a single value** | Big number / KPI card with context | Bullet chart, progress bar, gauge | Isolated big number with no context |
| **Geographic pattern** | Choropleth (rates), proportional symbol (counts) | Tile/hex grid, cartogram, dot density | Choropleth of raw totals; a map when geography is not the story |
| **Flow / process** | Sankey, funnel | Waterfall (use with care), chord | Overlapping flows |
| **Uncertainty** | Error bars, confidence bands, fan chart | Distribution charts | Hiding uncertainty |

Rules of thumb:
- **Perception ranking.** Position on a common scale and line length are decoded most accurately. Angle and area less so. Put the comparison that matters on position or length.
- **Line vs column.** Use a line for continuous or long series and column for a small number of discrete periods. Do not use a line to compare categories.
- **Many categories.** Use a table, a horizontal bar with an "All others" group, or small multiples instead of one crowded chart.
- **One view, many groups.** Use small multiples rather than colour-coding many groups.
- **Less familiar chart types** (Sankey, violin, bump, waterfall, parallel coordinates) are often misread, so explain how to read them and add a plain-language summary.

---

## 4. Chart-type rules

### 4.1 Bar and column
- **Zero baseline is mandatory** for bars and columns. Truncation exaggerates differences. If small differences matter, plot change or percent difference instead. Do not break the scale on a bar. Use a dot chart if you must zoom.
- **Orientation.** Use horizontal bars for long labels and many categories. Avoid rotating labels 45° or 90° (use a horizontal bar instead). One source rotates long labels 45° as a last resort. Use columns when time runs left to right.
- **Order.** Sort by value (descending is the usual default) unless the categories have a natural order (time, age, Likert, education). Put "Other", "Unknown" and "Not applicable" last. Do not default to alphabetical or data order.
- **Colour.** One colour for all bars showing the same variable. Highlight one or two bars purposefully and set the rest to neutral grey. Do not give each bar its own colour.
- **Labels.** Label values directly at the bar ends. When bars are directly labelled, the value axis and gridlines become redundant and can be removed. If you keep gridlines, make them faint.
- **Width and gap.** See D18. Bars should be clearly wider than the gaps between them, with consistent gaps. Avoid very thin bars.
- **No 3-D, no shadows, no ornament.** Rounded corners are acceptable only if they stay small and the bar top still marks the value exactly.
- **Grouped bars** are better than stacked when readers must compare segments, because they share a baseline. Keep the same series order in every group.
- **Stacked bars** suit "total plus parts" (see D10). Limit segments (about 3 to 5; RADx prefers 3 or fewer, Urban allows 5 to 6). Put the most important or largest segment on the baseline unless a natural order (age, education) applies. Use the same colour and stack order in every bar, label segments directly, and separate segments with a thin gap or keyline. Legend order matches stack order.
- **100% stacked bars** are for parts that sum to a meaningful whole. For Likert scales, place disagreement nearest the axis and use diverging colours with shading for degree.
- **Overflow.** When there are more categories than fit, do not drop them silently. Group the remainder as "All others" and let users expand it.
- **Negative values.** Use a visibly different tint or position, not red unless the colour rules in section 7 are met.

### 4.2 Line
- **Use for change over time.** Connect points directly. Do not smooth lines, because smoothing implies false precision. Reserve smoothing for forecasts or predictions. Use a dashed style to mark forecasts or projections consistently. If dashes are also used to tell series apart (see D6), do not use the dash style that is reserved for forecasts.
- **Number of lines.** Keep lines few (see D4). Beyond the limit, grey out context lines, use small multiples or sparklines, or let users interact to isolate.
- **Highlight.** Colour the line the reader should follow. Draw the rest thin and grey.
- **Direct-label lines** at their end points. Use a legend only if direct labels do not fit.
- **Distinguishing lines without colour.** Use at least one non-colour cue (see D6).
- **Markers.** Omit on long dense series. Show them for sparse or unevenly spaced data, and on key points only (first, last, high, low, events).
- **Forecasts and estimates.** Draw with a different line style (dashed or lighter) and label them. Distinguish projected from observed data every time.
- **Aspect ratio.** Make the plot wider than tall. Use the same ratio for all line charts in one dashboard.
- **Equal intervals.** Space the time axis evenly and label at sensible intervals even if data are finer. Do not skip periods in the data (labelling at regular intervals is fine).
- **Axis range.** See D1.
- **Noise.** Offer a rolling average or percent-change view as a separate, labelled option rather than smoothing the plotted line.

### 4.3 Area and stacked area
- Use area to show a total over time and how its parts contribute. It is poor for tracing each part's share. Use a line chart when individual values matter more.
- Start the value axis at zero.
- Do not overlap areas beyond two series. Use stacked area instead, or lines.
- Limit stacked series to about 5 to 6 at most. Fewer reads better: a dominant series plus two or three others. Put the largest or most important series at the bottom. Order the legend like the stack.
- Use a 0 to 100% axis to show relative contribution.
- Where areas overlap, use low-opacity fills so overlaps stay visible (one source uses 10%).

### 4.4 Pie and donut
- Pie and donut show part-to-whole only. Slices must sum to 100%, and any "other" must be included.
- Use sparingly and for few slices (see D2). Beyond the limit use a bar, stacked bar or treemap.
- Never use 3-D, tilted, glossy, transparent or exploded pies. Do not use multiple pies to compare across time or groups. Use stacked or grouped bars.
- Start the first slice at 12 o'clock and go clockwise, largest to smallest, unless a natural order applies.
- Label slices directly with category, percent and, ideally, the raw value. Add a separator (about 1 to 3 px white) between slices.
- A donut's centre can carry a total or a KPI. Use one primary colour and a light grey for the remainder in progress or percent-complete donuts.
- Highlight one slice in colour and set the others to grey when calling out a single share.
- Consider a waffle chart (10 x 10, one square per percentage point) or a treemap as alternatives. They are not free of criticism (counting squares).

### 4.5 Scatter and bubble
- Scatter shows relationships, clusters and outliers. Annotate how to read it (direction, quadrants) and label only the points readers need (outliers, key cases).
- Do not give each point its own colour. Colour only to aid pattern detection.
- For overlap, see D17.
- Size bubbles by **area**, not diameter. Size cannot be negative. Add a size legend. Avoid bubbles when differences are small.
- Add a trend or fit line sparingly. Make it a little stronger than the gridlines unless it is the message.
- Readers assume correlation implies causation. Say when it does not.
- Make axes honest (see D1) and state log scales on the chart.
- Connected scatterplots show how a relationship changes over time (use instead of a dual axis). Annotate the start and end, and consider two charts if the path is tangled.

### 4.6 KPI cards, big numbers and metric displays
- Show one value with its label, unit and time scope. Never use a big number without context (a comparison, a trend, a target).
- Use size for emphasis ("more ink = more emphasis") and keep sizes consistent across the dashboard.
- Show change with a delta or comparison indicator. Colour only if semantic colour rules are met (section 7).
- Do not overload one card (icon, delta, sparkline and date together).
- Show an empty or error state rather than zero when a value is missing. State when a value does not reflect the dashboard timeframe.
- Progress bars start at zero and use a light track for the whole. Gauges need a reference point (target, average). Avoid tiny polar gauges.

### 4.7 Sparklines
- Small line charts that sit in a table row or beside a number. Strip ticks, labels, gridlines and tooltips. Mark the last point (and optionally first, high, low) and show the latest value as text.
- Scale each sparkline independently if the goal is to show shape. Say so. Use a shared scale if values must be compared.

### 4.8 Small multiples
- Use for many groups, many lines, or to avoid colour-coding groups. Use identical chart type, size, scales and axis ranges so panels compare directly.
- Order panels meaningfully (value, geography, time, alphabetical) and keep the order stable across views.
- Show all panels together without scrolling. Axes need not repeat on every panel.
- Free scales only when small series would otherwise vanish, and label this clearly.

### 4.9 Heatmaps
- Use for a numeric value across two discrete dimensions, or for large time series.
- Use one sequential hue (or a diverging scale only with a meaningful midpoint). Choose colour breaks deliberately: stepped colours can make breaks clearer, and smooth ramps are also acceptable.
- Separate cells with thin white lines, sort rows and columns logically, and show a legend that maps colour to number. Label cells when space allows.
- Calendar heatmaps show temporal patterns at the cost of exact quantity.

### 4.10 Treemaps
- Use for hierarchical or part-to-whole data where an overall picture matters more than exact comparison. Sort larger blocks top-left. Label directly. Separate groups with white outlines.
- Poor with many small segments. Combine small categories. Use a bar if precise comparison is needed.

### 4.11 Slope, dumbbell, dot plot, lollipop
- **Slope graph:** two points in time or two conditions only (or monotonic between). Label both ends, add end markers, and bottom-align text near data.
- **Dumbbell:** two dots (three at most), sorted by value or by difference.
- **Dot plot:** compact alternative to bars, with a consistent dot order. Limit to two dots per group (a dumbbell may go to three).
- **Lollipop:** lighter than bars. Prefer a zero baseline. Do not enlarge dots enough to distort length.

### 4.12 Histograms and distributions
- Histogram bars touch (continuous scale), use equal bins, never omit empty bins, and start at zero. Choose the bin width deliberately (it changes the shape) and let users adjust it if interactive. Use a single colour.
- Overlaid distributions: use transparency, or a frequency polygon (about 3 at most), or a ridgeline.
- Box plots suit summary statistics and unimodal data. Define each mark (e.g., 10th and 90th percentile). Violin plots need many points. Strip and beeswarm plots avoid overlap and need annotation of outliers.
- Fan charts and confidence intervals: darkest at the central estimate, lighter outward.

### 4.13 Waterfall, Sankey, funnel, Gantt, timelines
- **Waterfall:** misunderstood by many readers. Consider a bar, line or stacked chart first. Label additions and subtractions and mark totals.
- **Sankey:** flow width encodes quantity. Avoid overlapping flows. It shows where resources go, not how much in precise terms.
- **Funnel:** ordered stages with drop-off.
- **Gantt:** label the assignee beside the bar and put dates in tooltips.
- **Timelines:** run left to right, keep text short, and annotate key events.

### 4.14 Combination charts and dual axes
- Combine charts only when it adds context without hurting readability. All series on shared axes need shared units.
- See D7 for dual axes. Prefer panels, indexing (base = 100) or a connected scatterplot.

---

## 5. Axes, scales, baselines, gridlines, ordering

- **Baselines.** Bars, columns, histograms and area charts start at zero. For lines, scatter and dots see D1. Whatever the choice, **make a truncated axis visible**: label the lowest value, break the axis, or remove the strong baseline.
- **Honest scales.** Use equal intervals. Time runs left to right. Avoid inverting axes unless they are clearly labelled. Use log scales with care for general audiences, and label them on the chart.
- **Comparable charts share scales.** Use the same axis ranges and start and end points for charts the reader will compare, and place them side by side.
- **Tick intervals.** Use familiar steps (1, 2, 5, 10 multiples; 0, 5, 10). Extend the axis slightly beyond the highest value. Do not use odd increments. Skip labels at regular intervals instead of crowding. Prefer horizontal labels: skip, abbreviate or wrap before rotating. Keep a minimum gap between labels (at least about 16 px on screen, per one source).
- **Gridlines.** Light, thin and few (roughly 5 is a common rule of thumb). Gridlines and axis lines are secondary to the data. Remove them when values are labelled directly. Mark meaningful thresholds (e.g. zero) with a stronger line.
- **Axis text.** Horizontal where possible. Right-align y labels (one source left-aligns them) and centre x labels on the tick or bar. De-emphasize with smaller size or lighter tone, but keep contrast sufficient.
- **Axis titles.** See D8. At minimum, units must appear once (in the subtitle, an axis label or tick labels).
- **Aspect ratio.** No universal rule. Make time series wider than tall. Scatter may be square. A common line-chart target is about 2:1 and consistent across a dashboard.
- **Ordering.** Sort by value unless a natural order exists. Keep category order identical across related charts. For demographic groups, do not default to data order or lead with the dominant group. Order by the study focus, the story, a quantitative relationship, or let users choose.
- **Reference lines and events** must be placed precisely (e.g. mid-year between year ticks).

---

## 6. Titles, labels, legends, annotations, sources

**Titles and subtitles**
- Lead with the finding where the audience and format allow ("Labor force participation has declined for men and risen for women"). Otherwise use a short, descriptive title that states the question the data answers.
- Keep titles short and in active voice. Left-align titles with the plot area. Capitalization: see D14.
- The subtitle gives what is shown: measure, units, time period, geography, frequency. Put units and scale words ("Trillions of dollars") in the subtitle rather than as all the zeros.
- A chart should make sense out of context: title, labels, legend and notes should tell the story if the chart is copied elsewhere.
- Use dynamic fields in interactive titles so date ranges, filters and metrics stay current.

**Labels**
- Direct labels are preferred (see D5). Place them close to the data, aligned and evenly spaced, and avoid overlap.
- Label key points only (first, last, high, low, outliers, events). Do not label everything.
- Use plain-language labels, not code names. Define unusual terms and abbreviations, and keep abbreviations conventional.
- Repeat units rarely: once in the subtitle or axis label is enough.

**Legends**
- Use a legend only when more than one series needs decoding and direct labels do not fit. A single series needs no legend.
- Match legend order to data or stack order. Place it near the title or the plot, and keep it short. Legend markers should match the mark (line segment for lines, circle for scatter).
- A legend alone fails colour-blind and screen-reader users. Pair it with direct labels, shapes or tooltips.

**Annotations**
- Annotations explain the chart: how to read it, the main takeaway, outliers, thresholds, events, and breaks in method. Keep them concise. On static charts, limit them. On interactive charts, more are acceptable.
- Explain outliers. They may be a finding or an error.
- Use reference lines for targets, averages and events.

**Source, notes and metadata**
- Every chart and table needs a source line with the publication or dataset, agency or authors, and date (and a link for digital). Say "Authors' analysis" for your own.
- Notes cover methodology, definitions of acronyms, sample sizes and caveats, geographic unit, and what was excluded or estimated.
- Show the last-updated or collection date for data that changes.
- Number figures and tables, and refer to them in the text, placed immediately after the paragraph that cites them.
- For web charts, consider a brand or attribution tagline (one source adds a logo line to every web chart) so the source travels when the chart is copied.

---

## 7. Color

### 7.1 Palette types and their jobs

| Type | Use for | How |
|---|---|---|
| **Categorical** | Unordered groups | Distinct hues of similar lightness and saturation. No hue should look stronger or imply rank. |
| **Sequential** | Ordered or continuous magnitude | One hue (or a perceptually uniform multi-hue ramp) from light (low) to dark (high). Label the extremes and at least one interval. |
| **Diverging** | Values on both sides of a meaningful midpoint | Two sequential ramps meeting at a neutral light midpoint. Label the midpoint. |
| **Single colour** | One series, one message | One colour, or the highlight colour on grey. |
| **Semantic / status** | Good, neutral, bad, warning | Defined roles, used consistently, never as the only cue (see D11). |
| **Neutral** | Text, gridlines, axes, backgrounds, context data | Greys with a clear tonal range. |
| **Highlight** | The element the reader must see | One accent colour on neutral surroundings. |

### 7.2 Principles
1. **Start grey, then add colour with a purpose.** Colour is among the strongest visual cues, so spend it on the message. A single dominant colour signalling the data is a robust default.
2. **Use as few colours as the task needs** (see D3). More colours add noise and cognitive load. If you need more categories, group them, use small multiples, or let users filter.
3. **Same variable, same colour, everywhere.** Do not reuse a colour for a different variable. Do not use different hues for elements of the same category, because that implies a false pattern.
4. **Encode magnitude with lightness, not hue.** Lightness differences survive colour-vision deficiency. Use varied hues for categories. Graduated light-to-dark palettes should not encode unordered categories (they imply a ranking), and demographic groups should not get graduated palettes.
5. **Highlight against neutral.** Colour the focus; mute the context to grey. Avoid yellow on white for important marks. Use yellow sparingly as a highlight.
6. **Separate adjacent colours.** Add thin gaps or keylines between touching segments, especially where adjacent categorical colours do not reach 3:1 contrast with each other.
7. **Prefer perceptually uniform ramps** (viridis-family style) over rainbow or kinked multi-hue scales. Use stepped bins for choropleths and heatmaps where classification helps, and keep the number of classes small (RADx caps a single-colour ramp at five shades).
8. **Meaning is cultural.** Red, green and blue carry different meanings across audiences and domains. Test meaning with the audience and avoid emotive colours for sensitive or fear-prone topics.
9. **Avoid stereotype colours.** Do not use baby pink and blue for gender, skin-tone colours for racial groups, or colours that signal a group by association. Use neutral hues, and small multiples rather than colour to separate demographic groups.
10. **Overlap.** Use semi-transparent fills for overlapping areas and distributions (sources range from 10% for area fills to 50% for points), and outlined, semi-transparent points for overlapping dots (see D17).
11. **Light and dark modes** need separate token sets: on dark backgrounds, higher values read brighter, and the darkest ramp step must not vanish into the background.
12. **Print and projectors.** Check greyscale conversion. Saturated colours can shift on print. Bright rooms wash out light colours.

### 7.3 Contrast and colour-vision deficiency
- Text: at least 4.5:1 (WCAG AA), or 3:1 for large text. Chart graphics (marks, lines, bars, UI states) need at least 3:1 against the background. Aim for 3:1 between adjacent categorical colours where possible.
- Red-green deficiency affects about 7% of US men and about 0.4% of US women (figures from the Baltimore guide), so never rely on hue alone. Red-green, blue-purple, purple-pink, orange-red, and some light-green on white are common problem pairs. Blue with orange is among the safest mixes.
- Add a second channel: direct labels, position, shape, texture or icons (see D6).
- Test every palette in a colour-vision simulator and in greyscale. A chart should still be understandable in black and white.
- Text on coloured marks should be black or white, whichever contrasts.

### 7.4 Semantic colour
- Define good, neutral, bad and warning roles once, and use them consistently. Keep semantic colours out of categorical palettes.
- Do not use red for positive or "go" conditions.
- Always add an icon, label or sign (+/-) so meaning does not rest on hue. See D11 for red/green.
- Neutral hues for data with no good or bad valence.

---

## 8. Typography

- **Use one type family across charts, with a clear hierarchy.** Differentiate roles by size, weight and tone, not by adding typefaces. Common roles: title, subtitle, axis title, tick/axis label, data label, legend, annotation, source/notes.
- **Hierarchy pattern.** Title largest and strongest, then subtitle, then labels, then source/notes smallest. Keep the same role at the same size across a family of charts.
- **Size.** Text must stay legible at the size it is displayed. Minimums depend on medium: see D9. Do not shrink text to fit. Abbreviate or restructure labels instead.
- **Alignment.** Left-align titles with the plot. Right-align y labels and numbers. In tables, left-align text and right-align numbers. Do not centre table headers.
- **Orientation.** Use horizontal text. Avoid rotating axis labels (one source rotates long labels 45° as a last resort).
- **Weight and style.** Use bold sparingly (title, key callouts, one or two emphasized items). Avoid italic and underline for decoration. Use "more ink = more emphasis" deliberately, such as larger type for a KPI, small type to de-emphasize.
- **Text colour.** Dark neutral on light backgrounds, with sufficient contrast. De-emphasize axes with lighter tone, but keep contrast adequate.
- **Numerals.** Prefer fonts with lining, tabular figures so numbers align in columns.
- **Case.** Sentence case for most text (see D14). All caps sparingly, such as short labels or figure numbers.
- **Scale with the medium.** Specify sizes per medium (print points; web pixels), and let sizes change at breakpoints rather than scaling continuously.
- **Choose a clear sans for chart text** where the environment allows, with a safe fallback that exists on every platform. Chart text should relate to the document text hierarchy around it.

---

## 9. Layout and dashboards

**Dashboard purpose**
- Be explicit about the dashboard type: **operational** (monitoring predefined questions in near real time, simple charts), **analytical/exploratory** (trends, why, what-if), or **presentation** (a few headline metrics with dynamic headlines). Dashboards are not data stories. Use a story format for key findings.
- Build a dashboard for fast use: the most important information at a glance on one screen.

**Hierarchy and arrangement**
- Place the most important or summary content at the top and top-left (readers scan left-to-right and top-to-bottom). Increase detail down the page. Put key KPI cards along the top.
- Group related charts together and compare-able charts side by side with the same scales. Matching colours can replace a legend between adjacent charts.
- Follow the overview, then detail pattern: aggregated KPI, then trend, then breakdown, then granular view.
- Keep the number of elements per view limited (about 7 to 10 data elements at most). If a view feels crowded, split it into two simple charts rather than one overloaded one.
- Do not nest cards or place charts on busy backgrounds.

**Spacing and grid**
- Use a grid and consistent spacing between all elements. More space between unrelated items, less between related ones. White space groups content and reinforces hierarchy.
- Charts of equal importance share the same size and structure. Match chart size to its place in the visual hierarchy.
- Keep a consistent frame: header (title, logo), filter/interaction area, visualization area and footer (source, navigation).
- Borders and shadows are optional. Use whitespace first, and use panel margins or subtle separation when needed.

**Size and responsiveness**
- Design for the target viewport and test it. Fixed canvas sizes differ across sources (BBC Audiences uses 944x600 for a laptop dashboard and RADx uses 1000x750), so choose one per product and avoid scroll bars within a dashboard.
- Compared charts and small-multiple sets should be visible together without scrolling.
- On small screens: simplify. Show fewer bars or series, drop secondary elements, move legends below or above the plot, annotate highs and lows, and keep titles and values from being hidden. Do not put key points off-screen.
- On large screens: widen bars or extend the period, but do not add clutter.

---

## 10. Interaction and motion

- **Static first.** The chart must communicate its message without interaction. Do not make users hover to understand the point, and do not require interaction for critical information (see D16).
- **Tooltips** reveal precise values, categories and dates. Keep them short, readable and consistent in order with the legend or stack. They must also be reachable by keyboard and screen reader and by tap on touch devices.
- **Hover and focus.** Highlight the item and fade or mute others. Keep the state change obvious and not colour-only.
- **Filters and controls.** Offer filters, sorting, bin-size and rolling-average controls where they help. Do not let interaction produce no visible change.
- **Drill-down.** Allow detail without losing context. Keep chart order stable across interactive views to avoid disruption.
- **Zoom and pan** for dense scatter or time series, with a reset control.
- **Legends can be interactive:** select to isolate a series, hover to mute others.
- **Selection.** Show a clear selected state and let users deselect.
- **Motion** should be purposeful, not decorative: stage one thing at a time, keep mappings consistent, and group objects moving together. Let users turn animation off, pause it or change its speed. Avoid flashing or strobing effects, which can trigger seizures in photosensitive people.
- **Search and download.** Let users search for their own place or group (weigh privacy). Provide data download and alternative views.
- **States.** Design loading (skeleton), empty ("no data" with a next step) and error states. Never render an empty chart.

---

## 11. Accessibility and inclusive, equitable design

### 11.1 Accessibility baseline
- Meet WCAG 2.0 or 2.1 AA (and Section 508 where required). Test manually. Automated checks only verify presence of attributes.
- **Colour:** see section 7.3. Never colour alone.
- **Text alternatives:** give every chart alt text with chart type, data type (axes), and the main takeaway (trend, highest and lowest). Keep short alt text brief (Urban: under 160 is ideal; CFPB: no more than 250). Provide a longer description for complex charts. Write alt text while building. Decorative images get empty alt text.
- **Alternative formats:** provide a data table or downloadable data (CSV/Excel) next to every chart, plus a plain-text summary of trends. A data table is not a narrative.
- **Hide the SVG chart** from assistive technology (aria-hidden) and supply a text equivalent instead.
- **Keyboard and screen readers:** all interactive elements reachable in a logical order, with visible focus and announced changes. States need at least 3:1 contrast and must not rely on colour alone.
- **Text size and zoom:** support zoom and scaling without loss of function.
- **Tables:** no merged cells, blank rows or columns, or spanner headings where strict accessibility is required. Every column has its own heading.
- **Cognitive and learning needs:** plain language, short sentences, no idioms, consistent layout, fewer icons and chart types. Respect low-vision, hearing, motor and neurodivergent users. Provide transcripts or subtitles for audio and animated content.

### 11.2 Inclusive and equitable practice
- **Treat data as human-made, not neutral.** Examine how data were generated, who is included or missing, whose voices are absent, and who benefits or is harmed. Do this before visualizing, not as a last-minute fix.
- **Engage communities early.** Share results with the people the data describe before release, credit contributors, and consider reviewers' compensation.
- **Language.** Use people-first, non-dehumanising terms ("people in prison", not "inmates"; "Black residents", not "Blacks"). Ask communities for preferred terms. If you relabel survey categories, say so. Avoid "Other" for people. Alternatives: "Another race", "Identity not listed", "People identifying as other or multiple races".
- **Representation.** Disaggregate where you can and say who is missing. Do not lump groups in ways that hide big differences. State which groups were dropped and why. Decide deliberately whether race or gender variables belong in the visual.
- **Ordering and framing.** Do not always put the majority group first. Avoid deficit framing (comparing every group to the best-performing group). Name systems and context in titles and annotations rather than implying individual fault. Use small multiples or historical context where needed.
- **Colours and icons.** Avoid stereotype-reinforcing colours and icons. Use varied, dignified depictions. Scale icons without distorting data.
- **Uncertainty and small samples.** Show uncertainty, especially for small subgroups. Say when a sample is too small to show.
- **Privacy.** Small geographies and disaggregated data can expose people. Weigh detail against harm.
- **Accountable process.** Codify equity checks (a checklist at every stage), diversify the team and reviewers, and revisit norms regularly.

---

## 12. Numbers, text and language

- **Precision.** Show only the precision the audience needs. Round large numbers, and use tables where precision matters. Do not add false precision. One or two decimal places may be needed so that percentages sum to 100.
- **Abbreviations.** Use K, M, B for thousands, millions, billions (and note that "billion" differs internationally). Keep a small, consistent scheme and avoid forms like "$1.001k".
- **Separators and symbols.** Thousands separators, % signs, currency symbols, and +/- on change values. Use rank notation such as #1, #2 where helpful.
- **Dates and times.** Use an unambiguous format (for example year-month-day or "10 Apr"), abbreviated weekdays and months, and consistent time zone and clock. Abbreviate years on tight axes ('90, '95).
- **Units.** State units once, near the title or axis. Include a time reference.
- **Scale words** in the subtitle ("millions of dollars") rather than long strings of zeros.
- **Plain language.** Active voice, short sentences, no jargon. Define unavoidable terms. Re-map code values to human labels ("iPlayer", not a system name).
- **Percentages.** Show raw value with percent where useful. Note when rounding means totals do not sum to 100.
- **Log scales and indices** are labelled on the chart.
- **Consistency.** The same number format for the same measure across charts and text.
- **Writing for interfaces.** Short, consistent labels, parallel structure in controls, sentence case.

---

## 13. Maps

- **Use a map only if geography matters to the story.** If it does not, a bar chart is usually clearer, since land area misrepresents people, and colour comparisons are weaker than length.
- **Choropleths** show rates or ratios, not raw totals (large areas dominate). Use a sequential single-hue ramp (or diverging with a labelled midpoint), a small number of bins (RADx caps a single-colour ramp at five shades), a neutral light grey for "no data", and a legend that explains the bins.
- **Alternatives when area misleads:** tile or hex grid (equal visual weight), proportional symbols for counts, cartograms, dot density.
- **Bubble maps:** size by value (or class sizes defined in the legend if the range is huge). **Heat maps** are for truly continuous surfaces, not for counts by region.
- **Be explicit about the geographic unit** and whether units were aggregated, and about the projection where it matters (for example Albers Equal Area for US maps in print).
- **Do not omit territories** or groups that belong in the picture. Be careful with disputed borders.
- **Keep it light.** Light outlines, flat fills, minimal labels, accurate (not stylised) boundaries, and colour rather than lines to separate areas.
- **Framing matters.** How locations are mapped (for example crime sites vs percentages incarcerated) shapes emotion and bias.
- **Interactive maps:** zoom and pan, tooltips, search, attribution as required by tile providers. Use a static map when the story is simple.

---

## 14. Tables

- **Use a table when** exact values, lookup or mixed units matter, or when there are many variables and categories.
- **Layout.** Left-align text and right-align numbers (decimal-align where possible). Do not centre headers. Keep column widths similar. Order rows and columns logically (alphabetical only if no natural order, or by value). Show totals clearly (for example a bold first row).
- **Rules.** Use light horizontal rules or spacing to guide the eye. Avoid heavy borders and dense gridlines. For row striping see D13.
- **Headings and notes.** Every table has a numbered title, a source and notes. Define symbols (asterisk for significance, dash for missing, caret for masked or suppressed values). Use superscript letters for cell notes.
- **Make tables visual** where it helps (icons, shading, sparklines, small bars) without hurting scanability. Colour-coded cells need non-colour cues.
- **Size.** Show the table without scrolling where possible. For long tables on the web, add scrolling, search and sort.
- **Accessible:** simple structure, no merged cells, every column headed.
- **Provide a table as the accessible equivalent of a chart.**

---

## 15. Storytelling and communication

- **Start with the story and the action.** Know the one-sentence message before you chart.
- **Use findings-based titles and annotations** to direct attention. Colour-link text and chart (colour a word in the title to match its series).
- **Narrative order.** On dashboards, put primary charts before secondary ones and summary before detail. Annotate patterns, events and turning points.
- **Pair data with human context.** Quotes, photos or illustrations (with consent and no harm), "near and far" (overall metrics plus individual cases), and plain-language ratios ("one in four").
- **Positive, solution-oriented framing** where evidence supports it. Tragic or apocalyptic imagery may prompt immediate engagement without a lasting effect (Monash, on climate communication).
- **Infographics and stories** may bend some chart rules for a single data point or opinion. Keep accuracy and sourcing.
- **Dashboards mainly monitor; stories and infographics focus on explanation.** Use a story format for key findings.
- **Match the visual to the channel.** Static, plain graphics travel better on social media than interactive charts.
- **End with implications or recommendations** when the audience needs to act.
- **Iterate with the audience.** Check what draws attention first, what they think it shows, and whether it seems credible.

---

## 16. Ethics, uncertainty and privacy

- **Do not mislead.** No truncated bars, no exaggerating axes, no misleading chart types, no decorative distortion, no 3-D that skews perception, no dual axes (except one quantity in two units, D7). Keep proportions and scales honest.
- **Show uncertainty.** Use error bars, confidence bands, fan charts or distribution charts, and say whether uncertainty is sampling error or data imprecision. Define terms for lay audiences.
- **Do not hide what you excluded.** State excluded, null and missing data and how many points were left out. Show estimated or forecast values distinctly and label them.
- **Cite and link to the source.** State caveats and inconsistencies.
- **Correlation is not causation.** Say so where readers might assume it.
- **Do not let data speak for itself.** Provide the context that prevents misreading. Check whether a chart would lead to the right conclusion if seen alone (for example on social media).
- **Anticipate misuse.** Where media may repurpose a visual, give context or correspond with the outlet.
- **Representation and privacy:** see section 11.2.
- **Attribution and licensing:** follow map and data attribution terms.

---

## 17. Brand principles (palettes and typefaces)

This section replaces any organization-specific colour and font rules with the principles the sources share.

### 17.1 What makes a strong brand palette for data visualization
1. **Small and role-based.** A brand data palette is a small set of main colours (often about three to six main colours) with defined roles. Supporting colours, neutrals and highlights are separate tiers. Do not use every available colour.
2. **Tiers.** Core colours first, supporting colours when more are needed, tints or lighter variants only after the main supporting colour is present, and sparing alternative sets for special semantic cases (for example elections or defined group colours).
3. **Built for data, not just identity.** Brand palettes made for logos and hero imagery often fail in charts: they may not be distinguishable for colour-blind readers or at thin lines and small points. Extend the brand hues by adjusting hue, saturation and lightness so categories separate clearly.
4. **Tint and shade ramps.** Give each hue a graded ramp (for example eight to ten steps) so sequential and diverging scales and status backgrounds can be built from the same family. A chart still uses only the number of bins or classes it needs (see section 7).
5. **Separate semantic and categorical sets.** Keep good/neutral/bad colours out of the categorical palette, and give each a light background and darker text variant.
6. **Accessible by construction.** Check contrast (3:1 for graphics, 4.5:1 for text), colour-vision safety and greyscale before adopting a palette. Adjust a brand colour if it fails (for example use a darker variant for headings) while keeping its lineage.
7. **One accent for emphasis.** A single brand accent on neutrals is a strong way to highlight the organization or the focus data.
8. **Fixed order and fixed meaning.** Assign colours to categories in a fixed order, and keep recurring categories on the same colour across all outputs.
9. **Variants for context.** Provide light-background and dark-background sets, and print-safe versions, and a reduced set for mid-grey backgrounds.
10. **Express as tokens** (named values) separate from border and text tokens, and provide them in the tools staff use (templates, palette files, themes).
11. **Test and document.** Test all combinations, document the test tools, and explain which palette to use for which task.
12. **Allow sanctioned exceptions.** Campaign or product palettes are acceptable if contrast and distinctness requirements are met.

### 17.2 What makes strong brand typefaces and type systems for data visualization
1. **One versatile family, few weights.** A clear, widely available sans-serif family in a limited range of weights serves most chart text.
2. **A neutral text face, optionally a distinctive display face.** If a brand uses a distinctive display face, restrict it to headlines and prominent numbers and pair it with a neutral face for labels, legends, axes and sources.
3. **Fallbacks.** Specify safe fallback faces that exist on every platform, so small teams and other tools produce on-brand charts.
4. **Defined roles with fixed sizes and weights.** Title, subtitle, axis title, tick label, data label, legend, annotation and source each get a size, weight, case and colour. Keep roles consistent across outputs.
5. **Legibility first.** Avoid faces so condensed or so bold that letters merge at small sizes. Use condensed weights only for dense labels. Tabular, lining numerals help alignment.
6. **Align with the surrounding hierarchy.** Chart text sizes should relate to the document or page text so relative relationships hold when absolute sizes change.
7. **Differentiate content from interface where useful.** Some systems set chart text in a different face from the UI to separate content from chrome. Choose deliberately.
8. **Do not over-style.** Avoid decorative faces and heavy use of bold, italic and underline.

### 17.3 Brand elements around the chart
- Put the logo in a consistent corner or footer position, aligned to the baseline of the last source line. Remove or adapt it where funders or partners require.
- Use a consistent frame and structure (title, subtitle, notes, source) so charts feel like a family, and so copied charts still carry attribution.
- Keep brand consistency from slipping into decoration: the data stays the most prominent element.
- Publish one set of guidelines with templates in the tools staff already use (spreadsheet, BI tool, slide, design tool, code package) and a one-page cheat sheet.

---

## 18. Pre-publication checklist

**Purpose**
- [ ] One question and one message. A chart is the right format.
- [ ] Simplifying did not remove context, uncertainty, caveats or equity-relevant detail (D15).
- [ ] The title states the finding or question, and a subtitle gives measure, units, period and geography.
- [ ] Source, date, notes and caveats are present. Estimates and forecasts are labelled.

**Chart choice and structure**
- [ ] The chart type matches the relationship, and the audience can read it.
- [ ] Bars and areas start at zero. Any truncated axis is visibly marked (D1).
- [ ] Category counts, slice counts, line counts and colour counts are within the limits (D2, D3 and D4), or grouped or split into small multiples.
- [ ] Order is deliberate (sorted, natural, or demographically considered).
- [ ] No 3-D, no shadows, no exploded pies, no dual axes (except one quantity in two units, D7).
- [ ] Stacked bars have about 3 to 5 segments and are not used to show how parts change over time (D10).
- [ ] Bars are clearly wider than the gaps between them (D18).
- [ ] Overlapping scatter points are semi-transparent and outlined (D17).

**Labels and text**
- [ ] Direct labels where possible. A legend only when needed, in data order (D5).
- [ ] An axis or axis title is removed only when direct labels and a stated unit make it redundant. Gridlines are light and few (D8).
- [ ] All text is horizontal and above the minimum size for the medium (D9). Hierarchy is clear.
- [ ] Abbreviations are defined. Numbers use consistent rounding, units and separators.
- [ ] Language is plain and people-first. Titles and labels use sentence case (D14).

**Colour and accessibility**
- [ ] Grey is used only for context, "other", "unknown" and unfilled portions, with one accent for emphasis (D12). The same variable uses the same colour everywhere.
- [ ] Contrast is at least 4.5:1 for text and 3:1 for graphics. Passes a colour-vision simulation and greyscale.
- [ ] Meaning is never carried by colour alone: every series has at least one non-colour cue (D6), and red and green are never the only good-or-bad signal (D11).
- [ ] Alt text is written. A data table or data download is provided. Interactive elements work by keyboard.
- [ ] The static view tells the main story. Interaction is supplementary, and animation is user-controllable with no strobing (D16).

**Equity and ethics**
- [ ] Data provenance, missing groups and small samples are noted.
- [ ] Group order, terms, colours and icons were reviewed for bias and stereotype.
- [ ] Uncertainty is shown where it matters. Privacy risk from small cells is weighed.

**Maps and tables**
- [ ] Maps show rates, not raw totals, and are used only when geography matters.
- [ ] Tables have a numbered title, source and notes, define their symbols, and use light rules rather than zebra striping (D13).

**Dashboards and layout**
- [ ] The most important content is top-left and summary-first. Related charts are adjacent with shared scales.
- [ ] The layout is tested on target devices and zoom levels. No scrolling is needed to compare.
- [ ] Spacing is consistent, with equal-importance charts equal in size.

**Brand**
- [ ] The palette and type system come from the sanctioned, accessibility-checked set. Logo and attribution are placed per the frame.

---

## 19. Discussion: Resolving contradictions in the sources

The sources agree on most things, but eighteen topics split them in ways that change what the guide should say. This section takes each in turn. For every topic it gives the **recommendation** first (the default the guide applies), then a brief account of **the conflict**, then **how the recommendation resolves it**.

How the recommendations were chosen:
- **Accuracy and honesty come first.** Where a position could make a chart mislead, the recommendation takes the safer one.
- **Accessibility is a constraint, not a preference.** Where a position fails colour-blind, low-vision or screen-reader users, it is replaced or paired with a redundant cue.
- **Majority view wins when the reasoning is equal.** Where sources differ only in a threshold, the recommendation sits in the range most sources share.
- **Split by cause where possible.** Many apparent contradictions come from different media, chart sizes or audiences. Where that is the case, the recommendation separates them rather than picking a winner.

All eighteen recommendations have been reviewed and confirmed as the guide's defaults. Teams may still deviate on purpose where a specific context requires it, but the defaults below are the standard the rest of the guide applies.

### D1. Zero baseline for line, scatter, dot and area charts

**Recommendation.** Bars, columns, histograms and area charts always start at zero. Line and scatter charts may use a non-zero range only when the truncation is made visible (label the lowest value, break the axis, or remove the strong baseline), and never to make a small difference look large.

**The conflict.** Every source requires zero for bars. They split on lines and scatter. Strict sources require zero for lines too (CFPB, U.S. Web Design System, AWS Cloudscape, Sprout Social, eBay), and Salesforce and CMU require it for scatter axes. Permissive sources allow a truncated range (Urban Institute, Google Material, The Economist, Tractie, London City Intelligence, BBC Audiences for connected scatterplots, and Sunlight for scatter). Monash goes further and recommends narrowing the vertical range to emphasize the rate of change. Apple treats even the bar baseline as context-dependent.

**How the recommendation resolves it.** Zero matters most where length encodes the value, which is why every source agrees on bars and area. Lines and scatter encode by position, so the shape of change can matter more than the distance from zero. The recommendation keeps the universal bar rule and meets the strict camp's real concern, which is exaggeration, by requiring the truncation to be visible. It does not adopt Monash's "narrow the range" approach as a default, because that is a persuasive choice that can overstate change.

### D2. Pie and donut charts

**Recommendation.** Prefer bars. Where a pie or donut is used, keep it to 2 to 3 slices ideally and 5 at most, with slices summing to 100%. Never use 3-D, tilted or exploded pies, or several pies to compare.

**The conflict.** Stephen Few, GitLab and Mailchimp say to avoid pies, with narrow exceptions (GitLab allows a pie for two values "if you must", and Few concedes one narrow use). The rest allow them with different caps: 2 to 3 (BBC Audiences, Adobe's ideal, CMU, Sunlight; RADx says 1 to 2, or 3 at most in some cases), 4 (Cato, The Economist, Urban), 5 (Salesforce, CFPB, AWS, Aviva, Sprout Social, Kraft Heinz), 6 (Elastic) and 7 (Datadog). Preferred alternatives also differ: treemap (Baltimore), donut instead of pie (Liferay), waffle (Justice Innovation Lab) and bars (Few and others).

**How the recommendation resolves it.** All the positions rest on the same fact: people judge angle and area poorly, and accuracy falls with each added slice. The caps cluster around 4 to 5, so the guide treats 5 as the hard limit and 2 to 3 as the ideal, which honours the stricter sources. Making bars the default honours the "avoid" camp for any comparison. The guide does not rank treemap, donut and waffle as alternatives because the sources split, so it leaves the choice to the chart-selection table.

### D3. Maximum categorical colours

**Recommendation.** Use about 5 categorical colours in a single chart. A palette may hold up to about 8 vetted colours. Beyond 5 in one chart, group categories, use small multiples or let users filter.

**The conflict.** Per-chart limits range from 3 (Justice Innovation Lab, plus grey) and 4 (Cato) through 5 (UNHCR, Salesforce, Tractie), 6 (Adobe), "fewer than 7" (Urban) and 7 (MinnPost), up to 10 at most (Pearson). Palette sizes run higher: 8 colours (Tractie, Michelin) and 10 (Twilio, London), although London says fewer colours are better.

**How the recommendation resolves it.** The sources mix two different numbers: how many colours the eye can tell apart in one chart, and how many colours a palette supplies. The first is limited by perception and short-term memory (Salesforce cites five items), and the second can be larger so that different charts can draw on a wider set. The guide sets 5 for the first and about 8 for the second, which sits within the ranges of the sources that make the distinction.

### D4. Maximum lines in a line chart

**Recommendation.** Use up to about 4 coloured lines. Up to 6 is acceptable only if the rest are thin grey context lines. Beyond that, use small multiples or sparklines.

**The conflict.** Caps range from 2 (Cato, for trend comparison) and 3 (eBay's default) through 4 (Salesforce, Shopify, Kraft Heinz) and 5 (RADx, Baltimore, CFPB, Urban's "5 to 6") to 6 (Adobe, Kraft Heinz's "never more") and 8 or more (Google Material).

**How the recommendation resolves it.** Most of the spread comes from what is being counted. Urban ("Start With Gray") allows more lines when most are muted, RADx allows more when the lines overlap little, and Kraft Heinz suggests greying out context lines. Counting only the coloured, emphasized lines reconciles the low caps with the high ones, because grey context lines do not compete for attention.

### D5. Direct labels vs legends

**Recommendation.** Label directly wherever it fits. Use a legend as a fallback, in data or stack order. Never rely on a legend alone.

**The conflict.** Most sources prefer direct labels (BBC, Urban, Justice Innovation Lab, Monash, CMU, London), and Pearson says to label everything possible and treat keys as additional. Others require or prefer legends in certain cases: Adobe for line and area charts (and for donuts, though it notes direct labels are often easier), Aviva for pies, Dell and Shopify for multi-series charts, Red Hat when there is no room for axis names, Cato at the bottom for 2 to 4 categories, and Material for dense charts.

**How the recommendation resolves it.** The sources agree legends add lookup effort and fail colour-blind and screen-reader users when used alone (Tractie, CMU). They disagree on whether a legend can ever stand in for labels. The fallback rule satisfies the "legend required" cases where direct labels do not fit, while keeping direct labels as the first choice and protecting accessibility.

### D6. Redundant (non-colour) encoding for series

**Recommendation.** Every series must be distinguishable by at least one non-colour cue. Use direct labels first, then dash style or markers for lines, and patterns for areas only where nothing else works.

**The conflict.** Several sources recommend extra cues: markers on lines (RADx, eBay), dashes and markers (U.S. Web Design System), dashes, markers and thickness (Visma), at least two differentiators (Justice Innovation Lab), and patterns and shapes (Liferay, Material, Apple, Tractie, Twilio). Others discourage them. Adobe says not to use shapes or line types to distinguish series because of cognitive load and little accessibility gain. Pearson avoids patterns except for missing, uncertain or projected data (it prefers distinct symbols and line thickness). Urban omits markers on long series.

**How the recommendation resolves it.** The sources agree that colour alone is not enough. They disagree about which cue. Adobe's objection is to shapes and line types as the main way of telling many series apart, and direct labels avoid that. Pearson's objection is to busy patterns, so patterns are limited to cases with no alternative. Adobe itself accepts dashes to separate actual from predicted data, so dashes remain available for that. Markers are limited to sparse data and key points, in line with Urban.

### D7. Dual-axis charts

**Recommendation.** Avoid dual axes. The only default exception is one quantity shown in two units (for example Fahrenheit and Celsius). Use panels, indexing (base 100) or a connected scatterplot instead.

**The conflict.** RADx ("no dual y-axes with differing scales"), Justice Innovation Lab (no second axis), Urban (avoid, with two exceptions) and Elastic (allowed but discouraged) argue against them. The Economist allows "double-scale" charts under rules (aligned zero lines, axis colours that match their series, no forcing a correlation). UNHCR shows a column-plus-line example and Orange offers a bar-plus-line combination.

**How the recommendation resolves it.** The Economist's permission is conditional and tells authors to panel or index the data when the rules cannot be met. So the practical gap is small: the permissive position still points to the alternatives in hard cases. Defaulting to the alternatives avoids the usual failure (misaligned scales and implied correlation) without banning a documented exception.

### D8. Removing axes, axis titles and gridlines

**Recommendation.** Remove an axis or axis title only when direct labels and a stated unit make it redundant. Otherwise keep labelled axes. Keep gridlines light, few and secondary, and state units once.

**The conflict.** Minimalist sources remove them: BBC (no axis lines, ticks or axis titles by default, though it keeps light horizontal gridlines), Justice Innovation Lab (no y-axis title needed, no gridlines unless necessary), Material, Monash and MinnPost (axis units and labels may be left off if a caption describes them). Others require them: Pearson (always display both axes, with clear labels for numerical axes), Government of Canada (label both axes with units), and UNHCR and Monash (axis titles for readability). Cato and RADx list axis titles and labels as standard elements of their chart templates.

**How the recommendation resolves it.** The minimalists assume values are labelled directly, so the axis is redundant. Pearson's concern is readers (younger readers, people with cognitive disabilities) who rely on axes to read values. A conditional rule serves both: remove the axis when the values are already readable some other way, and keep it when they are not. The unit requirement protects the one thing every source needs.

### D9. Minimum text size

**Recommendation.** Set minimums by medium. On screen, essential text is 12 px or larger. In print, text is 8 pt or larger, with 7 pt allowed only for source and notes. Define a size for each text role.

**The conflict.** Print minimums run from 7 pt (UNHCR notes and source), through 8 pt (Urban, UNHCR labels, Dallas Morning News number labels, which are set on 9 pt leading), to 9 pt (RADx source, Baltimore labels) and 10 pt (London's smallest). Digital minimums run from 12 (Material and BBC Audiences, both in points; BBC Audiences says sizes below 12 points are hard to read, though its own axis text and subtitles are 10 pt; Red Hat axis text, 12 px) to 13 (Datadog titles, px) and 13 to 14 (Justice Innovation Lab, points). Sunlight uses 8 px for its source line and 10 px for several other roles.

**How the recommendation resolves it.** Part of the spread is the difference between print and screen, and the screen figures mix points and pixels. Within each medium the sources cluster tightly: print around 7 to 9, screen around 12 to 14. The guide takes the low end of the screen range (12, the figure BBC Audiences and Material share) and the print floor of 8 with a 7 exception. Justice Innovation Lab's 13 to 14 is stricter, and can be adopted by teams that want more margin. The recommendation does not resolve the unit ambiguity inside individual sources, so the numbers should be confirmed against the tool you use.

### D10. Stacked bars

**Recommendation.** Use stacked bars for a total plus its parts, with about 3 to 5 segments. Use grouped bars when readers need to compare segments. Do not use stacked bars to show how parts change over time.

**The conflict.** Some sources support stacked bars with limits: CMU and the U.S. Web Design System prefer them to pies, RADx prefers 3 or fewer segments per column (more are discouraged), Urban allows 5 to 6 series, and Adobe offers stacked bars alongside dodged bars (dodged when comparing the added dimension matters more than the totals). Others are sceptical: BBC Audiences rates them "easy to read 1/5" and "more often than not done wrong", Justice Innovation Lab prefers grouped bars unless the data is normalised to 100%, Cato says not to use stacked columns for time data, and Few says a line is better than a multi-panel bar display for showing change over time (his stacked example is a stacked area chart).

**How the recommendation resolves it.** RADx and Urban state the weakness explicitly (only the baseline segment shares a common baseline, so upper segments are hard to compare), and the sceptical sources imply it. The recommendation limits the segment count and sends segment-to-segment comparison to grouped bars, which answers the sceptics. It keeps stacked bars for totals, where they beat pies because length is judged better than angle.

### D11. Red and green for good and bad

**Recommendation.** Do not rely on red and green alone. Where good and bad need a colour, use a colour-vision-safe pair (blue and orange is among the safest mixes) and add an icon, label or sign. Keep the roles consistent across charts.

**The conflict.** UNHCR, Pearson (do not use red and green in the same chart, if at all possible) and Baltimore advise avoiding the pair. Government of Canada warns against the bias in red and green unless it relates to the data, eBay avoids them in part-to-whole sets, and Sprout Social bans red in bar charts. Shopify, Finastra, Kraft Heinz, RADx's indicator colours and Adobe's boolean donut use green for positive and red for negative.

**How the recommendation resolves it.** The avoiders cite colour-vision deficiency (the Baltimore guide cites about 7% of US men and 0.4% of US women) and cultural meaning. The users cite convention. Redundant cues remove the accessibility failure without discarding the convention, and the safe pair covers cases where no convention is needed. Where an audience strongly expects red and green, the pair can be used only together with the redundant cue.

### D12. Grey as a data colour

**Recommendation.** Use grey for context, "other", "unknown" and unfilled portions. Do not make grey the only colour of the focus data, and do not include it as a category colour.

**The conflict.** Most sources use grey as the main de-emphasis tool (BBC, Kraft Heinz, Cato, Monash, Urban's "Start With Gray"). Cautions come from Justice Innovation Lab (grey can be added if another colour is needed, but it may read as "less important"), Pearson (no grey inside a qualitative palette) and Urban (do not use grey for a single-group chart, since focus is lost).

**How the recommendation resolves it.** The cautions are about specific misuses, not about grey itself. Each describes a case where grey would mean "less important" when the data is important, or would blur category separation. The recommendation limits grey to roles where "less important" is exactly what is meant, so it keeps the common practice and avoids each warned-against case.

### D13. Table row striping

**Recommendation.** Separate rows with light rules or spacing. Do not use zebra striping.

**The conflict.** RADx recommends zebra stripes, and The Economist uses alternating row colours while MinnPost offers striped table styles. Shopify prohibits stripes, and Sprout Social and Baltimore advise against alternating grey rows.

**How the recommendation resolves it.** The sources give no direct accessibility rule on stripes (Pearson recommends row lines for eye-tracking, and Baltimore says alternating grey rows and busy gridlines distract), so the choice is mainly about visual noise and consistency. Stripes compete with colour used to highlight cells, whereas light rules or spacing support eye-tracking along a row (Pearson recommends row lines) without that competition. The recommendation picks one convention so tables look the same across a publication, and it can be reversed if a team prefers stripes.

### D14. Title capitalization

**Recommendation.** Use sentence case for all chart text, including titles.

**The conflict.** Most sources use sentence case (Justice Innovation Lab, Orange, UNHCR, Opower, eBay, Cloudscape, Microsoft). Urban uses Title Case for titles, with sentence-case subtitles, and Government of Canada uses Title Case for graph titles.

**How the recommendation resolves it.** This is a house-style choice with no accuracy or accessibility consequence. The majority convention fits plain-language writing and avoids mixed case within a chart. An organization with a Title Case house style can keep it for chart titles only, provided it is consistent within a publication.

### D15. Simplicity vs context

**Recommendation.** Simplify by default, but never remove context, uncertainty, caveats or equity-relevant detail. Add complexity where it more accurately reflects the topic.

**The conflict.** Minimalist sources push simplicity (London, which cites Tufte's data-ink laws, Cato, BBC Audiences with its "keep your data/ink ratio high", Dallas Morning News with "simplicity, minus the gimmicks", and IBM's "less is more"). Urban's Do No Harm Guide argues that simplicity can strip needed context and that more complex designs are justified when they better reflect the topic. IBM v1 encourages custom, experimental visuals, and Catalyst California says the data is the least important part of shaping a story, with community context mattering most.

**How the recommendation resolves it.** The two positions guard against different failures: clutter on one side, lost context on the other. The recommendation applies both tests. An element is removed only if it adds no meaning (Catalyst, Tufte) and its removal would not change what a reader concludes from the chart alone (the "would I draw the correct conclusion if I saw this on social media" test in Do No Harm).

### D16. Interaction and animation

**Recommendation.** A static view must tell the story. Interaction is supplementary, keyboard-accessible, and never required to understand the main message. Animation is user-controllable and never strobes.

**The conflict.** Adobe, Dell, eBay, Material and Finastra describe rich interaction (hover, filters, zoom, drill-down). U.S. Web Design System (the audience shouldn't need to interact to understand the message), Met Life (it prefers avoiding animation and hover states) and Apple (interaction must not be required for critical information) push the other way. Catalyst notes that static graphics share better on social media.

**How the recommendation resolves it.** Adobe and Dell, which describe interaction in the most detail, specify keyboard access, so they do not dispute that interaction must not be a barrier. The sceptics object to dependence on it, not to its existence. The recommendation keeps interaction for exploration and detail while making the static message complete.

### D17. Overlapping scatter points

**Recommendation.** Use semi-transparent points with outlines. Blend modes are optional.

**The conflict.** Kraft Heinz, Justice Innovation Lab, Urban and The Economist (50% opacity) use transparency or unfilled markers. Adobe prefers 100% opacity with a "multiply" blend mode, and treats transparency as a fallback.

**How the recommendation resolves it.** Both aim to make density visible, and Adobe itself accepts transparency as a fallback. Transparency works in nearly every charting tool, while blend modes are tool-dependent. The recommendation takes the portable option as the default and leaves the blend mode as a refinement for tools that support it.

### D18. Bar width and gap

**Recommendation.** Bars should be clearly wider than the gaps between them. Set the gap at about one quarter to one half of the bar width. On screen, bars are typically 12 to 24 px wide (16 px is a common choice) with at least 8 px of padding.

**The conflict.** Four formulas appear: bar width about twice the gap (Urban, Baltimore, Shopify), a gap about half the bar width (Mailchimp), a gap of one quarter to one third of the column width and about half the bar width for bars (RADx chart pages, while its brand section caps the gap at 35%), and fixed pixel values (eBay: 12 to 24 px bars; Tractie: 16 px bars, 12 px in grouped bars; both with at least 8 px padding). Justice Innovation Lab says only that bars should be wider than the gaps.

**How the recommendation resolves it.** All the formulas agree on the principle that bars are wider than gaps, and they differ only in how much. A gap of about 25% to 50% of bar width spans the proportional formulas, and the pixel minimum from eBay and Tractie guards against bars that become hard to tell apart. A single formula could be fixed if you want stricter consistency.

### Lower-stakes variances

These are handled in the body of the guide without a separate recommendation.
- **Direct labels with gridlines:** when bars are directly labelled, remove the value axis and gridlines (Urban, Kraft Heinz, RADx). Some sources keep faint gridlines.
- **Small multiples scales:** shared by default (BBC, Justice Innovation Lab), free only when needed (BBC).
- **Map vs bar:** a bar is usually clearer unless geography is the story (Kraft Heinz, Sunlight; Monash notes only that maps are slower and less familiar to general audiences).
- **Sort by value vs natural order:** natural order wins for ordinal categories.
- **Line charts for time vs continuous data:** Cato restricts lines to time, while Adobe and Material also frame lines as for change over time. Justice Innovation Lab allows lines over continuous quantitative values. The guide uses lines for time or ordered continuous series, never for unordered categories.

### Summary of recommendations

The table below collects the eighteen contradictions and the recommendation applied for each.

| # | Topic | Core conflict | Recommendation |
|---|---|---|---|
| D1 | Zero baseline for line, scatter and area charts | "Always zero" vs "only bars need zero" | Zero for bars, columns, histograms and area. Lines and scatter may truncate only if visibly marked. |
| D2 | Pie and donut charts | "Avoid entirely" vs a limit anywhere from 2 to 7 slices | Prefer bars. If used, 2 to 3 slices ideal, 5 at most. |
| D3 | Maximum categorical colours | Per chart 3 to 7 (10 at most); palettes of 8 to 10 | About 5 per chart. Palette of up to about 8. |
| D4 | Maximum lines in a line chart | 2 to 8+ | Up to about 4 coloured lines. Up to 6 with grey context lines. |
| D5 | Direct labels vs legends | Direct labels preferred vs legends required | Direct labels first. Legend as fallback in data order. |
| D6 | Redundant (non-colour) encoding | Shapes, dashes and patterns recommended vs discouraged | At least one non-colour cue. Direct labels first, then dash or marker, patterns last. |
| D7 | Dual-axis charts | Never vs allowed with rules | Avoid. Use panels, indexing or connected scatter. |
| D8 | Removing axes, axis titles and gridlines | Remove when labelled vs never hide | Remove only when direct labels and units make them redundant. |
| D9 | Minimum text size | 7 pt print to 14 pt screen | Screen 12 px or more. Print 8 pt or more. |
| D10 | Stacked bars | Preferred over pies vs "usually done wrong" | Totals plus about 3 to 5 parts. Grouped bars for segment comparison. |
| D11 | Red/green for good vs bad | Avoid vs standard semantic pair | Not alone. Safe pair plus icon, label or sign. |
| D12 | Grey as a data colour | De-emphasis tool vs may signal "unimportant" | Grey for context, other, unknown. Not for the focus data. |
| D13 | Table row striping | Recommended vs prohibited | Light rules or spacing, no zebra. |
| D14 | Title capitalization | Sentence case vs Title Case | Sentence case. |
| D15 | Simplicity vs context | Maximize data-ink vs "simplicity can strip needed context" | Simplify, but never remove context, uncertainty or equity detail. |
| D16 | Interaction and animation | Rich interaction vs avoid hover and animation | Static view tells the story. Interaction supplementary and accessible. |
| D17 | Overlapping scatter points | Transparency vs opaque with blend mode | Semi-transparent outlined points. |
| D18 | Bar width and gap | Four different formulas | Gap about 25 to 50% of bar width. |

---

## Appendix: Sources and gaps

**Sources used** (73 files read; about 60 contained usable rules, and the rest are listed under Gaps): Adobe Spectrum (2021 archive), Amazon Cloudscape, Apple, Aviva, Baltimore CitiStat Data Visualization Style Guide (cited in this guide as "Baltimore"), BBC (infographics, bbplot, Audiences Tableau guide), Cato Institute, Carnegie Mellon, Catalyst California, CFPB, Dell, Datadog, Dallas Morning News stylebook, eBay, Elastic/EUI, Finastra, GitLab, Goldman Sachs, Government of Canada, Google Material, IBM, Clarity, Justice Innovation Lab, Kraft Heinz (Delish), Liferay, London City Intelligence, Mailchimp, Mayo Clinic GBS (data-display parts), Met Life, Michelin, Microsoft, MinnPost, Monash (climate communication), Opower, Orange, Pearson, Pinterest, RADx-UP, Red Hat/PatternFly, Salesforce, Semrush, Shopify, Sprout Social, Stephen Few (via GitLab), Sunlight Foundation, The Economist (charts and maps), Tractie, Trafford Data Lab, Twilio, UNHCR, Urban Institute (style guide and Do No Harm Guide), U.S. Web Design System, Visa, Visma, VTEX, WWF.

**Gaps**
- **USAID OHA:** the file holds only a cookie banner and a cover blurb. No rules were taken from it.
- **Hub or stub pages** with little or no guidance: Airbnb visx, the Airtable collection, Dashboard-related style guides, IBCS, Morningstar, NZZ, ONS, Royal Statistical Society, Sonos, WHO, Trafford interactive companion, London City Intelligence (the blog; its PDF was read via another file). Visa and VTEX have almost no chart rules.
- **Not captured by the extraction:** chart images, swatches, interactive widgets and Figma mockups. Several rules (exact colour orders, example figures) are therefore text-derived only.
- **Not read:** HDX, DHL and the Figma "Data viz system" file (inaccessible); the NRS Data Visualization Guide PDF and the ONS subpages (unreadable).
- **Several sources are archive copies** (Adobe 2021, Finastra, Goldman Sachs, Liferay, Shopify, Salesforce, Twilio, Pearson, Sprout Social, UNHCR and others) and may differ from the current sites.
- **Several sources are draft or partial** (for example Pearson has TODO placeholders, BBC Audiences is Beta, EUI notes its dataviz docs are a work in progress).
- **Scope of the sample:** the sources are mostly English-language organizations in the US, UK and Europe, a mix of design systems, news and government guides. Cultural conventions elsewhere (colour meaning, text direction, number formats) are only lightly covered, though right-to-left support is noted by Adobe.
- **Numbers.** Where the digest gave several thresholds, the guide shows the spread and the confirmed default in section 19. The confirmed defaults are the guide's synthesis, not any single source's rule.

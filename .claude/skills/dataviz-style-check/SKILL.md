---
name: dataviz-style-check
description: Validate a chart, graph, dashboard, infographic, map or table image (png, jpg/jpeg, gif, webp, bmp, tiff, or a screenshot) against the Data Visualization Style Guide and report what passes, what fails and how to fix it. Takes the image path (required) and optionally the code that generated it; saves a text report, and, if code is given, an updated script and figure. Use this whenever the user shares or points to an image of a visualization and asks to check, review, critique, audit, validate, grade or improve it, asks whether it follows the style guide or best practice, asks if it is accessible or colour-blind safe, or wants feedback before publishing a figure, even if they never mention the style guide.
---

# Data visualization style check

Review a visualization image against the project's Data Visualization Style Guide and save a structured, evidence-based report. If the code that generated the figure is provided, also save a corrected script that passes the findings and the figure it produces. The guide is the standard; this skill turns it into a checkable procedure for images.

## Inputs

1. **Image path (required).** The figure to validate. If none is given, ask.
2. **Code (optional).** Either a snippet pasted in the prompt or a path to the script or notebook that generated the figure. If the user gives a path, read it. If the prompt has both a path and a snippet, use the path. Treat anything that is not clearly an image path or code as part of the code snippet.

## Outputs

Save all outputs in the same folder as the input image, named from the image's file stem (`<stem>`), and never overwrite the input image or the user's original code.

| # | Output | When | File |
|---|---|---|---|
| 1 | Findings report | Always (required) | `<stem>_style_report.txt` |
| 2 | Updated code | Only if code was provided (optional) | `<stem>_updated.py` |
| 3 | Updated figure | Only if code was provided and the updated script ran (optional) | `<stem>_updated.png` |

- The report is plain text (the report format below, with the markdown table kept as aligned plain text or pipes). Write it with the Write tool.
- The updated script must be a complete, runnable script, not a diff. It applies every FAIL and WARN fix that can be made in code (title, subtitle, axis titles, units, source line, annotations, contrast, resolution, and so on). Where the user's code depends on data you do not have (for example a DataFrame defined elsewhere), keep the user's data-loading lines or variable names as they are, and add a short comment at the top listing what the script expects. Mark values you cannot know (such as the source citation) with a clearly bracketed placeholder and list them in the report. It must save its figure to `<stem>_updated.png`.
- Run the updated script if its data can be loaded. If it cannot run (missing data or environment), say so, skip output 3, and do not claim it was verified. If it runs, view the new figure and re-check the Fix first items; if one still fails, fix the script and rerun.
- **Do not paste the updated code into the response text.** The response is a short summary: the verdict, the counts, the top fixes, and the absolute paths of the files saved. Give each path in one piece. Do not paste the full report into the response either unless the user asks.
- If no code was provided, produce only the report, and add a line at the end of the response saying that sharing the generating code would let the skill also produce an updated script and figure.

## Why the work is split this way

An image shows most of what the guide cares about (chart choice, baselines, labels, colour, layout) but not everything (alt text, data tables, interaction, data accuracy). A pixel-measurement script is good at things that are tedious by eye (how many colours, contrast ratios, which colour pairs collapse for colour-blind readers). Your own looking is good at meaning (what the chart says, whether the title states a finding, whether an axis is truncated). Use both, and be explicit about which findings come from which. Do not guess values you cannot see, and do not report a pass for something the image cannot show.

## Files

- `references/rubric.md`: the checks, with IDs, pass criteria and severities. Read it in full before judging.
- `references/style-guide.md`: the full guide (about 12,000 words, with a table of contents). Open the relevant section when you need the reasoning behind a rule, a threshold, or one of the confirmed decisions D1 to D18 in section 19. Do not load it all by default.
- `scripts/analyze_image.py`: objective measurements. Needs Pillow, macOS `sips`, or ImageMagick to decode images (it uses whichever it finds).

## Procedure

1. **Locate the inputs.** Get the image path and the optional code (see Inputs). If no image is given, ask. If the user pasted or attached an image you cannot reach as a file, say that the measurements script needs a file path and proceed with visual review only, noting that the colour measurements were skipped.
2. **Look at it.** Open the image with the Read tool. Note the chart type(s), the message, the audience if stated, and the medium (print, slide, web, dashboard). If small text is hard to read, crop or enlarge a region and view it again, for example `sips -c 300 600 --cropOffset 0 0 in.png --out /tmp/crop.png` followed by `sips -z 900 1800 /tmp/crop.png`.
3. **Measure.** Run `python3 scripts/analyze_image.py <image> --sim-dir <tmp-dir>`. It prints JSON with the background colour, the significant colours and their contrast against the background, the colour count, flags, and writes greyscale and colour-vision simulations. Open `greyscale.png` and `deuteranopia.png` at least (and `protanopia.png` and `tritanopia.png` if the palette is chromatic) and check whether series still separate. Treat the flags as leads, not verdicts: light grey context ink, anti-aliasing and photos produce false alarms.
4. **Evaluate against the rubric.** For each rubric row that applies, record a status (PASS, FAIL, WARN, N/A, CANNOT ASSESS), the evidence (what you see or measured, quoting visible text), and a concrete fix. Skip whole categories that do not apply (for example Maps for a bar chart) by marking them N/A in one line rather than row by row.
5. **Respect the confirmed decisions.** Where the guide records a decision (D1 to D18), apply its confirmed default, not your own preference. Examples: lines and scatter may use a truncated axis only if the truncation is visible (D1); about 5 colours per chart (D3); direct labels first, legend as fallback (D5); sentence case (D14).
6. **State assumptions.** If the right verdict depends on something unknown (audience, medium, whether the numbers are rates), say what you assumed and how the verdict would change. Ask one short question at the end if a missing fact would change a Critical finding. Do not stall the review waiting for the answer.
7. **Write the report** in the format below and save it as output 1. Lead with what matters most.
8. **If code was provided, update it.** Write the updated script (output 2), run it, and check the new figure (output 3), as described under Outputs. Add a line to the saved report listing the files produced and anything left unfixed or needing the user's input.
9. **Reply briefly** with the verdict, counts, top fixes and the saved file paths. No code in the reply.

## Severity and the overall verdict

Critical findings can mislead readers or exclude them (hidden truncated bar axis, 3-D or exploded pie, meaning carried by colour alone, text under 3:1 contrast, missing uncertainty where it matters). Major findings are clear departures. Minor findings are polish.

- **Pass:** no Critical or Major findings.
- **Pass with fixes:** no Critical findings and a few Major or Minor ones.
- **Needs rework:** any Critical finding, or several Major findings that together change how the chart reads.

The severities in the rubric are defaults. Raise or lower one when the chart's context warrants it, and say why in the Evidence column (for example, a dual axis that hides a missing second axis is Critical because it misleads, even though the default is Major).

## Report format

Use this structure. Keep evidence to a sentence and fixes actionable (what to change, to what).

```
# Style check: <file name>

**Verdict:** Pass | Pass with fixes | Needs rework
**What I reviewed:** <chart type(s), apparent message, medium and audience (stated or assumed)>
**Counts:** Critical n, Major n, Minor n, Warnings n, Not assessable n

## Fix first
1. <highest-severity finding, one line, with the fix>
2. ...
(at most 5)

## Findings
| ID | Status | Severity | Evidence | Fix | Guide |
|---|---|---|---|---|---|
(only rows that are FAIL or WARN, ordered by severity)

## Passed
<one line listing rubric IDs that passed, with a short note on anything notable>

## Not applicable
<categories or IDs that do not apply>

## Could not assess from an image
<list from the rubric, trimmed to what is relevant, with a one-line reason each>

## Measurements
<background colour, number of significant colours and hues, lowest contrast of a data colour, which pairs collapse under colour-vision or greyscale simulation; say if the script could not run>

## Assumptions and questions
<assumptions made; at most one question>
```

The skill takes one image per run. If the user supplies several, run the procedure once per image (each with its own saved report) and finish the reply with a short comparison of shared problems.

## Judgement notes

- Say what you see, not what you infer about the data. If a value is unreadable, say it is unreadable.
- A light grey used deliberately for context is allowed by the guide; flag it only when it carries data that is not otherwise labelled.
- A chart that breaks a rule on purpose with a visible reason (for example an annotated axis break) is a WARN with the reason, not a FAIL.
- Do not penalise the absence of things that depend on medium: a static image cannot have tooltips, and a slide may not need a source line if the notes carry it. Mark these WARN or CANNOT ASSESS and say why.
- Keep the report proportionate: a clean chart should get a short report.
- If the script fails (no decoder available), say so, continue with visual review, and mark colour-count and contrast findings as estimated by eye.

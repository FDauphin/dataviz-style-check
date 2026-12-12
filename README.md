# dataviz-style-check

A Claude Code skill that checks an image of a chart, graph, dashboard, map or table against a Data Visualization Style Guide. It reports what passes, what fails and how to fix it. If you also give it the code that made the figure, it writes a corrected script and a new figure.

## What's in this repo

| Path | What it is |
|---|---|
| `.claude/skills/dataviz-style-check/` | The skill: `SKILL.md`, `references/` (rubric and full style guide), `scripts/analyze_image.py` (colour and contrast measurements) and `evals/` (test cases) |
| `Data_Visualization_Style_Guide.md` | The full style guide, synthesised from published guides (the skill bundles its own copy in `references/`) |
| `Data Visualization Style Guidelines.xlsx` | The source list: links to about 80 websites with data visualization guidelines. Claude scraped these and compiled them into the style guide |
| `example/` | A worked example: `example.png` (input), `example_style_report.txt`, `example_updated.py` and `example_updated.png` (outputs) |

## Install

Requirements: [Claude Code](https://claude.com/claude-code) and Python 3. For decoding images, the measurement script uses Pillow, macOS `sips` or ImageMagick, whichever it finds.

Pick one:

**Project install** (the skill is available only in one project):

```bash
git clone <this-repo-url> dataviz-style-check
mkdir -p /path/to/your/project/.claude/skills
cp -R dataviz-style-check/.claude/skills/dataviz-style-check /path/to/your/project/.claude/skills/
```

**Personal install** (the skill is available in every project):

```bash
mkdir -p ~/.claude/skills
cp -R dataviz-style-check/.claude/skills/dataviz-style-check ~/.claude/skills/
```

Restart Claude Code, or start a new session. The skill `dataviz-style-check` should now appear in its list of skills.

## Use

Ask Claude Code to check a figure. Give it the image path, and optionally the script that generated it:

```
Check example/example.png against the style guide.
```

```
Review figures/sales.png. The code is in figures/sales.py.
```

You can also call it directly with `/dataviz-style-check`. It also triggers on requests such as "is this chart colour-blind safe?" or "give me feedback on this figure before I publish it".

The skill takes one image per run. If you give it several, it runs once per image and compares the shared problems at the end.

### What you get

Outputs are saved next to the input image, named from its file stem. Your original image and code are never overwritten.

| Output | When | File |
|---|---|---|
| Findings report | Always | `<stem>_style_report.txt` |
| Updated script | Only if you gave code | `<stem>_updated.py` |
| Updated figure | Only if you gave code and the updated script ran | `<stem>_updated.png` |

The report gives a verdict (Pass, Pass with fixes or Needs rework), counts by severity, a "Fix first" list, a table of findings with evidence and fixes, and the checks that cannot be assessed from an image (alt text, data accuracy and so on).

### Example

`example/example.png` is a plain scatter plot with no title, axis titles or source. Running the skill on it, together with its code, produced the report `example/example_style_report.txt` (verdict: Pass with fixes), the script `example/example_updated.py` and the figure `example/example_updated.png`.

Note: `example_updated.py` has an absolute output path (`OUT = ...`) from the original machine. Change it before you run the script.

## Inside the skill folder

`.claude/skills/dataviz-style-check/` contains:

```
dataviz-style-check/
├── SKILL.md
├── references/
│   ├── rubric.md
│   └── style-guide.md
├── scripts/
│   └── analyze_image.py
└── evals/
    ├── clean-bar-jpeg/
    ├── pie-rainbow-fails/
    └── truncated-dual-axis/
```

- **`SKILL.md`**: the skill itself. It has the name and trigger description that Claude Code reads, the inputs and outputs, the step-by-step procedure, how severities map to the overall verdict, and the report format.
- **`references/rubric.md`**: the checklist. Each check has an ID, what to look for, the pass criteria, a default severity (Critical, Major or Minor) and a pointer to the guide. Checks are grouped into purpose and text, chart choice, axes and scales, labels and legends, colour and accessibility, maps, tables, dashboards and layout, equity and ethics, and brand. It also lists what cannot be judged from an image.
- **`references/style-guide.md`**: the skill's copy of the full style guide. Claude opens the relevant section when it needs the reasoning behind a rule, including the confirmed decisions D1 to D18 in section 19. It is not loaded in full by default.
- **`scripts/analyze_image.py`**: measures the image with the Python standard library. Pillow, macOS `sips` or ImageMagick is used only to decode the image. It reports the background colour, the significant colours and their contrast against the background, and the colour count. It also writes greyscale, deuteranopia, protanopia and tritanopia versions of the image, so Claude can check whether series still separate. Usage: `python3 analyze_image.py IMAGE --sim-dir DIR`.
- **`evals/`**: three test cases, each with a prompt, an input image and graders. `clean-bar-jpeg` checks that a good chart is not given invented failures. `pie-rainbow-fails` and `truncated-dual-axis` check that an 8-slice rainbow pie and a truncated dual-axis bar chart are both caught and given a "Needs rework" verdict. None of the cases supplies code. The evals are for testing the skill and are not needed to use it.

## Customise

- To change the rules, edit `references/rubric.md` (the checks and severities) and `references/style-guide.md` (the full guide) inside the skill folder.
- `Data_Visualization_Style_Guide.md` at the repo root is the full guide. The skill reads its own copy, `references/style-guide.md`, which is not identical to the root file (the two have drifted apart). Edit the skill's copy if you want to change what the skill checks.

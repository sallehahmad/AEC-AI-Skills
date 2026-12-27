# AEC AI Skills

Practical AI agent skills for **architects, BIM coordinators and design teams in Malaysia**. Each skill is a folder of instructions, templates and, where useful, a small Python tool. Use them with Claude Code or any agent that can read a `SKILL.md` file.

There are 20 skills. Start with these three.

| Skill | What it does for you |
| --- | --- |
| [Malaysia building review](skills/malaysia-building-review/SKILL.md) | Checks drawings against UBBL/UKBS, BOMBA, accessibility and local authority (PBT) requirements. It starts from the official sources for the project's state and marks each check **PASS**, **FAIL**, **HOLD** or **N/A**. If the legal source or the evidence is missing, the answer is HOLD, not a guess. |
| [Drawing checker](skills/aec-drawing-checker/SKILL.md) | Finds broken callouts, dimension conflicts, schedule mismatches and omissions before a set is issued. |
| [BQ generator](skills/architectural-bq-generator/SKILL.md) | Builds preliminary quantities with the working, deduction and drawing source shown for every item. |

> [!IMPORTANT]
> These skills are preliminary aids. They do not certify compliance and do not replace review by the Principal Submitting Person (PSP), a Professional Engineer (PE), BOMBA or the local authority. By-laws differ between states and change over time. Check every result against the current official source before you rely on it.

## Try it in 30 seconds

You need Python 3.10 or later. Nothing else has to be installed. The sample data is invented. Download this repository with **Code > Download ZIP**, unzip it, open a terminal in the unzipped folder, then run:

```sh
cd skills/aec-drawing-checker
python scripts/check_references.py assets/index.csv assets/callouts.csv
```

Actual output:

```text
callout line 3: A-101 at Grid D/1 -> 4/A-501: detail not found on target sheet
callout line 5: A-301 at Grid A -> 1/A-502: target sheet not in index
note: 2/A-501 is never called up
callouts 4, findings 2, notes 1
```

One callout to a detail that does not exist, one to a sheet that is not in the set, and one detail nobody refers to, all found before issue.

### What a building review looks like

Shortened from the [invented example register](skills/malaysia-building-review/assets/example.csv):

| Check | Required | Observed | Margin | Status |
| --- | --- | --- | --- | --- |
| Front setback, planning condition 6 | min 6.00 m | 6.15 m | +0.15 m | PASS |
| Plinth coverage, planning condition 4 | max 60.0% | 62.5% | -2.5 points | FAIL |
| Fire appliance access at gate, model by-law 140(3) | min 6.00 m | 5.70 m | -0.30 m | HOLD: state adoption not verified |

### What the quantities look like

Taken from the [invented dimension sheet](skills/architectural-bq-generator/assets/example.csv):

| Item | Location | Calculation | Gross | Deduction | Net |
| --- | --- | --- | --- | --- | --- |
| W1 blockwork wall | Bedroom 1 | 1 x 6.00 x 3.00 | 18.00 m2 | 2.00 m2 | 16.00 m2 |
| W1 blockwork wall | Bedroom 2 | 2 x 4.25 x 3.00 | 25.50 m2 | 1.80 m2 | 23.70 m2 |
| **W1 total** | | | | | **39.70 m2** |

## Install a skill

Copy the folder you want into your agent's skills directory. For Claude Code this is `~/.claude/skills/` for all projects, or `.claude/skills/` inside one project. Then ask in plain language, for example:

- "Check the section and detail callouts in this drawing set."
- "Review this ground floor plan for a clinic in Selangor before we submit."
- "Take off the wall and finishes quantities from these drawings."

With another agent, ask it to read the `SKILL.md` file. Keep project files and client data outside this repository. Live Revit work also needs a model connection and permission to edit.

## All skills

**Tool** means a Python script is included and tested. The others are written instructions with CSV templates. Their results depend on the agent, the inputs and your review.

### Malaysian submissions

| Skill | Purpose | Tool |
| --- | --- | --- |
| [malaysia-building-review](skills/malaysia-building-review/SKILL.md) | Check drawings from concept to issue | |
| [malaysia-building-compliance](skills/malaysia-building-compliance/SKILL.md) | List what applies to a submission and what evidence is missing | |

### Design, documents and tender

| Skill | Purpose | Tool |
| --- | --- | --- |
| [aec-drawing-checker](skills/aec-drawing-checker/SKILL.md) | Broken callouts, dimension conflicts and schedule mismatches | Yes |
| [architectural-bq-generator](skills/architectural-bq-generator/SKILL.md) | Preliminary quantities with the working shown | Yes |
| [architectural-schematic-design](skills/architectural-schematic-design/SKILL.md) | Layout options and area reconciliation | |
| [architectural-tender-assistant](skills/architectural-tender-assistant/SKILL.md) | Tender index, scope interfaces and clarifications | |

### Revit

| Skill | Purpose | Tool |
| --- | --- | --- |
| [revit-architectural-modelling](skills/revit-architectural-modelling/SKILL.md) | Native building elements from approved drawings | |
| [revit-cad-to-bim](skills/revit-cad-to-bim/SKILL.md) | DWG plans to Revit elements | |
| [revit-family-creator](skills/revit-family-creator/SKILL.md) | Parametric families and flex tests | |
| [revit-construction-drawings](skills/revit-construction-drawings/SKILL.md) | Sheet planning, view placement and print checks | |
| [revit-bim-auditor](skills/revit-bim-auditor/SKILL.md) | Read-only model audit | |
| [revit-mcp-workflow](skills/revit-mcp-workflow/SKILL.md) | Safe changes through a live model connection | |
| [revit-cad-export](skills/revit-cad-export/SKILL.md) | DWG export with a CAD layer and colour standard | DXF audit only |

### BIM management

| Skill | Purpose | Tool |
| --- | --- | --- |
| [bim-execution-plan](skills/bim-execution-plan/SKILL.md) | BEP, TIDP and MIDP drafts | |
| [bim-coordinator](skills/bim-coordinator/SKILL.md) | Federation and issue tracking | |
| [bim-clash-detection](skills/bim-clash-detection/SKILL.md) | Clash tests and triage | |
| [bim-model-comparison](skills/bim-model-comparison/SKILL.md) | Changes between two exported revisions | Yes |
| [bim-quantity-takeoff](skills/bim-quantity-takeoff/SKILL.md) | Totals from exported model quantities | Yes |
| [bim-plant-modelling](skills/bim-plant-modelling/SKILL.md) | Equipment, nozzles and pipework from P&IDs and vendor data | |
| [bim-4d-planning](skills/bim-4d-planning/SKILL.md) | Link model elements to the programme | |

## Known limits

- **The Layered DWG pyRevit button is untested in live Revit.** Its Python files compile, and the DXF audit is tested on generated files. Try the button on a detached copy first, and please report the Revit version and result.
- The callout and quantity tools check only what has been transcribed into the CSV files. They do not read drawings themselves.
- The Malaysian source list is a research snapshot from 25 December 2026. The review skill tells the agent to open the official source again for each project.

## Tests

The DXF audit is the only tool that needs an extra package.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

## Contributing

Open an issue with the skill name, what you asked, what happened and what you expected. Use invented data. Do not post client drawings, prices or personal details. Corrections to Malaysian references are especially welcome with a link to the official source.

## Licence

[MIT](LICENSE)

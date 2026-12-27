---
name: aec-drawing-checker
description: Check a coordinated drawing set for broken callouts, dimension conflicts, schedule mismatches and omissions before issue. Use when asked to review, QA, cross-check or back-check drawings, trace section and detail references, or compare plans with sections, elevations and schedules.
---

# AEC drawing checker

Find conflicts between drawings and report each one with evidence from both sides. This is a consistency check. For Malaysian UBBL or BOMBA requirements use a regulatory review instead, such as the malaysia-building-review skill.

## Establish the basis

List every sheet with its number, title, revision and scale. Confirm that the set belongs to one issue and set superseded sheets aside. Agree the tolerance for dimension comparisons. If none is given, report every difference and say that no tolerance was applied. State which sheets were unavailable.

## Check in this order

1. **References.** Trace every section, elevation and detail callout to its target sheet and detail. Check the reverse direction too, because a detail nobody calls up may be obsolete.
2. **Grids and levels.** Compare grid names, spacing and storey levels on every plan, section and elevation. Confirm whether each level is finished floor or structural floor before comparing.
3. **Dimension chains.** Add each chain and compare it with the overall dimension. Record both figures and the difference.
4. **Openings and schedules.** Match door and window marks in both directions, from plan to schedule and from schedule to plan. Compare count, size, fire rating and handing.
5. **Plan against section.** Compare stair riser counts, slab thickness, beam depth, ceiling height, parapet height and wall build-up at the same grid location.
6. **Between disciplines.** Compare architectural and structural columns, slab edges and openings, then shafts and penetrations with M&E.
7. **Presentation.** Check north point, scale bar, title block, revision cloud, legend, and text that is clipped or overlapping.

## Trace callouts with the tool

Transcribe the sheet index and the callouts into two CSV files. Leave `detail` blank on the row for the sheet itself. From this folder, with Python 3.10 or later:

```sh
python scripts/check_references.py assets/index.csv assets/callouts.csv
```

It lists missing sheets, missing details and duplicate details, and notes details that are never called up. Exit code 1 means findings. The tool only checks what was transcribed, so confirm the number of callouts on each sheet by eye.

## Judge the evidence

- Compare written dimensions. Do not scale from a drawing unless the viewport has been calibrated against known dimensions in both directions.
- Zoom in on the original before reporting a possible text recognition error such as 3 and 8, or 1 and 7.
- A target sheet that was not supplied is an unresolved reference, not a missing one.
- Do not decide which drawing is right unless the project states an order of precedence.

## Deliver

Use [the findings template](assets/findings.csv), with one row per conflict. Rank as follows.

| Priority | Meaning |
| --- | --- |
| 1 | Affects safety, structure, statutory submission or work about to start |
| 2 | Would cause abortive work, a wrong order or a wrong quantity |
| 3 | Reference, annotation or presentation only |

Finish with coverage: sheets checked against sheets received, callouts traced against callouts found, checks not done and why. Never report a set as "error free". Say which checks found nothing.

**Example**

A-101 rev C, grid 1 to 4: 3,000 + 3,600 + 3,000 = 9,600 mm, overall dimension reads 9,900 mm, difference 300 mm. S-101 rev B shows 9,900 mm between the same grids. Priority 2. Ask the architect to confirm the bay dimensions before setting out.

---
name: bim-4d-planning
description: Link model objects to programme activities and check sequence, coverage and time-based visibility. Use when asked for a 4D simulation, construction sequence model, model-to-programme mapping, or a check of a Navisworks TimeLiner or Synchro link.
---

# 4D BIM Planning

## Establish the scope

Identify the baseline, data date, calendar and schedule revision. Separate planned, forecast and actual dates. Map work packages by WBS, location and stable element ID. Keep nonphysical tasks in the schedule.

## Carry out the work

Define appearance rules for temporary works, installation and removal. Split multi-stage elements by operation. Allocate progress weights against one agreed denominator and check totals before roll-up.

Use [the CSV header](assets/register.csv) for the working register when no project format is specified. See [the invented example](assets/example.csv). Keep source references with the deliverable.

## Verify and report

Check missing objects, orphan tasks, reversed dates, predecessor logic including lags and overlapping workspaces. Inspect snapshots before, during and after critical transitions. Report mapping coverage and conflicts separately from physical progress. Preserve baseline dates.

## Checks and stop points

| Finding | Likely cause | Action |
| --- | --- | --- |
| Element never appears | No activity linked | Map it or list it as out of scope |
| Element appears before its support | Missing predecessor or wrong date | Query the programme, not the model |
| Element appears twice | Linked to two construction operations | Split by operation or remove one link |
| Activity with no element | Nonphysical task or unmodelled work | Label which of the two it is |

Hold the simulation if the programme revision is unknown or element IDs changed since the last mapping. Do not alter activity dates to make the animation look right.

**Example**

For one slab linked to formwork, reinforcement and pour, count slab volume once. Use approved activity weights for earned progress and track stripping as a separate operation.

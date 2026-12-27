---
name: revit-family-creator
description: Build or revise parametric Revit families with hosting, formulas and type flex tests. Use when asked to create or fix an RFA, door, window, equipment, furniture, annotation or title block family, or when a family breaks as its size changes.
---

# Revit Family Creator

## Establish the scope

Select the template by category, placement and cutting behaviour. Identify the insertion point, facing direction and scheduling requirements. Preserve existing shared parameter GUIDs when matching a schedule.

For live work verify the active document and edit scope. Use reversible batches and inspect warnings before committing. Roll back failed batches. Report saved files separately from in-session changes. Without editing access, deliver a placement or constraint plan and identify untested steps.

## Carry out the work

Dimension named reference planes first. Assign type parameters to catalogue sizes and instance parameters to placement variations. Check formula units, circular dependencies and positive clearances before locking solids to the planes.

Use [the CSV header](assets/register.csv) for the working register when no project format is specified. See [the invented example](assets/example.csv). Keep source references with the deliverable.

## Verify and report

Flex the skeleton and then the geometry through minimum, nominal and maximum supplied sizes. Place two instances in a test project. Check independent overrides, host cuts, flipped orientation, plan symbols and schedule values. Preserve the original family when testing reloads.

## Checks and stop points

| Symptom | Usual cause |
| --- | --- |
| "Constraints are not satisfied" | Geometry locked twice, or a formula gives zero or a negative length |
| Geometry stays still when the size changes | Sketch aligned to another solid and not to the reference plane |
| Wrong insertion point | "Defines origin" set on the wrong planes |
| Does not cut the wall | Wrong template, or the void is not set to cut the host |
| Parameter missing from schedules or tags | Family parameter used where a shared parameter is needed |
| Slow model | Too much detail, imported CAD or deep nesting |

Set visibility by detail level: simple outline in coarse, main parts in medium, full detail in fine. Keep imported manufacturer CAD out of the finished family.

**Example**

For a centred opening with two equal margins, test (Width - OpeningWidth) / 2. A zero margin needs review if a frame is required.

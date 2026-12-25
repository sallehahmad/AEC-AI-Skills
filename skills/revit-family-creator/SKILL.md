---
name: revit-family-creator
description: Build or revise parametric Revit families with hosting, formulas and type flex tests.
---

# Revit Family Creator

## Establish the scope

Select the template by category, placement and cutting behaviour. Identify the insertion point, facing direction and scheduling requirements. Preserve existing shared parameter GUIDs when matching a schedule.

For live work verify the active document and edit scope. Use reversible batches and inspect warnings before committing. Roll back failed batches. Report saved files separately from in-session changes. Without editing access, deliver a placement or constraint plan and identify untested steps.

## Carry out the work

Dimension named reference planes first. Assign type parameters to catalogue sizes and instance parameters to placement variations. Check formula units, circular dependencies and positive clearances before locking solids to the planes.

Use [the CSV header](assets/register.csv) for the working register when no project format is specified. Keep source references with the deliverable.

## Verify and report

Flex the skeleton and then the geometry through minimum, nominal and maximum supplied sizes. Place two instances in a test project. Check independent overrides, host cuts, flipped orientation, plan symbols and schedule values. Preserve the original family when testing reloads.

**Example**

For a centred opening with two equal margins, test (Width - OpeningWidth) / 2. A zero margin needs review if a frame is required.

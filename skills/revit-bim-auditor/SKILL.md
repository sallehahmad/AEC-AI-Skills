---
name: revit-bim-auditor
description: Audit a Revit model or its exported data for warnings, naming, levels, grids, worksets, parameters, rooms, views and sheets, without changing it. Use when asked for a model health check, BIM QA, pre-issue audit, warning review or standards compliance check in Revit.
---

# Revit BIM auditor

Report the condition of a model with evidence that can be reproduced. The audit is read-only. Do not fix, purge, sync or save the model unless the user asks for that as a separate step.

## Establish the scope

Record the file name, Revit version, central or local status, last saved time, active phase, design options, loaded and unloaded links, and closed worksets. Elements in closed worksets and unloaded links are not visible to the audit, so name them as exclusions.

Use the project's BIM execution plan or naming standard. If there is none, report patterns and inconsistencies. Do not invent a standard and fail the model against it.

## Run the checks

| Area | Check | Watch for |
| --- | --- | --- |
| Warnings | Group by description, then count the elements affected | One element can appear under several warnings |
| Levels and grids | Names, duplicate or nearly equal elevations, pinned state | Levels 1 to 10 mm apart are candidates. Finished and structural levels can be intentional |
| Coordinates | Project base point, survey point, link positions | Compare with the agreed values, not with zero |
| Naming | Views, sheets, families, types, worksets | Separate the supplied rule from your suggestion |
| Parameters | Missing, blank, zero and wrong values | A missing parameter and an empty one need different fixes |
| Rooms and areas | Unplaced, not enclosed, redundant, duplicate numbers | Check each phase separately |
| Views and sheets | Views not on sheets, empty sheets, missing templates | Working, dependent and legend views may be intentional |
| Model content | Imported CAD, in-place families, unused types, groups | Linked CAD is usually preferable to imported CAD |
| Worksets | Elements on the wrong workset | Follow the project's workset plan |

## Handle Revit data correctly

- Lengths are stored internally in decimal feet. Convert once (1 ft = 304.8 mm) and compare in millimetres using a stated tolerance.
- Read type and instance values separately. A type value repeated on 200 instances is one finding with 200 affected elements.
- ElementId is only unique inside one model. For links, report the link instance with the ID. Use UniqueId when comparing over time.
- Exclude element types when counting placed elements.

## Report

Use [the finding template](assets/register.csv) and see [the invented example](assets/example.csv). Give each rule one row with its count, and attach the element list.

- **High**: affects issued drawings, quantities, coordinates or model stability.
- **Medium**: breaks the agreed standard or slows the team.
- **Low**: housekeeping.

Start with the five findings to fix first, each with the reason and a safe method. Compare with the previous audit when the same rules and scope were used. List checks that could not run. Do not combine the results into a single health score unless the user supplies the formula.

**Example**

Two levels named "Level 2" and "L2 FFL" sit at 4,200 mm and 4,205 mm. Report them as a possible duplicate, list what is hosted on each, and ask whether the 5 mm is intentional. Deleting a level can also delete its hosted elements and views, so do not recommend deletion before that list has been checked.

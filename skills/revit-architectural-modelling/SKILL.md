---
name: revit-architectural-modelling
description: Create native Revit building elements and rooms from approved plans, sections and schedules. Use when asked to model walls, floors, roofs, stairs, doors, windows, curtain walls or rooms in Revit from drawings, or to check such a model.
---

# Revit Architectural Modelling

## Establish the scope

Reconcile grids, storey elevations, floor build-ups and section offsets. Map approved assemblies to available types. Separate existing, demolition and proposed scope. Hold conflicts between plans and sections at the affected location.

For live work verify the active document and edit scope. Use reversible batches and inspect warnings before committing. Roll back failed batches. Report saved files separately from in-session changes. Without editing access, deliver a placement or constraint plan and identify untested steps.

## Carry out the work

Establish datums before constrained walls. Check wall orientation and core alignment. Use closed non-intersecting floor and roof loops with explicit openings. Place hosted doors and windows from marks and sill or head information.

Use [the CSV header](assets/register.csv) for the working register when no project format is specified. See [the invented example](assets/example.csv). Keep source references with the deliverable.

## Verify and report

Check room boundaries in the correct phase and design option. Investigate unplaced, redundant and unenclosed rooms separately. Compare scheduled counts, areas and marks to the brief and inspect a section through each distinct vertical condition.

## Checks and stop points

Build in this order: levels and grids, structure or structural links, external walls, floors, roof, internal walls, stairs and openings, doors and windows, ceilings, rooms, then finishes. Check each stage before the next.

| Check | Reason |
| --- | --- |
| Walls constrained to levels, not given a fixed height | They follow when a level changes |
| Location line chosen before drawing | Changing the wall type later can move a face |
| Floors and roofs are closed loops | Open or crossing lines stop the element being created |
| Doors swing and face as drawn | Flipped doors change schedules and escape checks |
| No in-place family where a standard type works | Standard types schedule and update reliably |

**Example**

If a level is finished floor and a slab top sits 50 mm below it, verify a negative 50 mm top offset in section before repeating the slab.

---
name: revit-cad-to-bim
description: Convert DWG plans into native Revit elements using verified layer mappings and control points. Use when asked to turn CAD drawings into a Revit model, trace a DWG, map CAD layers to Revit categories, or check a converted model against its source.
---

# CAD to Revit

## Establish the scope

Identify model space, xrefs and block transforms. Check a known dimension and three non-collinear controls in project coordinates. Record scale, rotation and residuals against the supplied tolerance. Hold affected areas if controls disagree.

For live work verify the active document and edit scope. Use reversible batches and inspect warnings before committing. Roll back failed batches. Report saved files separately from in-session changes. Without editing access, deliver a placement or constraint plan and identify untested steps.

## Carry out the work

Classify layers by actual entities. Separate grids, hatches and demolition lines. Pair parallel wall faces only where widths match a known type. Preserve arcs and openings. Resolve face versus centre placement before joining corners.

Use [the CSV header](assets/register.csv) for the working register when no project format is specified. See [the invented example](assets/example.csv). Keep source references with the deliverable.

## Verify and report

Pilot one bay with native walls and hosted openings. Overlay the plan at the same cut plane and check jamb offsets, thicknesses and extents. Reconcile each source handle against prior mappings before a repeat run. Remove temporary references only when requested and dependencies are clear.

## Checks and stop points

| Problem in the DWG | What to do |
| --- | --- |
| Wrong import units | Measure one written dimension before anything else |
| Geometry far from the origin | Agree a shared coordinate setup and link by that. Do not move the source |
| Dimension text overridden | Record both the measured and the written value, then query |
| Walls drawn on several layers | Map by checked samples, not by layer name alone |
| Broken or overlapping lines | List them for review. Do not close a gap silently |
| Heights not shown on plan | Take them from sections or mark them provisional |

Link the DWG to the current view rather than importing or exploding it. A plan gives no reliable heights, so state the source of every vertical dimension.

**Example**

Two lines 200 mm apart straddling a grid may define one wall. If the layer also describes kerbs, isolate that segment for review before creating either.

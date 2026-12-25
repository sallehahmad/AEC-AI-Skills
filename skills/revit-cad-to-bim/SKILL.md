---
name: revit-cad-to-bim
description: Convert DWG plans into native Revit elements using verified layer mappings and control points.
---

# CAD to Revit

## Establish the scope

Identify model space, xrefs and block transforms. Check a known dimension and three non-collinear controls in project coordinates. Record scale, rotation and residuals against the supplied tolerance. Hold affected areas if controls disagree.

For live work verify the active document and edit scope. Use reversible batches and inspect warnings before committing. Roll back failed batches. Report saved files separately from in-session changes. Without editing access, deliver a placement or constraint plan and identify untested steps.

## Carry out the work

Classify layers by actual entities. Separate grids, hatches and demolition lines. Pair parallel wall faces only where widths match a known type. Preserve arcs and openings. Resolve face versus centre placement before joining corners.

Use [the CSV header](assets/register.csv) for the working register when no project format is specified. Keep source references with the deliverable.

## Verify and report

Pilot one bay with native walls and hosted openings. Overlay the plan at the same cut plane and check jamb offsets, thicknesses and extents. Reconcile each source handle against prior mappings before a repeat run. Remove temporary references only when requested and dependencies are clear.

**Example**

Two lines 200 mm apart straddling a grid may define one wall. If the layer also describes kerbs, isolate that segment for review before creating either.

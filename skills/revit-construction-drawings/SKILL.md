---
name: revit-construction-drawings
description: Plan and compose Revit construction drawing sheets from approved views, with scales, title blocks, viewport layout, annotation and print checks. Use when asked to set up sheets, place views, arrange plans, sections and details, or prepare a Revit drawing set for issue.
---

# Revit construction drawings

Produce sheets that are readable at print size and consistent across the set. Changing sheets or views modifies the model, so show the plan first and get approval before applying it.

## Establish the basis

Confirm the active document, title block family and type, sheet size, numbering rule, view templates, issue purpose and which views are approved. Match existing sheets by number before proposing new ones. Check whether a sheet or view is owned by another user.

## Plan the sheet

1. Measure the usable area inside the title block border. Subtract the title strip, notes and revision areas.
2. Work out the paper size of each view: model extent divided by the scale denominator, in the same unit. Add space for grid bubbles, dimensions, tags and the view title.
3. If it does not fit, change the sheet layout, split the view with a matchline or use dependent views. Change the scale only if the project allows it.
4. Align plans on a common grid from sheet to sheet, and line up sections with their levels.

| Drawing | Common metric scales |
| --- | --- |
| Site plan | 1:200, 1:500 |
| Floor plans, sections, elevations | 1:50, 1:100 |
| Wall sections, stairs, toilets | 1:20, 1:25 |
| Construction details | 1:5, 1:10 |

Use the project or authority requirement where it differs.

## Place the views

- A normal view can be placed on only one sheet. Legends can repeat. Duplicate a view or make a dependent one when it is needed elsewhere.
- Use `Viewport.CanAddViewToSheet` before placing through the API.
- Work in a transaction. After regeneration, measure the actual viewport outline, because annotation often makes it larger than the crop box. The view title has a separate outline.
- Do not override a locked view template to fix one view. Report it.
- Preserve numbers and details already referenced elsewhere. Moving a detail to another sheet changes its callouts.

## Check the content

- **Plans**: grids, overall and opening dimensions, levels, room names, door and window marks, section marks, north point.
- **Sections**: levels, floor-to-floor heights, slab and ceiling build-up, foundations, materials.
- **Details**: every layer named, fixings, sealant, waterproofing laps, dimensions, matching callout.
- **Sheet**: number, title, scale, revision, date, status, drawn and checked fields. Write "As shown" when scales vary.

## Verify and deliver

Export the sheet to PDF and inspect it at actual size. Check clipped text, overlapping viewports, line weights, hatch density, missing links and halftones. A sheet that has not been plotted is unverified.

Use [the sheet plan](assets/register.csv) and see [the invented example](assets/example.csv). Report the sheets created, changed and skipped, the remaining collisions, and any view left off with the reason. Report saving, syncing and exporting separately.

**Example**

A 42 m x 24 m plan at 1:100 needs 420 x 240 mm. With 40 mm of annotation on every side it needs 500 x 320 mm. If an A1 sheet has 700 x 540 mm usable, it fits. Two such plans side by side need 1,000 mm and do not fit. Stacked, they need 640 mm and also do not fit, so use two sheets.

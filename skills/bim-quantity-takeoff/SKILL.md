---
name: bim-quantity-takeoff
description: Measure and reconcile model quantities by work item, unit, location and measurement rule. Use when asked for quantities from a Revit or IFC model, a check of a Revit schedule against a BQ, or totals from an exported element list.
---

# BIM Quantity Takeoff

## Establish the scope

Define included phases, options, linked instances and measurement rules. Choose parent assemblies or constituent parts for each item. Document gross versus net, opening deductions and finish faces.

## Prepare the export

Extract itemised rows using stable IDs. Convert to one agreed unit per item before grouping. Keep waste allowances and unmodelled scope separate. Resolve duplicate keys and missing measures before issuing totals.

Use [the CSV header](assets/register.csv) for input when no project format is specified. Keep source references with the deliverable.

Run [total.py](scripts/total.py) with Python 3.10+ from the skill folder. Use UTF-8 CSV with the exact header and decimal points. Supply one nonnegative row per model instance, UID, item and zone. Consolidate legitimate fragments first. Output groups by item, zone and unit.

```sh
python scripts/total.py items.csv > report.csv
```

Discard output if the command fails.

## Verify and report

Reconcile a sample against dimensions and compare subtotals to the source schedule. Explain residual differences by item and zone. Round only for presentation and retain the source revision with the report.

## Checks and stop points

Try the tool with the invented export:

```sh
python scripts/total.py assets/example.csv
```

| Difference between model and bill | Check first |
| --- | --- |
| Model is higher | Demolished or temporary elements, duplicates, both parts and parent counted |
| Model is lower | Unmodelled items, closed worksets, unloaded links, hidden design options |
| Area differs slightly | Opening deductions, wall joins, centreline or face measurement |
| Volume differs by a factor | Feet and metres mixed |

Hold an item when its measurement rule is unknown. A quantity read from the model is only as complete as the model.

**Example**

A 6 m by 3 m wall with a deductible 2 square metre opening yields 16 square metres for one face. Check whether the schedule already deducted the opening.

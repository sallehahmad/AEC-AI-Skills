---
name: bim-quantity-takeoff
description: Measure and reconcile model quantities by work item, unit, location and measurement rule.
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

**Example**

A 6 m by 3 m wall with a deductible 2 square metre opening yields 16 square metres for one face. Check whether the schedule already deducted the opening.

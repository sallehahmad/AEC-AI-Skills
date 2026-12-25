---
name: bim-model-comparison
description: Compare two model revisions by persistent element identity and report property or geometry changes.
---

# BIM Model Comparison

## Establish the scope

Confirm matching export scopes, phases, filters, coordinates, units and ID provenance. Check control points for a common transform shift before reporting moves. Keep repeated link placements distinct.

## Prepare the export

Join by stable identity within the same model lineage. Compare type and level separately from position. When IDs change, list possible replacements by category, shape and proximity for review. Preserve ambiguous matches.

Use [the CSV header](assets/register.csv) for input when no project format is specified. Keep source references with the deliverable.

Run [compare.py](scripts/compare.py) with Python 3.10+ from the skill folder. Use UTF-8 CSV with the exact header and decimal points. Use consistent model instance keys across revisions. Supply the agreed nonnegative 3D displacement tolerance in millimetres. Output covers type, level and point displacement only. Added and missing rows require scope review.

```sh
python scripts/compare.py before.csv after.csv 2 > report.csv
```

Discard output if the command fails. The 2 mm example is illustrative.

## Verify and report

Reconcile baseline count to retained plus missing and current count to retained plus added. Check shape, rotation, host and parameter changes separately when available. Trace consequential changes to sheets, quantities and open issues.

**Example**

A door with unchanged origin and a new swing can escape a point comparison. Inspect facing and hand orientation before reporting full equivalence.

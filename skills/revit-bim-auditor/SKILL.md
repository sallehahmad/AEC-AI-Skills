---
name: revit-bim-auditor
description: Audit Revit model data for naming, level, parameter and sheet inconsistencies.
---

# Revit Bim Auditor

1. Establish scope by phase, design option and link. Read model warnings and the supplied naming rules. Keep linked element IDs qualified by link instance.

2. Compare levels in one datum with an explicit tolerance. Group near elevations as review candidates. Distinguish type values from instance overrides and missing fields from empty values.

3. Cross-check unplaced views against templates, dependent views and intentional working views. Count each affected element once per rule.

4. Return a read-only issue table with rule, element key, observed value, expected value and verification step. Report excluded categories and unavailable checks.

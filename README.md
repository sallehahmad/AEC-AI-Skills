# AEC AI Skills

Twenty-three independent workflows for architecture, engineering and construction. Each folder contains instructions for an AI agent. The S-curve generator, register checker, BIM quantity totals and revision comparison tools also run locally with Python 3.10 or later.

## Quick start

Copy one folder from skills into the agent's skills directory, or ask the agent to read its SKILL.md. Supply the relevant inputs separately. Keep working documents outside this repository. Model actions require a compatible connection and permission to edit.

Try this with invented data. Ask the document controller to compare two rows with the same drawing number and revision but different titles. Expect a conflict and a hold on both rows.

## Choose a workflow

- [aec-project-manager](skills/aec-project-manager/SKILL.md) - Build work programmes, two-week lookaheads, recovery options, S-curves, cost forecasts and client reports.

- [aec-document-controller](skills/aec-document-controller/SKILL.md) - Prepare drawing registers and draft transmittals from sheet lists or exports.
- [revit-construction-drawings](skills/revit-construction-drawings/SKILL.md) - Compose Revit drawing sheets from approved views and title block layouts.
- [revit-bim-auditor](skills/revit-bim-auditor/SKILL.md) - Audit Revit model data for naming, level, parameter and sheet inconsistencies.
- [architectural-bq-generator](skills/architectural-bq-generator/SKILL.md) - Build preliminary architectural bills of quantities from dimensioned drawings or schedules.
- [malaysia-building-review](skills/malaysia-building-review/SKILL.md) - Check Malaysian designs before layout and issue, including BOMBA access, escape routes, accessibility and local requirements. Includes a [CSV review register](skills/malaysia-building-review/assets/review.csv).
- [malaysia-building-compliance](skills/malaysia-building-compliance/SKILL.md) - Prepare a Malaysian building review matrix for accessibility, planning or building submissions.
- [aec-drawing-checker](skills/aec-drawing-checker/SKILL.md) - Review coordinated drawing sets for broken references, dimension conflicts and omissions.
- [revit-mcp-workflow](skills/revit-mcp-workflow/SKILL.md) - Plan and execute authorized Revit operations through available model connectors.
- [architectural-tender-assistant](skills/architectural-tender-assistant/SKILL.md) - Assemble tender indexes, scope schedules and clarification logs from supplied documents.
- [wtp-design-coordinator](skills/wtp-design-coordinator/SKILL.md) - Coordinate water treatment plant layouts and drawing interfaces across disciplines.
- [architectural-schematic-design](skills/architectural-schematic-design/SKILL.md) - Develop schematic layout alternatives and reconcile room programs with area limits.

## Revit to CAD

[Layered DWG export](skills/revit-cad-export/SKILL.md) includes a pyRevit button, 39 editable category and line style rules, and a DXF colour checker. The button awaits live Revit testing.

| Drawing element | CAD layer | AutoCAD colour |
| --- | --- | --- |
| Cut wall | A-WALL-CUT | Red (1) |
| Projected wall | A-WALL | Green (3) |
| Door | A-DOOR | Yellow (2) |
| Window | A-WIND | Cyan (4) |
| Structural column | S-COLS | Blue (5) |
| Cut structural column | S-COLS-CUT | Magenta (6) |

## BIM workflows

Each of these skills includes a CSV template. The quantity and comparison tools work on exported CSV data. Live modelling and geometric checks require compatible software and project inputs.

- [revit-cad-to-bim](skills/revit-cad-to-bim/SKILL.md) - Convert DWG plans into native Revit elements using verified layer mappings and control points.
- [revit-family-creator](skills/revit-family-creator/SKILL.md) - Build or revise parametric Revit families with hosting, formulas and type flex tests.
- [bim-coordinator](skills/bim-coordinator/SKILL.md) - Federate discipline models and track cross-team interface decisions through verification.
- [bim-clash-detection](skills/bim-clash-detection/SKILL.md) - Define clash tests or triage exported hard collisions, clearance infringements and duplicate hits.
- [revit-architectural-modelling](skills/revit-architectural-modelling/SKILL.md) - Create native Revit building elements and rooms from approved plans, sections and schedules.
- [bim-quantity-takeoff](skills/bim-quantity-takeoff/SKILL.md) - Measure and reconcile model quantities by work item, unit, location and measurement rule.
- [bim-execution-plan](skills/bim-execution-plan/SKILL.md) - Draft a project BEP with responsibility assignments, task delivery plans and a consolidated MIDP.
- [bim-plant-modelling](skills/bim-plant-modelling/SKILL.md) - Model process equipment, nozzles and pipe interfaces from approved plant layouts, P&IDs and vendor data.
- [bim-model-comparison](skills/bim-model-comparison/SKILL.md) - Compare two model revisions by persistent element identity and report property or geometry changes.
- [bim-4d-planning](skills/bim-4d-planning/SKILL.md) - Link model objects to programme activities and check sequence, coverage and time-based visibility.

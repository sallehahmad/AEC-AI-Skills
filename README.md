# AEC AI Skills

Eleven independent workflows for architecture, engineering and construction. Each folder contains instructions for an AI agent. The S-curve generator and register checker also run locally with Python 3.10 or later.

## Quick start

Copy one folder from skills into the agent's skills directory, or ask the agent to read its SKILL.md. Supply the relevant inputs separately. Keep working documents outside this repository. Model actions require a compatible connection and permission to edit.

Try this with invented data. Ask the document controller to compare two rows with the same drawing number and revision but different titles. Expect a conflict and a hold on both rows.

## Choose a workflow

- [aec-project-manager](skills/aec-project-manager/SKILL.md) - Build work programmes, two-week lookaheads, recovery options, S-curves, cost forecasts and client reports.

- [aec-document-controller](skills/aec-document-controller/SKILL.md) - Prepare drawing registers and draft transmittals from sheet lists or exports.
- [revit-construction-drawings](skills/revit-construction-drawings/SKILL.md) - Compose Revit drawing sheets from approved views and title block layouts.
- [revit-bim-auditor](skills/revit-bim-auditor/SKILL.md) - Audit Revit model data for naming, level, parameter and sheet inconsistencies.
- [architectural-bq-generator](skills/architectural-bq-generator/SKILL.md) - Build preliminary architectural bills of quantities from dimensioned drawings or schedules.
- [malaysia-building-compliance](skills/malaysia-building-compliance/SKILL.md) - Prepare a Malaysian building review matrix for accessibility, planning or building submissions.
- [aec-drawing-checker](skills/aec-drawing-checker/SKILL.md) - Review coordinated drawing sets for broken references, dimension conflicts and omissions.
- [revit-mcp-workflow](skills/revit-mcp-workflow/SKILL.md) - Plan and execute authorized Revit operations through available model connectors.
- [architectural-tender-assistant](skills/architectural-tender-assistant/SKILL.md) - Assemble tender indexes, scope schedules and clarification logs from supplied documents.
- [wtp-design-coordinator](skills/wtp-design-coordinator/SKILL.md) - Coordinate water treatment plant layouts and drawing interfaces across disciplines.
- [architectural-schematic-design](skills/architectural-schematic-design/SKILL.md) - Develop schematic layout alternatives and reconcile room programs with area limits.

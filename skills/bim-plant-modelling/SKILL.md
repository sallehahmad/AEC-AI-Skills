---
name: bim-plant-modelling
description: Model process equipment, nozzles and pipe interfaces from approved plant layouts, P&IDs and vendor data. Use when asked to model pumps, tanks, vessels, skids, pipework or supports in Revit or Plant 3D, or to check a plant model against a P&ID.
---

# BIM Plant Modelling

## Establish the scope

Cross-reference equipment tags, line lists and process connections with vendor drawings and layout coordinates. Use the P&ID for connectivity and dimensional sources for physical placement. Reconcile local datum and survey elevations.

For live work verify the active document and edit scope. Use reversible batches and inspect warnings before committing. Roll back failed batches. Report saved files separately from in-session changes. Without editing access, deliver a placement or constraint plan and identify untested steps.

## Carry out the work

Place tagged equipment and separate maintenance envelopes. Match nozzle IDs, orientation, size, system and elevations. Trace each line to its termination including branches and package boundaries. Leave disputed sizing, levels and process decisions on HOLD for the engineer.

Use [the CSV header](assets/register.csv) for the working register when no project format is specified. See [the invented example](assets/example.csv). Keep source references with the deliverable.

## Verify and report

Check access, removal paths, plinths, supports and penetrations in plan and section. Report disconnected ports, duplicated tags and outstanding civil or electrical interfaces. Identify provisional geometry explicitly.

## Checks and stop points

Work in this order, because each step depends on the one before: datum and grids, foundations and plinths, equipment, nozzles, main headers, branches, valves and instruments, supports, then access platforms.

| Check | Question |
| --- | --- |
| Flow direction | Do check valves, strainers and reducers face the right way? |
| Falls and vents | Do drain lines fall, and are high and low points shown where the P&ID requires them? |
| Operation | Can handwheels, gauges and sample points be reached? |
| Dismantling | Can the item be removed without cutting the main pipe? |
| Continuity | Does every line on the P&ID have one matching route in the model? |

**Example**

When a vendor drawing gives nozzle height above baseplate, add the verified baseplate elevation once. A missing baseplate datum leaves the connection on HOLD.

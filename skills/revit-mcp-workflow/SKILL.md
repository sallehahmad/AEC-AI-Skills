---
name: revit-mcp-workflow
description: Plan and run Revit operations safely through an MCP server, pyRevit, Dynamo or another live model connection. Use when an agent will read, create, edit or delete elements in an open Revit model, especially for batch changes, recovery after a timeout, or checking that a change really happened.
---

# Revit MCP workflow

Work in a live model without surprises: read first, preview, change once, then read back. A model edit needs the user's clear approval of the scope. Approval for one batch does not cover the next.

## Before connecting to the model

1. List the available tools and sort them into read and write. Read each tool's description. Do not guess parameter names.
2. Confirm the Revit version, active document, active view, selection and whether the file is workshared. If several documents are open, state which one will change.
3. Note anything that blocks an edit: an open dialog, edit mode, a read-only file, a linked document, or elements owned by another user.
4. Use one writing connection at a time. Two agents or add-ins writing together can overwrite each other.

## Read, then propose

Collect the existing elements using a stable key such as UniqueId, sheet number or mark. Sort the work into create, update, skip and blocked, using [the change plan](assets/register.csv). See [the invented example](assets/example.csv).

Show the user the counts, a few samples and the effects on hosted elements, dimensions, tags, sheets and schedules. For deletion, list the dependent elements too. Ask once, clearly.

## Write safely

- Run a pilot of one to five elements, check it, then continue in batches.
- Use one named transaction per batch so that it can be undone. Roll back the batch on an error.
- Convert units once, at the boundary. Revit stores length in decimal feet: 3,000 mm is 3,000 / 304.8 = 9.8425 ft. For Revit 2022 and later use `UnitTypeId`. `DisplayUnitType` has been removed.
- Check that a parameter exists, is not read-only and has the expected storage type before setting it.
- Collect failures and warnings. Never suppress warnings just to complete the batch.
- Do not save, sync, relinquish or export unless asked.

## Recover from a timeout

A timeout does not mean that nothing happened. Revit may still be working or may have committed the change.

1. Do not repeat the command.
2. Reconnect and confirm the same document is active.
3. Search for the intended result by its key.
4. If it exists, record it as committed. If it does not, and Revit is idle, retry once.
5. If the state is unclear, stop and ask the user to look at Revit.

## Verify and report

Read the changed values back from the model. Do not rely on the tool's success message. Compare the count before and after with the plan, and inspect a view or section for geometry changes.

Report committed, skipped, failed, rolled back and unknown separately, with element IDs. State whether the model has been saved or synced, and how to undo the change.

**Example**

A command to create 12 sheets times out. Reading the model back shows A-101 to A-107. Create only A-108 to A-112, after checking that Revit is idle. Running the full command again would fail on duplicate numbers or create unwanted sheets.

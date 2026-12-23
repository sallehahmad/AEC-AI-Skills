---
name: revit-mcp-workflow
description: Plan and execute authorized Revit operations through available model connectors.
---

# Revit Mcp Workflow

1. Discover available read and write capabilities. Confirm active document, view, selection and units. Stop on ambiguous targets. Use one writer per operation.

2. Read existing objects and stable keys. Prepare a create, update, skip table. Check editability, pinned state and ownership. Resolve unit conversions once at the boundary.

3. For authorized changes use a transaction when supported. After a timeout read back the target before retrying. Stop if state is uncertain. Never repeat a create blindly.

4. Verify changed fields by ID and report committed, skipped, rolled back and unknown outcomes. Keep save, sync and export separate unless requested.

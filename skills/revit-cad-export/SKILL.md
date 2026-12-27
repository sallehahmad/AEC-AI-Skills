---
name: revit-cad-export
description: Export a Revit view or sheet to DWG with named CAD layers, separate cut and projection colours and BYLAYER control. Audit exported DXF entities for incorrect layers and colour overrides. Use when a Revit DWG export has wrong layers, colours or line weights, or must follow a CAD layer standard.
---

# Layered Revit to CAD export

> **Status:** the DXF audit is tested. The pyRevit button has not been run in a live Revit session. Try it on a detached copy first.

Use the project CAD standard and plot style when supplied. The bundled English [layer schedule](LayeredDWG.extension/AEC.tab/Export.panel/Layered%20DWG.pushbutton/layers.csv) is an editable starting point. A line's Layer property identifies its function. Do not add visible text labels or explode blocks.

## Prepare the mapping

- Confirm view, phase, units, coordinates, xref policy and the base DWG setup. Check for existing layer modifiers that append names. Choose a setup without modifiers when exact names are required.
- Edit the CSV beside the button. Use UTF-8, six comma-separated fields without embedded commas, uppercase CAD names and ACI values 1 through 255. Match the Revit export table language. A specific subcategory wins over a blank subcategory. Blank cut fields reuse the projection rule where a cut mapping exists.
- Distinguish detail lines by actual line style. Add rows for office styles before exporting. Unclassified lines fall back to G-LINE. A generic line cannot reveal whether it represents a pipe or wall. Unmatched categories keep their base mappings.
- Compare the selected colours against the project's CTB or STB. Preserve approved lineweights. ACI selection alone cannot guarantee printed thickness.

## Export a pilot

Copy [LayeredDWG.extension](LayeredDWG.extension) into a pyRevit extensions directory and reload pyRevit. Keep the CSV and Python files together. Activate a printable plan or sheet and choose AEC → Export → Layered DWG. Select a base setup and confirm the active document and view. Choose an output location. The button uses temporary options and a fresh subfolder. Review mapped and unmatched rows in the output before issuing.

For manual use, duplicate the DWG setup in Revit. Enter the CSV names and colour indices in the projection and cut columns on Layers. Select BYLAYER without overrides and indexed colours. Export the same view. The CSV is a reference for this route, not a native Revit import file.

## Check delivery

In CAD, isolate A-WALL, A-WALL-CUT, A-DOOR and G-DIMS where present. Check a cut wall is red (1), a projected wall green (3), a door yellow (2) and dimensions foreground (7) with the default schedule. Check line types, hatch density, annotation size and the plotted PDF at issue scale. Inspect filters and linked views because BYLAYER can discard view overrides.

Save a DXF copy of the delivered DWG in CAD. From this folder run with Python 3.10+. The audit needs one extra package.

```sh
python -m pip install "ezdxf>=1.1"
python audit.py drawing.dxf > review.csv
```

Review findings by entity handle. Exit 1 indicates findings or an empty drawing. Exit 2 means ezdxf or the file name is missing. The report includes block definitions, including unused ones. Layer 0 and BYBLOCK can be intentional. Inspect external references separately. A clean report checks names and colours only. Verify category assignment visually against Revit.

The pyRevit button awaits live host verification. Record the Revit version, setup, mapped exceptions, saved output and plot review before wider use.

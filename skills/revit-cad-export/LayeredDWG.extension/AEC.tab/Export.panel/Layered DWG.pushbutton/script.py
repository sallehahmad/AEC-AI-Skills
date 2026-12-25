"""Export the active printable view with the adjacent ACI mapping."""
import os
import tempfile
import sys
from System.Collections.Generic import List
from pyrevit import DB, forms, revit, script
sys.path.insert(0, os.path.dirname(__file__))
from layer_rules import read_rules, apply_rules

doc = revit.doc
view = doc.ActiveView
if not view.CanBePrinted:
    forms.alert("Activate a printable view or sheet.", exitscript=True)

names = list(DB.BaseExportOptions.GetPredefinedSetupNames(doc))
choice = forms.SelectFromList.show(["<Revit defaults>"] + names,
                                   title="Base DWG setup")
if not choice:
    script.exit()
opts = (DB.DWGExportOptions() if choice == "<Revit defaults>" else
        DB.DWGExportOptions.GetPredefinedOptions(doc, choice))
opts.Colors = DB.ExportColorMode.IndexColors
opts.PropOverrides = DB.PropOverrideMode.ByLayer
table = opts.GetExportLayerTable()
rules = read_rules(os.path.join(os.path.dirname(__file__), "layers.csv"))
mapped, skipped = apply_rules(table, rules)
if not mapped:
    forms.alert("No categories matched. Check setup and language.", exitscript=True)
opts.SetExportLayerTable(table)
for row in mapped:
    print(row)
for row in skipped:
    print("Unmapped: " + row)
if not forms.alert("Export {0} / {1}?\n{2} mapped rows, {3} unchanged. "
                   "View overrides will be omitted. Check units and coordinates "
                   "in your base setup.".format(doc.Title, view.Name, len(mapped),
                                                len(skipped)), yes=True, no=True):
    script.exit()
root = forms.pick_folder()
if not root:
    script.exit()
folder = tempfile.mkdtemp(prefix="LayeredDWG_", dir=root)
ids = List[DB.ElementId]()
ids.Add(view.Id)
ok = doc.Export(folder, "View_" + str(view.Id), ids, opts)
if not ok or not any(f.lower().endswith(".dwg") for f in os.listdir(folder)):
    raise RuntimeError("Check incomplete export in " + folder)
print("DWG output: " + folder)

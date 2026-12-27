"""Audit a DXF saved from the DWG. Exit 1 for findings."""
import csv
from pathlib import Path
import sys

try:
    import ezdxf
except ImportError:
    print("This audit needs the ezdxf package. Run: python -m pip install ezdxf", file=sys.stderr)
    sys.exit(2)

button = Path(__file__).parent / "LayeredDWG.extension/AEC.tab/Export.panel/Layered DWG.pushbutton"
sys.path.insert(0, str(button))
from layer_rules import read_rules


def audit(doc):
    expected = {}
    for layer, aci, cut, pen in read_rules(button / "layers.csv").values():
        expected.update({layer: aci, cut: pen})
    for block in doc.blocks:
        for entity in block:
            if not entity.dxf.is_supported("layer"):
                continue
            name = entity.dxf.layer
            issues = []
            if name not in expected:
                issues.append("review layer")
            elif name not in doc.layers:
                issues.append("missing layer")
            else:
                layer = doc.layers.get(name)
                if layer.color != expected[name] or layer.dxf.hasattr("true_color"):
                    issues.append("layer colour mismatch")
            if entity.dxf.get("color", 256) != 256 or entity.dxf.hasattr("true_color"):
                issues.append("entity colour override")
            yield (block.name, entity.dxf.handle, entity.dxftype(), name,
                   expected.get(name, ""), " / ".join(issues) or "OK")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python audit.py drawing.dxf", file=sys.stderr)
        sys.exit(2)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["space", "handle", "type", "layer", "expected_aci", "result"])
    count = findings = 0
    for row in audit(ezdxf.readfile(sys.argv[1])):
        writer.writerow(row)
        count += 1
        findings += row[-1] != "OK"
    print(count, "entities,", findings, "to review", file=sys.stderr)
    sys.exit(int(bool(findings) or not count))

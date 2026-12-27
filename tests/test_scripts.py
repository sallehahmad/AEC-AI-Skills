"""Run every bundled script the way a user would. From the repository root:

    python -m unittest discover -s tests -v
"""
import csv
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
HAS_EZDXF = importlib.util.find_spec("ezdxf") is not None


def run(script, *args):
    return subprocess.run([sys.executable, str(SKILLS / script), *map(str, args)],
                          capture_output=True, text=True, encoding="utf-8")


class TempCase(unittest.TestCase):
    def setUp(self):
        holder = tempfile.TemporaryDirectory()
        self.addCleanup(holder.cleanup)
        self.folder = Path(holder.name)

    def write(self, name, text):
        path = self.folder / name
        path.write_text(text, encoding="utf-8")
        return path


class ReferenceChecker(TempCase):
    script = "aec-drawing-checker/scripts/check_references.py"
    assets = SKILLS / "aec-drawing-checker/assets"

    def test_example_finds_missing_sheet_and_detail(self):
        result = run(self.script, self.assets / "index.csv", self.assets / "callouts.csv")
        self.assertEqual(result.returncode, 1)
        self.assertIn("4/A-501: detail not found on target sheet", result.stdout)
        self.assertIn("1/A-502: target sheet not in index", result.stdout)
        self.assertIn("2/A-501 is never called up", result.stdout)

    def test_uncalled_detail_alone_is_not_a_failure(self):
        callouts = self.write("c.csv", "source_sheet,location,target_detail,target_sheet\nA-101,B/3,1,A-301\n")
        self.assertEqual(run(self.script, self.assets / "index.csv", callouts).returncode, 0)


class BillOfQuantities(TempCase):
    script = "architectural-bq-generator/scripts/bq.py"
    header = "item,location,description,unit,count,length_m,width_m,height_m,deduction,source\n"

    def test_example_totals(self):
        result = run(self.script, SKILLS / "architectural-bq-generator/assets/example.csv", "--totals")
        self.assertEqual(result.returncode, 0, result.stderr)
        net = {row["item"]: row["net"] for row in csv.DictReader(result.stdout.splitlines())}
        # W1: (6 x 3 - 2) + (2 x 4.25 x 3 - 1.8) = 16 + 23.7
        self.assertEqual(net, {"W1": "39.70", "P1": "14.67", "S1": "13.70", "D1": "5", "C1": "1.44"})

    def test_rejects_unsafe_rows(self):
        cases = {
            "missing dimension": "W1,L1,Wall,m2,1,6,,,,A-101\n",
            "deduction too large": "W1,L1,Wall,m2,1,6,,3,19,A-101\n",
            "no source": "W1,L1,Wall,m2,1,6,,3,,\n",
            "negative": "W1,L1,Wall,m2,1,-6,,3,,A-101\n",
            "mixed units": "W1,L1,Wall,m2,1,6,,3,,A-101\nW1,L2,Wall,m,1,6,,,,A-101\n",
        }
        for name, rows in cases.items():
            with self.subTest(name):
                result = run(self.script, self.write("bq.csv", self.header + rows))
                self.assertEqual((result.returncode, result.stdout), (2, ""))


class BimTools(TempCase):
    def test_quantity_totals(self):
        script = "bim-quantity-takeoff/scripts/total.py"
        result = run(script, SKILLS / "bim-quantity-takeoff/assets/example.csv")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("W1 Blockwork wall,Zone A,m2,39.70", result.stdout)

    def test_revision_comparison(self):
        assets = SKILLS / "bim-model-comparison/assets"
        result = run("bim-model-comparison/scripts/compare.py",
                     assets / "before.csv", assets / "after.csv", 2)
        self.assertEqual(result.returncode, 0, result.stderr)
        status = {row["uid"]: row["status"] for row in csv.DictReader(result.stdout.splitlines())}
        self.assertEqual(status, {"uid-0912": "within_scope_unchanged", "uid-1201": "type+moved",
                                  "uid-1202": "missing", "uid-1203": "added"})


@unittest.skipUnless(HAS_EZDXF, "ezdxf is not installed")
class DxfAudit(TempCase):
    def audit(self, layer_colour, **entity):
        import ezdxf
        drawing = ezdxf.new()
        drawing.layers.add("A-WALL", color=layer_colour)
        drawing.modelspace().add_line((0, 0), (1, 0), dxfattribs={"layer": "A-WALL", **entity})
        path = self.folder / "test.dxf"
        drawing.saveas(path)
        return run("revit-cad-export/audit.py", path)

    def test_correct_layer_passes(self):
        result = self.audit(3)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_wrong_colours_are_reported(self):
        self.assertIn("layer colour mismatch", self.audit(1).stdout)
        self.assertIn("entity colour override", self.audit(3, color=1).stdout)


class SkillFiles(unittest.TestCase):
    def test_every_skill_has_name_and_trigger(self):
        for path in SKILLS.glob("*/SKILL.md"):
            with self.subTest(path.parent.name):
                lines = path.read_text(encoding="utf-8").splitlines()
                self.assertEqual(lines[0], "---")
                self.assertEqual(lines[1], f"name: {path.parent.name}")
                self.assertTrue(lines[2].startswith("description: "))
                description = lines[2].removeprefix("description: ")
                self.assertNotIn(": ", description)
                self.assertLessEqual(len(description), 1024)
                self.assertIn("use ", description.lower())

    def test_linked_files_exist(self):
        import re
        from urllib.parse import unquote
        for path in [ROOT / "README.md", *SKILLS.rglob("*.md")]:
            for link in re.findall(r"\]\((?!https?:|#)([^)#]+)", path.read_text(encoding="utf-8")):
                with self.subTest(file=str(path.relative_to(ROOT)), link=link):
                    self.assertTrue((path.parent / unquote(link)).exists())

    def test_csv_rows_match_their_headers(self):
        for path in SKILLS.rglob("*.csv"):
            with self.subTest(str(path.relative_to(ROOT))):
                with path.open(encoding="utf-8-sig", newline="") as stream:
                    header, *rows = csv.reader(stream)
                self.assertTrue(all(len(row) == len(header) for row in rows))
                template = path.with_name("register.csv")
                if path.name == "example.csv" and template.exists():
                    self.assertEqual(template.read_text(encoding="utf-8-sig").strip().split(","), header)


if __name__ == "__main__":
    unittest.main()

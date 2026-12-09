"""Checks for desk_export.py (SHULL-CHG-0127).

    python3 scripts/test_desk_export.py
"""
import os, sys, unittest
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import desk_export as de

BOLD = """# SHULL-CHG-0900 — Bold record

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0900 |
| **Date** | 2026-12-01 |
| **Risk** | Low |
| **Decision** | Approved by the user. |
| **Status** | **IMPLEMENTED** |
"""

PLAIN = BOLD.replace("**", "").replace("0900", "0901") + """
## Schedule

| Date | Event |
|---|---|
| Monday | Quiz |
"""


class UnboldedFields(unittest.TestCase):
    def test_bold_record_unchanged(self):
        d = de.record(Path("SHULL-CHG-0900-bold.md"), BOLD)["data"]
        self.assertEqual((d["status"], d["date"], d["risk"]), ("IMPLEMENTED", "2026-12-01", "Low"))

    def test_unbolded_field_names_are_read(self):
        d = de.record(Path("SHULL-CHG-0901-plain.md"), PLAIN)["data"]
        self.assertEqual(d["status"], "IMPLEMENTED")
        self.assertEqual(d["date"], "2026-12-01")
        self.assertEqual(d["risk"], "Low")
        self.assertEqual(d["decision"], "Approved by the user.")

    def test_body_table_is_not_read_as_a_field(self):
        # The first Date row is the field; a later body-table "Date" must not replace it,
        # and a name outside the known fields is never read.
        rows = de.table(PLAIN + "| Colour | Blue |\n")
        self.assertEqual(rows["date"], "2026-12-01")
        self.assertNotIn("colour", rows)
        self.assertNotIn("monday", rows)

    def test_shipped_unbolded_records_now_read(self):
        for stem in ("SHULL-CHG-0106-textbook-page-designer", "SHULL-CHG-0107-textbook-reading-and-tear-off"):
            f = de.PROPOSALS / (stem + ".md")
            d = de.record(f, f.read_text(encoding="utf-8"))["data"]
            self.assertNotEqual(d["status"], "UNKNOWN", stem)
            self.assertTrue(d["date"], stem)


if __name__ == "__main__":
    unittest.main()

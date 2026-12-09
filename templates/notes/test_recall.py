#!/usr/bin/env python3
"""The guided-notes refusals in recall.py, proved both ways.

    python3 templates/notes/test_recall.py

The inline-blank rule is SHULL-CHG-0069 (rule: brand/SHULL_DESIGN_SYSTEM.md section 11).
"""
import io, os, sys, unittest
from contextlib import redirect_stderr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import recall  # noqa: E402


def spec(cue, notes=None, fields=None):
    row = {"cues": [cue], "notes": notes or ["Mass is the amount of matter."]}
    s = {"sectionsContent": [{"code": "1.1", "rows": [row]}]}
    if fields:
        s["fields"] = fields
    return s


def run_check(s):
    err = io.StringIO()
    with redirect_stderr(err):
        rc = recall.check(s, "test")
    return rc, err.getvalue()


class InlineBlanks(unittest.TestCase):
    def test_refuses_an_inline_blank_in_a_cue(self):
        rc, msg = run_check(spec("Matter: anything that has _______ and takes up ________."))
        self.assertEqual(rc, 1)
        self.assertIn("no inline fill-in blanks", msg)
        self.assertIn("1.1", msg)

    def test_refuses_an_inline_blank_in_a_notes_line(self):
        rc, _ = run_check(spec("Definition - mass", notes=["Mass is ______."]))
        self.assertEqual(rc, 1)

    def test_accepts_a_cue_with_no_blank(self):
        rc, msg = run_check(spec("Definition - matter"))
        self.assertEqual((rc, msg), (0, ""))

    def test_header_fields_are_exempt(self):
        rc, _ = run_check(spec("Definition - matter",
                               fields="NAME  __________   DATE  ______"))
        self.assertEqual(rc, 0)

    def test_a_question_is_still_refused(self):
        rc, msg = run_check(spec("What is matter?"))
        self.assertEqual(rc, 1)
        self.assertIn("strictly recall", msg)

    def test_both_refusals_report_together(self):
        s = spec("What is matter?", notes=["It has ______."])
        rc, msg = run_check(s)
        self.assertEqual(rc, 1)
        self.assertIn("no inline fill-in blanks", msg)
        self.assertIn("strictly recall", msg)


if __name__ == "__main__":
    unittest.main()

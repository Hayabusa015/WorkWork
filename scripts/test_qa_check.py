"""Checks for qa_check.py's own logic: codes, key names, the job's list (SHULL-CHG-0179).

    python3 scripts/test_qa_check.py
"""
import os, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import qa_check as qa


class Codes(unittest.TestCase):
    def test_real_code_passes(self):
        ok, detail = qa.check_codes("C1.1 Practice Set - Lab Safety.docx")
        self.assertTrue(ok, detail)

    def test_missing_code_fails(self):
        ok, detail = qa.check_codes("C1.9 Practice Set - Nothing.docx")
        self.assertFalse(ok)
        self.assertIn("is NOT", detail)

    def test_unit_level_name_has_no_code(self):
        self.assertIsNone(qa.check_codes("C Unit 6 Roadmap - Nomenclature.pdf"))


class Keys(unittest.TestCase):
    def test_key_names(self):
        for n in ("P Midterm Test A Key - Units 1-4 Written", "SHULL_CHEM_Practice_Set_U02_S02.3_Longhand_Key", "C6.2 Practice Set Key"):
            self.assertTrue(qa.IS_KEY.search(n), n)
        for n in ("C6.2 Practice Set - Keyboard Skills", "P Midterm Test A - Units 1-4 Written"):
            self.assertFalse(qa.IS_KEY.search(n), n)


class JobList(unittest.TestCase):
    def test_missing_and_extra_names_fail(self):
        d = tempfile.mkdtemp()
        open(os.path.join(d, "extra.docx"), "w").close()
        open(os.path.join(d, "prompt.md"), "w").close()
        p = subprocess.run([sys.executable, os.path.join(HERE, "qa_check.py"), d, "--expect", "wanted.pdf"],
                           capture_output=True, text=True)
        self.assertEqual(p.returncode, 1)
        self.assertIn("missing: wanted.pdf", p.stdout)
        self.assertIn("not in the job's list: extra.docx", p.stdout)
        self.assertNotIn("prompt.md", p.stdout)

    def test_bad_target_is_an_argument_error(self):
        p = subprocess.run([sys.executable, os.path.join(HERE, "qa_check.py"), "/no/such/folder"], capture_output=True, text=True)
        self.assertEqual(p.returncode, 2)


if __name__ == "__main__":
    unittest.main()

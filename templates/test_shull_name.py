"""Pins templates/_shull_name.py to the worked examples in standards/NAMING.md §2, including the
one-letter course prefix (SHULL-CHG-0148), and pins its COURSE_LETTER map to shull_name.cjs.
Run: python3 -m unittest templates/test_shull_name.py"""
import json, os, shutil, subprocess, sys, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _shull_name import document_name, reference_titles, course_letter, COURSE_LETTER, exam_units


class NamingExamples(unittest.TestCase):
    def test_section_level_each_course(self):
        self.assertEqual(document_name("Practice_Set", ["5.3"], 5, topic="Moles", course="chemistry"),
                         "C5.3 Practice Set - Moles.docx")
        self.assertEqual(document_name("Practice_Set", ["5.3"], 5, topic="Moles", key=True, ext="pdf",
                                       course="chemistry"),
                         "C5.3 Practice Set Key - Moles.pdf")
        self.assertEqual(document_name("Lab", ["1.3"], 1, topic="Motion Graphs", ext="pdf", course="physics"),
                         "P1.3 Lab - Motion Graphs.pdf")
        self.assertEqual(document_name("Lab", ["1.3"], 1, topic="Motion Graphs", key=True, ext="pdf",
                                       course="physics"),
                         "P1.3 Lab Key - Motion Graphs.pdf")
        self.assertEqual(document_name("Slides", ["4.2"], 4, ext="pptx", course="geology"), "G4.2 Slides.pptx")
        self.assertEqual(document_name("Practice_Set", ["2.3"], 2, topic="Electron Configs",
                                       descriptor="Longhand", course="chemistry"),
                         "C2.3 Practice Set - Electron Configs Longhand.docx")
        self.assertEqual(document_name("Lab", ["1.3"], 1, ext="pdf", course="physics"), "P1.3 Lab.pdf")

    def test_unit_level_each_course(self):
        self.assertEqual(document_name("Study_Guide", ["6.1", "6.2"], 6, unit_title="Nomenclature", ext="pdf",
                                       course="chemistry"),
                         "C Unit 6 Study Guide - Nomenclature.pdf")
        self.assertEqual(document_name("Guided_Notes", ["1.1", "1.2"], 1, unit_title="Matter & Atoms",
                                       course="chemistry"),
                         "C Unit 1 Guided Notes - Matter & Atoms.docx")
        self.assertEqual(document_name("Test", ["1.1", "1.2"], 1, unit_title="1D Motion", version="B",
                                       course="physics"),
                         "P Unit 1 Test B - 1D Motion.docx")
        self.assertEqual(document_name("Roadmap", ["a", "b"], 4, ext="pdf", course="geology"),
                         "G Unit 4 Roadmap.pdf")

    def test_course_level_reference(self):
        for topic in ("Polyatomic Ions", "Multi-Charge Metals", "Full Packet"):
            self.assertEqual(document_name("Reference", [], None, topic=topic, scope="course", course="chemistry"),
                             f"C Reference - {topic}.pdf")
        self.assertEqual(document_name("Reference", [], None, topic="Course Outline", scope="course",
                                       course="physics"), "P Reference - Course Outline.pdf")
        self.assertEqual(document_name("Reference", [], None, topic="Course Outline", scope="course",
                                       course="geology"), "G Reference - Course Outline.pdf")
        with self.assertRaisesRegex(ValueError, "Reference only"):
            document_name("Organizer", [], None, topic="Naming", scope="course", course="chemistry")
        with self.assertRaisesRegex(ValueError, "always has a topic"):
            document_name("Reference", [], None, scope="course", course="chemistry")
        with self.assertRaisesRegex(ValueError, "limit is 20"):
            document_name("Reference", [], None, topic="Metals with Multiple Charges", scope="course",
                          course="chemistry")

    def test_exam_level(self):
        # The worked examples in standards/NAMING.md §2 (SHULL-CHG-0166).
        self.assertEqual(document_name("Study_Guide", [], None, scope="midterm", units=[1, 2, 3, 4], course="chemistry"),
                         "C Midterm Study Guide - Units 1-4.docx")
        self.assertEqual(document_name("Test", [], None, scope="midterm", units=[1, 2, 3, 4], version="A", course="chemistry"),
                         "C Midterm Test A - Units 1-4.docx")
        self.assertEqual(document_name("Test", [], None, scope="final", units=range(1, 9), key=True, course="chemistry"),
                         "C Final Test Key - Units 1-8.docx")
        self.assertEqual(document_name("Test", [], None, scope="midterm", units=[1, 2, 3, 4], version="A", key=True,
                                       course="chemistry"), "C Midterm Test A Key - Units 1-4.docx")
        self.assertEqual(exam_units([4, 1, 2]), "Units 1, 2 and 4")
        self.assertEqual(exam_units([1, 3]), "Units 1 and 3")
        self.assertEqual(exam_units([0, 1, 2, 3]), "Units 0-3")
        with self.assertRaisesRegex(ValueError, "Study_Guide or Test only"):
            document_name("Lab", [], None, scope="final", units=[1, 2], course="physics")
        with self.assertRaisesRegex(ValueError, "no version letter"):
            document_name("Study_Guide", [], None, scope="final", units=[1, 2], version="A", course="geology")
        with self.assertRaisesRegex(ValueError, "two or more units"):
            document_name("Test", [], None, scope="final", units=[3], course="geology")

    def test_exam_written_descriptor(self):
        # SHULL-CHG-0170: descriptor "Written" after the units; version and Key keep their place.
        for course, L in (("chemistry", "C"), ("physics", "P"), ("geology", "G")):
            for v in "ABC":
                self.assertEqual(document_name("Test", [], None, scope="midterm", units=[1, 2, 3, 4], version=v,
                                               descriptor="Written", course=course),
                                 f"{L} Midterm Test {v} - Units 1-4 Written.docx")
                self.assertEqual(document_name("Test", [], None, scope="final", units=[1, 2, 3, 4], version=v, key=True,
                                               descriptor="Written", course=course),
                                 f"{L} Final Test {v} Key - Units 1-4 Written.docx")
        # The multiple-choice names are unchanged.
        self.assertEqual(document_name("Test", [], None, scope="midterm", units=[1, 2, 3, 4], version="A", course="physics"),
                         "P Midterm Test A - Units 1-4.docx")
        self.assertEqual(document_name("Test", [], None, scope="midterm", units=[1, 2, 4], version="A", descriptor="Written",
                                       course="physics"), "P Midterm Test A - Units 1, 2 and 4 Written.docx")
        self.assertEqual(document_name("Test", [], None, scope="midterm", units=[1, 2], descriptor="", course="physics"),
                         "P Midterm Test - Units 1-2.docx")
        for bad in ("Longhand", "written", "Problems"):
            with self.assertRaisesRegex(ValueError, "no descriptor except"):
                document_name("Test", [], None, scope="midterm", units=[1, 2], descriptor=bad, course="physics")
        with self.assertRaisesRegex(ValueError, "for Test only"):
            document_name("Study_Guide", [], None, scope="midterm", units=[1, 2], descriptor="Written", course="physics")

    def test_exam_names_match_js_helper(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node is not installed")
        cases = [("Study_Guide", "midterm", [1, 2, 3, 4], None, False), ("Test", "final", [4, 1, 2], "B", True),
                 ("Test", "midterm", [0, 1, 2, 3], "A", False), ("Test", "midterm", [1, 2, 3, 4], "B", True, "Written"),
                 ("Test", "final", [1, 2, 4], "C", False, "Written")]
        js = ("const n=require(process.argv[1]);const c=JSON.parse(process.argv[2]);"
              "process.stdout.write(JSON.stringify(c.map(([type,scope,units,version,key,descriptor])=>"
              "n.documentName({course:'physics',type,scope,units,version,key,descriptor}))))")
        out = subprocess.run([node, "-e", js, os.path.join(HERE, "shull_name.cjs"), json.dumps(cases)],
                             capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(out.stdout),
                         [document_name(t, [], None, scope=s, units=u, version=v, key=k, descriptor=(c[5] if len(c) > 5 else None),
                                        course="physics") for c in cases for t, s, u, v, k in [c[:5]]])

    def test_course_letter_and_short_forms(self):
        for forms, letter in ((("chemistry", "chem", "CHEM", "Chemistry"), "C"),
                              (("physics", "phys", "PHYS"), "P"),
                              (("geology", "geo", "GEO"), "G")):
            for f in forms:
                self.assertEqual(course_letter(f), letter)
        for bad in ("biology", "", None, "C"):
            with self.assertRaisesRegex(ValueError, "unknown course"):
                course_letter(bad)
        with self.assertRaisesRegex(ValueError, "unknown course"):
            document_name("Lab", ["1.3"], 1, course="biology")
        with self.assertRaises(TypeError):
            document_name("Lab", ["1.3"], 1)  # the course is required

    def test_topic_limit(self):
        with self.assertRaisesRegex(ValueError, "limit is 20"):
            document_name("Lab", ["1.3"], 1, topic="Position-Velocity-Acceleration Graphing", course="physics")

    def test_letter_map_matches_js_helper(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node is not installed")
        out = subprocess.run([node, "-e", "process.stdout.write(JSON.stringify(require(process.argv[1]).COURSE_LETTER))",
                              os.path.join(HERE, "shull_name.cjs")], capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(out.stdout), COURSE_LETTER)

    def test_reference_titles_reads_ref_rows(self):
        self.assertIsInstance(reference_titles("chemistry"), list)
        self.assertEqual(reference_titles("no-such-course"), [])


if __name__ == "__main__":
    unittest.main()

"""Exercise the shared header itself, including changes a file-existence test misses."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from check_factory_template import worksheet_headers
from docx import Document
from docx.shared import Pt
from _shull_docx import Palette, TEXT_W_IN, print_header, apply_binding, page_setup


class FactoryHeaderTests(unittest.TestCase):
    def test_student_and_key(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "fixture.docx"
            ticket = dict(course="physics", unit=1)
            resource = dict(sections=["1.2"])
            for role in ("student", "key"):
                label = "Practice Set" + (" · Answer Key" if role == "key" else "")
                doc = Document()
                page_setup(doc)
                print_header(doc, Palette("physics"), unit=1, code="U01 / S1.2",
                             kind=label, title="Fixture", width=TEXT_W_IN)
                apply_binding(doc)
                doc.save(path)
                self.assertTrue(worksheet_headers(path, ticket, resource, role))
                for change in ("school", "title size", "code", "font", "rule"):
                    with self.subTest(role=role, change=change):
                        doc.save(path)
                        bad = Document(path)
                        table = bad.tables[0]
                        title = table.cell(0, 0).paragraphs[1].runs[-1]
                        if change == "school":
                            table.cell(0, 1).paragraphs[1].text = "Different School"
                        elif change == "title size":
                            title.font.size = Pt(25)
                        elif change == "code":
                            table.cell(0, 0).paragraphs[0].runs[-2].text = "U01 / S1.3"
                        elif change == "font":
                            title.font.name = "Times New Roman"
                        else:
                            rule = table._tbl.xpath(".//w:tcBorders/w:bottom")[0]
                            rule.getparent().remove(rule)
                        bad.save(path)
                        with self.assertRaises(ValueError):
                            worksheet_headers(path, ticket, resource, role)


if __name__ == "__main__":
    unittest.main()

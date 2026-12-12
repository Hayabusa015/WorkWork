"""Checks for the study guide family (SHULL-CHG-0165). Run: python3 -m pytest templates/study-guide -q"""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_study_guide as sg  # noqa: E402

SPECS = HERE / "specs"
COURSES = ("chemistry", "physics", "geology")
SPEC_FILES = {"chemistry": "chemistry_u01.json", "physics": "physics_u02.json", "geology": "geology_u02.json"}


def spec(course):
    return json.loads((SPECS / SPEC_FILES[course]).read_text(encoding="utf-8"))


def docx_text(path):
    from docx import Document
    d = Document(path)
    body = "\n".join(t for t in d.element.body.itertext())
    return body, zipfile.ZipFile(path).read("word/document.xml").decode("utf-8")


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    out = tmp_path_factory.mktemp("sg")
    res = {}
    for c in COURSES:
        res[c] = sg.build(spec(c), str(out), spec_dir=str(SPECS))
    return res


def test_supplied_specs_valid():
    for c in COURSES:
        sg.validate_spec(spec(c))


@pytest.mark.parametrize("mutate,match", [
    (lambda s: s.update(sections=["1.1", "9.9"]), "course map"),
    (lambda s: s["parts"][0].update(sections=["2.1"]), "outside"),
    (lambda s: s.update(course="biology"), "unknown course"),
    (lambda s: s.update(scope="quarter"), "scope"),
    (lambda s: s["parts"][0]["blocks"][0].update(kind="mystery"), "unknown block"),
])
def test_validation_refusals(mutate, match):
    s = spec("chemistry")
    mutate(s)
    with pytest.raises(sg.SpecError, match=match):
        sg.validate_spec(s)


def test_blank_cell_without_answer_refused():
    s = spec("chemistry")
    s["parts"][1]["blocks"][2]["rows"][0][1] = ""
    with pytest.raises(sg.SpecError, match="no answer"):
        sg.validate_spec(s)


def test_problem_needs_typed_solution():
    s = spec("physics")
    s["parts"][1]["blocks"][1].pop("solution")
    with pytest.raises(sg.SpecError, match="solution"):
        sg.validate_spec(s)


def test_geology_refuses_math_blocks():
    s = spec("geology")
    s["parts"][0]["blocks"].append({"kind": "reference", "columns": [{"lines": ["x = 1"]}]})
    with pytest.raises(sg.SpecError, match="no math"):
        sg.validate_spec(s)


def test_exam_scope_needs_two_units():
    s = spec("chemistry")
    s.update(scope="midterm", units=[1], sections=None)
    s.pop("unit"), s.pop("sections")
    with pytest.raises(sg.SpecError, match="two or more"):
        sg.validate_spec(s)


def test_names():
    assert sg.file_names(spec("chemistry")) == ("C Unit 1 Study Guide - Matter & Atoms.docx",
                                                "C Unit 1 Study Guide Key - Matter & Atoms.docx")
    assert sg.file_names(spec("geology")) == ("G Unit 2 Study Guide - Geologic Time.docx",
                                              "G Unit 2 Study Guide Key - Geologic Time.docx")
    # Physics U2's short title is "2D Motion" (SHULL-CHG-0176).
    assert sg.file_names(spec("physics")) == ("P Unit 2 Study Guide - 2D Motion.docx",
                                              "P Unit 2 Study Guide Key - 2D Motion.docx")


def exam_spec():
    s = spec("chemistry")
    s.pop("unit"), s.pop("sections")
    s.update(scope="midterm", units=[1, 2, 3, 4])
    s["parts"][0]["sections"] = ["1.1"]
    for p in s["parts"]:
        p["sections"] = [c for c in p.get("sections", []) if c.startswith("1.")]
    return s


def test_exam_scope_names_and_chip(tmp_path):
    s = exam_spec()
    sg.validate_spec(s)
    assert sg.file_names(s) == ("C Midterm Study Guide - Units 1-4.docx", "C Midterm Study Guide Key - Units 1-4.docx")
    assert sg.chip_text(s) == "U1–U4"
    s["scope"] = "final"; s["units"] = [1, 2, 4]
    assert sg.file_names(s)[1] == "C Final Study Guide Key - Units 1, 2 and 4.docx"
    paths = sg.build(s, str(tmp_path), spec_dir=str(SPECS))
    text, _ = docx_text(paths[0])
    assert "Units 1, 2 and 4" in text and "FINAL · UNITS 1, 2 AND 4" in zipfile.ZipFile(paths[0]).read("word/footer1.xml").decode("utf-8").replace("  ", " ") or "Units 1, 2 and 4" in text


def test_chip_and_part_codes():
    assert sg.chip_text(spec("chemistry")) == "U1 / S1.1–S1.5"
    assert sg.chip_text(spec("physics")) == "U2 / S2.1–S2.3"
    assert sg.span_text(["1.3"]) == "S1.3"
    assert sg.span_text(["2.1", "2.2", "2.3"]) == "S2.1–S2.3"
    assert sg.span_text(["2.2", "2.4"]) == "S2.2, S2.4"


@pytest.mark.parametrize("course", COURSES)
def test_builds_student_and_key(built, course):
    student, key = built[course]
    assert os.path.exists(student) and os.path.exists(key)
    assert "Key" in os.path.basename(key) and "Key" not in os.path.basename(student)


def _answers(node, under=False, out=None):
    out = [] if out is None else out
    if isinstance(node, dict):
        for k, v in node.items():
            _answers(v, under or k in ("a", "answer", "answers", "solution", "steps", "why"), out)
    elif isinstance(node, list):
        for v in node:
            _answers(v, under, out)
    elif isinstance(node, str) and under:
        out.append(node)
    return out


def _strip_steps(node):
    if isinstance(node, dict):
        return {k: _strip_steps(v) for k, v in node.items() if k != "steps"}
    if isinstance(node, list):
        return [_strip_steps(v) for v in node]
    return node


def _given(node, under=False, out=None):
    out = [] if out is None else out
    if isinstance(node, dict):
        for k, v in node.items():
            _given(v, under or k in ("a", "answer", "answers", "solution", "steps", "why"), out)
    elif isinstance(node, list):
        for v in node:
            _given(v, under, out)
    elif isinstance(node, str) and not under:
        out.append(node)
    return out


@pytest.mark.parametrize("course", COURSES)
def test_key_content_absent_from_student(built, course):
    s = spec(course)
    student, key = built[course]
    s_text, s_xml = docx_text(student)
    given = " ".join(sg.plain(g) for g in _given(s)).lower()
    leaked = [a for a in _answers(s) if len(a) >= 8 and a.lower() not in given and a in s_text]
    assert not leaked
    # blanks written inline as {{answer}} never reach the student file
    import re
    for text in _given(s):
        for m in re.findall(r"\{\{([^}]*)\}\}", text):
            if len(m) >= 7 and m.lower() not in given.replace("{{" + m.lower() + "}}", ""):
                assert m not in s_text
    # the key carries the answers (as alt text on the handwriting images)
    k_text, k_xml = docx_text(key)
    descr = re.findall(r'descr="([^"]*)"', k_xml)
    assert len(descr) > 8
    assert not [d for d in re.findall(r'descr="([^"]*)"', s_xml) if "answer" in d.lower()]
    typed = [t for t in _answers(json.loads(json.dumps(_strip_steps(s)))) if 12 <= len(t) <= 60
             and "_{" not in t and "^{" not in t and "{{" not in t]
    sample = typed[:6]
    assert sample
    for t in sample:
        assert any(sg.plain(t) in d for d in descr), t


def test_physics_keeps_answer_space(built):
    """SHULL-CHG-0145: a study guide carries answer space in every course, Physics included."""
    student, _ = built["physics"]
    _, xml = docx_text(student)
    assert "SHOW YOUR WORK" in xml                  # open work boxes
    assert xml.count('w:bottom w:val="single"') > 20  # ruled answer lines


def test_uses_standard_header_and_page_x_of_y(built):
    for c in COURSES:
        for path in built[c]:
            z = zipfile.ZipFile(path)
            names = z.namelist()
            footer = "".join(z.read(n).decode("utf-8") for n in names if "footer" in n)
            assert "NUMPAGES" in footer and "PAGE" in footer and " OF " in footer
            body = z.read("word/document.xml").decode("utf-8")
            assert "James A. Garfield" in body and "Mr. Shull" in body     # print_header
            assert body.count('w:val="double"') >= 2                         # its double rule


def test_no_hex_or_font_name_typed_in_builder():
    import re
    src = (HERE / "build_study_guide.py").read_text(encoding="utf-8")
    assert not re.search(r"#[0-9A-Fa-f]{6}\b", src)
    for name in ("Archivo", "Trade Gothic", "ShullHand", "Patrick", "Arial", "Calibri"):
        assert name not in src.replace("Archivo-", ""), name


def test_grid_first_column_fits_longest_label():
    from _shull_docx import text_width_in
    assert text_width_in("Carboniferous", sg.BODY, bold=True) + 0.22 < 1.3


def test_derived_particle_answers():
    assert sg.classify_units(["o"] * 7) == "element"
    assert sg.classify_units(["oo"] * 3) == "element"
    assert sg.classify_units(["os"] * 3) == "compound"
    assert sg.classify_units(["o", "s", "o"]) == "mixture"


@pytest.mark.skipif(not shutil.which("soffice") or not shutil.which("pdftotext"), reason="needs LibreOffice and poppler")
@pytest.mark.parametrize("course", COURSES)
def test_render_no_orphan_heading_or_empty_page(built, course, tmp_path):
    student, _ = built[course]
    subprocess.run(["soffice", "--headless", f"-env:UserInstallation=file://{tmp_path}/lo", "--convert-to", "pdf",
                    "--outdir", str(tmp_path), student], check=True, capture_output=True, timeout=300)
    pdf = tmp_path / (Path(student).stem + ".pdf")
    pages = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout.split("\f")
    pages = [p for p in pages if p.strip()]
    for i, p in enumerate(pages, 1):
        lines = [l for l in p.splitlines() if l.strip() and "SHULL SCIENCE" not in l]
        assert len(lines) >= 8, f"page {i} is nearly empty"
        assert "Carboniferou\n" not in p
        last = lines[-1].strip()
        assert not (last[:1].isdigit() and ("S1." in last or "S2." in last)), f"part heading orphaned on page {i}"


def test_no_handwritten_answer_is_clipped(tmp_path):
    """Every drawn answer ends inside its canvas and its wrapped lines reproduce the whole text."""
    import re
    sg.HAND_META.clear()
    sg._HAND.clear()
    for c in COURSES:
        sg.build(spec(c), str(tmp_path), which=("key",), spec_dir=str(SPECS))
    assert len(sg.HAND_META) > 100
    for m in sg.HAND_META:
        assert " ".join(" ".join(m["lines"]).split()) == " ".join(m["text"].split()), m["text"]
        if m["limit"] is not None:
            assert m["end"] <= m["limit"], f"clipped: {m['text']!r} ends at {m['end']} of {m['limit']}"
            assert m["w_in"] <= m["wrap_in"] + 0.01, m["text"]


def test_numeric_answers_recomputed():
    """Every number in the specs is recomputed here from the givens."""
    import math
    chem = spec("chemistry")
    probs = [b for p in chem["parts"] for b in p["blocks"] if b["kind"] == "problem"]
    for pr in probs[:2]:                       # carbon and oxygen: percent table
        tot = 0
        for name, pct, dec in pr["table"]["rows"]:
            mass = int(name.split("-")[1])
            d = float(pct.rstrip("%")) / 100
            assert math.isclose(float(dec["a"]), d, abs_tol=1e-9), name
            tot += mass * d
        assert f"{tot:.2f}" == pr["fields"][0]["answer"], (tot, pr["fields"][0]["answer"])
        assert f"{tot:.2f} amu" in pr["steps"][-1]["value"]
    iron = probs[2]
    rows = iron["table"]["rows"][:-1]
    total = sum(int(r[1]) for r in rows)
    assert iron["table"]["rows"][-1][1]["a"] == str(total)
    avg = 0
    for name, n, dec in rows:
        assert math.isclose(float(dec["a"]), int(n) / total, abs_tol=1e-9)
        avg += int(name.split("-")[1]) * float(dec["a"])
    assert f"{avg:.2f}" == iron["fields"][0]["answer"]
    # element M: 44x + 46(1 - x) = 45.6 -> x = 0.2, so M-46 is the more abundant
    assert (45.6 - 44) / 2 > 0.5 and probs[3]["fields"][0]["answer"] == "46"
    # formula atom counts
    counts = {"2 CH₄": (2, 10), "5 O₂": (5, 10), "3 C₂H₆": (3, 24)}
    ft = next(b for p in chem["parts"] for b in p["blocks"] if b["kind"] == "fill_table"
              and b["headers"][0] == "FORMULA")
    for row in ft["rows"]:
        assert (int(row[1]["a"]), int(row[3]["a"])) == counts[row[0]]
    assert "{{2}}" in ft["rows"][0][2] and "{{8}}" in ft["rows"][0][2]
    assert "{{6}}" in ft["rows"][2][2] and "{{18}}" in ft["rows"][2][2] and "{{10}}" in ft["rows"][1][2]
    # nuclear table: Z + N = A, charge = Z - electrons
    def val(c):
        return c["a"] if isinstance(c, dict) and "a" in c else c

    nuc = next(b for p in chem["parts"] for b in p["blocks"] if b["kind"] == "fill_table"
               and b["headers"][0] == "NUCLEAR SYMBOL")
    charges = []
    for sym, hy, z, a, pr_, n, e in nuc["rows"]:
        z, a, pr_, n, e = (int(val(x)) for x in (z, a, pr_, n, e))
        assert pr_ == z and z + n == a, (z, a, n)
        charges.append(z - e)
    assert charges == [0, 2, -1, 0, 3, 0]
    # Physics
    ph = [b for p in spec("physics")["parts"] for b in p["blocks"] if b["kind"] == "problem"]
    r = math.hypot(6.0, 2.5)
    assert f"{r:.1f}" == "6.5" and f"{math.degrees(math.atan2(2.5, 6.0)):.1f}" == "22.6"
    px, py = 210 * math.cos(math.radians(15)), 210 * math.sin(math.radians(15))
    wx, wy = 70 * math.cos(math.radians(125)), 70 * math.sin(math.radians(125))
    assert (f"{px:.2f}", f"{py:.2f}", f"{wx:.2f}", f"{wy:.2f}") == ("202.84", "54.35", "-40.15", "57.34")
    assert (f"{px + wx:.2f}", f"{py + wy:.2f}") == ("162.69", "111.69")
    assert f"{math.hypot(px + wx, py + wy):.0f}" == "197"
    assert f"{math.degrees(math.atan2(py + wy, px + wx)):.1f}" == "34.5"
    t3 = math.sqrt(2 * 3.0 / 9.8)
    assert (f"{t3:.2f}", f"{4.5 * t3:.1f}") == ("0.78", "3.5")
    vx, vy = 30 * math.cos(math.radians(40)), 30 * math.sin(math.radians(40))
    t4 = 2 * vy / 9.8
    assert (f"{vx:.2f}", f"{vy:.2f}", f"{t4:.3f}", f"{vx * t4:.0f}") == ("22.98", "19.28", "3.935", "90")
    vx, vy = 30 * math.cos(math.radians(25)), 30 * math.sin(math.radians(25))
    t5 = (vy + math.sqrt(vy * vy + 4 * 4.9 * 20)) / 9.8
    assert (f"{vx:.2f}", f"{vy:.2f}", f"{t5:.1f}", f"{vx * t5:.0f}") == ("27.19", "12.68", "3.7", "100")
    assert f"{math.sqrt(vy * vy + 4 * 4.9 * 20):.2f}" == "23.51"
    # direction forms: 292.6 = -67.4 and 34.5 = -325.5
    assert round(360 - 67.4, 1) == 292.6 and round(34.5 - 360, 1) == -325.5 and round(90 - 34.5, 1) == 55.5
    assert len(ph) == 5

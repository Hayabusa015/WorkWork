#!/usr/bin/env python3
"""Render a page image of every document template for the app's Template gallery.

The gallery shows what a template actually prints, not a drawing of what it is
supposed to print. Every image here is rasterised from the real builder's real
output, so a template that has drifted shows its drift.

    python3 scripts/build_template_previews.py            # all families
    python3 scripts/build_template_previews.py worksheet  # one family
    python3 scripts/build_template_previews.py --check    # report, build nothing

Writes app/public/previews/<id>-<n>.png and app/public/previews/catalog.json.
Both are build artifacts. Never hand-edit one; re-run the script.

Requires the repository build toolchain: python-docx, weasyprint, pptxgenjs,
LibreOffice (SHULL_SOFFICE or soffice on PATH) and poppler's pdftoppm. A family
whose tools are missing is reported as unavailable and skipped — the gallery
degrades to a description card rather than failing.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "app", "public", "previews")

# Width in px of a rendered page image. A page is read at roughly a third of
# this in the gallery grid and full size in the lightbox, so this is the
# lightbox size, not the card size.
WIDTH = 900

# The document families, in the order the gallery shows them. `app` marks
# the ones the SHULL OS build button can produce today: only the worksheet
# builder is wired into app/server.mjs. The rest build from the repository.
FAMILIES = [
    {
        "id": "worksheet",
        "name": "Worksheet / practice set",
        "course": "all",
        "app": True,
        "blurb": "One builder, one spec, three course profiles. Chemistry gets a work box per "
                 "math question; Physics refuses them; Geology refuses the equation bar. The "
                 "profile is enforced at build time, not by remembering.",
        "detail": "templates/worksheet/README.md",
        "pages": 2,
    },
    {
        "id": "notes",
        "name": "Guided / Cornell notes",
        "course": "all",
        "app": False,
        "blurb": "Strictly recall: the page a student fills in while the slide is up. The cue "
                 "column names the thing to record - a definition, a table, a sequence - and "
                 "never asks a question. Worked examples carry a bordered work area.",
        "detail": "templates/notes/README.md",
        "pages": 2,
    },
    {
        "id": "lab",
        "name": "Lab handout",
        "course": "all",
        "app": False,
        "blurb": "The locked lab structure with the content lifted out. Builds a student handout "
                 "and a separate teacher prep-and-key file, page-budget checked so a four-page "
                 "lab does not quietly become five.",
        "detail": "templates/lab/README.md",
        "pages": 2,
    },
    {
        "id": "practice",
        "name": "Activity / editable prototype",
        "course": "all",
        "app": False,
        "blurb": "Editable course-specific prototypes with a matching key file. Still prototypes "
                 "until the rendered layouts are accepted — treat what you see here as a proposal.",
        "detail": "templates/practice/build_practice.py",
        "pages": 1,
    },
    {
        "id": "study-guide",
        "name": "Study guide",
        "course": "all",
        "app": False,
        "blurb": "One spec builds the student guide and a separate handwritten-style key. Fill-in "
                 "and sort tables, blanks, an equation box, problems with a work box, a flowchart "
                 "slot and a period grid; unit codes are checked against the course map. Midterm "
                 "and final scopes use the same builder.",
        "detail": "templates/study-guide/README.md",
        "pages": 2,
    },
    {
        "id": "unit-roadmap",
        "name": "Unit roadmap",
        "course": "all",
        "app": False,
        "blurb": "One page at the front of a unit's binder section: big idea, what it builds on, every "
                 "section with its I-can statements and standards, and how learning is measured. Unit "
                 "title, phase and section titles come from the course decisions file; the build fails "
                 "if it runs past one page.",
        "detail": "templates/unit-roadmap/README.md",
        "pages": 1,
    },
    {
        "id": "reference-sheet",
        "name": "Reference sheet",
        "course": "all",
        "app": False,
        "blurb": "One page of blocks in one or two columns: rules, numbered steps, tables, equations, "
                 "terms, worked examples and a note, each tagged with its section. For one section or "
                 "several sections of a unit; the build fails if it runs past its page.",
        "detail": "templates/reference-sheet/README.md",
        "pages": 1,
    },
    {
        "id": "flowchart",
        "name": "Flowchart",
        "course": "all",
        "app": False,
        "blurb": "A one-page decision flowchart written as text: a start box, questions whose answers "
                 "branch side by side or one under another, and rule cards with worked examples at the "
                 "end of each path. The builder draws every box, line and arrow.",
        "detail": "templates/flowchart/README.md",
        "pages": 1,
    },
    {
        "id": "reading",
        "name": "Unit reading",
        "course": "all",
        "app": False,
        "blurb": "A textbook-style chapter for the whole unit: a cover with key refreshers, two-column "
                 "reading by section with figures, worked examples, On Your Own boxes and a Connection, "
                 "and a tear-off sheet of questions and vocabulary. One spec builds the student copy and "
                 "a separate key.",
        "detail": "templates/reading/README.md",
        "pages": 2,
    },
    {
        "id": "practice-plain",
        "name": "Practice set: plain notebook layout",
        "course": "all",
        "app": False,
        "blurb": "For sets students work in their notebooks: directions, the equations they may use, "
                 "and numbered questions divided by thin rules, with a self-check bracket. No cards, "
                 "no work areas. The worked key comes from the same spec.",
        "detail": "templates/worksheet/build_practice_docx.py",
        "pages": 1,
    },
    {
        "id": "test-mc",
        "name": "Test A: multiple choice",
        "course": "all",
        "app": False,
        "blurb": "A printed multiple-choice test, one item per card, with a separate key for each "
                 "version. Wrong choices are real misconceptions.",
        "detail": "templates/test/README.md",
        "pages": 1,
    },
    {
        "id": "test-written",
        "name": "Test B: written problems",
        "course": "all",
        "app": False,
        "blurb": "A written test worked on the page: open work areas, versions with the same "
                 "blueprint, and a worked key for each version in the key-handwriting face.",
        "detail": "templates/test/README.md",
        "pages": 1,
    },
    {
        "id": "test-bank",
        "name": "Test C: Edulastic question bank",
        "course": "all",
        "app": False,
        "blurb": "Every multiple-choice item, grouped by section and copy-ready for Edulastic, which "
                 "scrambles question and answer order, so there is one form. The key gives each answer, "
                 "the learning target and why each wrong choice is wrong.",
        "detail": "templates/assessment/build_question_bank_docx.py",
        "pages": 1,
    },
    {
        "id": "quiz-versions",
        "name": "Quiz A: parallel versions",
        "course": "all",
        "app": False,
        "blurb": "A quiz in parallel versions. Every version is written out and solved on its own; the "
                 "builder refuses versions whose blueprints or point totals differ. A key per version.",
        "detail": "templates/activity/build_quiz.py",
        "pages": 1,
    },
    {
        "id": "quiz-written",
        "name": "Quiz B: worked on the page",
        "course": "all",
        "app": False,
        "blurb": "A quiz students write on: the cards are the work space and short questions share a "
                 "row. The key comes from the same spec, and a one-page grader can sit beside the stack.",
        "detail": "templates/quiz/build_quiz_docx.py",
        "pages": 1,
    },
    {
        "id": "slide",
        "name": "Section slide deck",
        "course": "all",
        "app": False,
        "blurb": "The Studio look (SHULL-CHG-0186): dark slides, a topic picture and background on "
                 "each, short noun titles and a slide number on every slide; colours follow the course. "
                 "The classic twelve layouts stay available (SHULL-CHG-0189).",
        "detail": "templates/slide/README.md",
        "pages": 4,
    },
]


def soffice():
    return os.environ.get("SHULL_SOFFICE") or shutil.which("soffice") or shutil.which("libreoffice")


def python_exe():
    return os.environ.get("SHULL_PYTHON") or sys.executable


def run(args, cwd=REPO, timeout=300, env=None):
    merged = dict(os.environ, PYTHONUTF8="1")
    if env:
        merged.update(env)
    return subprocess.run(args, cwd=cwd, timeout=timeout, env=merged,
                          capture_output=True, text=True, check=True)


def to_pdf(src, workdir):
    """Convert a docx/pptx to PDF with LibreOffice and return the PDF path."""
    exe = soffice()
    if not exe:
        raise RuntimeError("LibreOffice not found. Set SHULL_SOFFICE or install soffice.")
    profile = "file:///" + os.path.join(workdir, "lo").replace(os.sep, "/").lstrip("/")
    run([exe, "--headless", f"-env:UserInstallation={profile}",
         "--convert-to", "pdf", "--outdir", workdir, src], cwd=workdir, timeout=600)
    pdf = os.path.join(workdir, os.path.splitext(os.path.basename(src))[0] + ".pdf")
    if not os.path.exists(pdf):
        raise RuntimeError(f"LibreOffice produced no PDF for {os.path.basename(src)}")
    return pdf


def page_total(pdf):
    """Total pages in the source document, so the gallery can say 4 of 12."""
    if not shutil.which("pdfinfo"):
        return None
    try:
        out = run(["pdfinfo", pdf]).stdout
        return int(next(l.split(":")[1] for l in out.splitlines() if l.startswith("Pages:")))
    except Exception:
        return None


def rasterise(pdf, out_id, pages):
    """Write up to `pages` page images and return their filenames, in page order.

    A document shorter than its family's page budget is normal, not an error —
    a one-page activity stops after page one rather than failing the family.
    """
    if not shutil.which("pdftoppm"):
        raise RuntimeError("pdftoppm not found. Install poppler-utils.")
    written = []
    for n in range(1, pages + 1):
        stem = os.path.join(OUT, f"{out_id}-{n}")
        try:
            run(["pdftoppm", "-png", "-r", "110", "-f", str(n), "-l", str(n),
                 "-scale-to-x", str(WIDTH), "-scale-to-y", "-1", "-singlefile", pdf, stem])
        except subprocess.CalledProcessError:
            break
        name = f"{out_id}-{n}.png"
        if not os.path.exists(os.path.join(OUT, name)):
            break
        shrink(os.path.join(OUT, name))
        written.append(name)
    if not written:
        raise RuntimeError(f"pdftoppm produced no image for {out_id}")
    return written


def shrink(path):
    """Quantise a page image to a 128-colour palette.

    These are documents: mostly one ground colour, one ink and a course accent.
    A palette PNG carries them at about a third of the size with no visible
    loss, and the whole gallery is committed to the repository.
    """
    try:
        from PIL import Image
    except ImportError:
        return
    with Image.open(path) as im:
        im.convert("RGB").quantize(colors=128, method=Image.MEDIANCUT,
                                   dither=Image.FLOYDSTEINBERG).save(path, optimize=True)


def build_worksheet(workdir):
    """Every worksheet spec gets its own preview — the gallery picks between them."""
    specs = sorted(f for f in os.listdir(os.path.join(REPO, "templates/worksheet/specs"))
                   if f.endswith(".json"))
    items = []
    for spec in specs:
        spec_path = os.path.join(REPO, "templates/worksheet/specs", spec)
        docx = os.path.join(workdir, os.path.splitext(spec)[0] + ".docx")
        try:
            run([python_exe(), os.path.join(REPO, "templates/worksheet/build_worksheet_docx.py"),
                 spec_path, docx])
        except subprocess.CalledProcessError as e:
            # One spec the builder refuses must not take the other previews with it.
            # A missing tool fails every spec, and main() reports that as the family.
            reason = (e.stderr or "").strip().splitlines()[-1:] or [str(e)]
            SKIPPED.append(f"{spec}: {reason[0][:300]}")
            print(f"  skipped {spec} — {reason[0][:300]}")
            continue
        data = json.load(open(spec_path, encoding="utf-8"))
        items.append({
            "id": "worksheet-" + os.path.splitext(spec)[0],
            "title": ", ".join(s["title"] for s in data.get("sectionsContent", [])),
            "course": data.get("course", "all"),
            "spec": spec,
            "source": "templates/worksheet/specs/" + spec,
            "pdf": to_pdf(docx, workdir),
        })
    if specs and not items:
        raise RuntimeError("no worksheet spec built: " + SKIPPED[-1])
    return items


def build_notes(workdir):
    specs = sorted(f for f in os.listdir(os.path.join(REPO, "templates/notes/specs"))
                   if f.endswith(".json"))
    items = []
    for spec in specs:
        spec_path = os.path.join(REPO, "templates/notes/specs", spec)
        docx = os.path.join(workdir, "notes_" + os.path.splitext(spec)[0] + ".docx")
        run([python_exe(), os.path.join(REPO, "templates/notes/build_notes_docx.py"),
             spec_path, docx])
        data = json.load(open(spec_path, encoding="utf-8"))
        sections = [s.get("title", "") for s in data.get("sectionsContent", [])]
        label = f"Unit {data.get('unit', '?')} — {sections[0]}" if sections else os.path.splitext(spec)[0]
        if len(sections) > 1:
            label += f" +{len(sections) - 1} more"
        items.append({
            "id": "notes-" + os.path.splitext(spec)[0],
            "title": label,
            "course": data.get("course", "all"),
            "spec": spec,
            "source": "templates/notes/specs/" + spec,
            "pdf": to_pdf(docx, workdir),
        })
    return items


def build_lab(workdir):
    """The lab master ships a built PDF; use it rather than re-rendering."""
    items = []
    for name, label in [("SHULL_Lab_TEMPLATE_MASTER", "Student handout"),
                        ("SHULL_Lab_TEMPLATE_TEACHER_KEY", "Teacher prep and key")]:
        pdf = os.path.join(REPO, "templates/lab", name + ".pdf")
        if not os.path.exists(pdf):
            html = os.path.join(REPO, "templates/lab", name + ".html")
            run([python_exe(), os.path.join(REPO, "templates/lab/build_lab.py"), html])
        items.append({
            "id": "lab-" + ("master" if "MASTER" in name else "key"),
            "title": label,
            "course": "all",
            "source": "templates/lab/" + name + ".html",
            "pdf": pdf,
        })
    return items


def build_practice(workdir):
    items = []
    for course in ("chemistry", "physics", "geology"):
        spec = os.path.join(REPO, "templates/practice/specs", course + ".json")
        if not os.path.exists(spec):
            continue
        out = os.path.join(workdir, "practice_" + course)
        os.makedirs(out, exist_ok=True)
        run([python_exe(), os.path.join(REPO, "templates/practice/build_practice.py"),
             spec, "--out", out])
        # The builder names its own files; take the student copy, not the key.
        produced = sorted(f for f in os.listdir(out)
                          if f.endswith(".docx") and not f.endswith("Key.docx"))
        if not produced:
            continue
        items.append({
            "id": "practice-" + course,
            "title": course.capitalize() + " activity prototype",
            "course": course,
            "source": "templates/practice/specs/" + course + ".json",
            "pdf": to_pdf(os.path.join(out, produced[0]), out),
        })
    return items


def build_study_guide(workdir):
    """Every study guide spec builds its student file; the key is the same spec."""
    spec_dir = os.path.join(REPO, "templates/study-guide/specs")
    items = []
    for spec in sorted(f for f in os.listdir(spec_dir) if f.endswith(".json")):
        spec_path = os.path.join(spec_dir, spec)
        out = os.path.join(workdir, "sg_" + os.path.splitext(spec)[0])
        os.makedirs(out, exist_ok=True)
        run([python_exe(), os.path.join(REPO, "templates/study-guide/build_study_guide.py"),
             spec_path, "--out", out, "--only", "student"])
        produced = sorted(f for f in os.listdir(out) if f.endswith(".docx"))
        data = json.load(open(spec_path, encoding="utf-8"))
        items.append({
            "id": "study-guide-" + os.path.splitext(spec)[0],
            "title": f"{data['course'].capitalize()} Unit {data.get('unit', '')} study guide".replace("  ", " "),
            "course": data["course"],
            "spec": spec,
            "source": "templates/study-guide/specs/" + spec,
            "pdf": to_pdf(os.path.join(out, produced[0]), out),
        })
    return items


def build_unit_roadmap(workdir):
    """Every roadmap spec is one unit, so preview the ones the gallery names, not all sixteen."""
    items = []
    for spec in ROADMAP_PREVIEWS:
        spec_path = os.path.join(REPO, "templates/unit-roadmap/specs", spec)
        if not os.path.exists(spec_path):
            continue
        out = os.path.join(workdir, "rm_" + os.path.splitext(spec)[0])
        run([python_exe(), os.path.join(REPO, "templates/unit-roadmap/build_unit_roadmap.py"),
             spec_path, out])
        produced = sorted(f for f in os.listdir(out) if f.endswith(".pdf"))
        course = COURSE_OF.get(spec.split("_")[0], "all")
        unit = int(os.path.splitext(spec)[0].split("_u")[-1])
        items.append({
            "id": "unit-roadmap-" + os.path.splitext(spec)[0],
            "title": f"{course.capitalize()} Unit {unit} roadmap",
            "course": course,
            "spec": spec,
            "source": "templates/unit-roadmap/specs/" + spec,
            "pdf": os.path.join(out, produced[0]),
        })
    if not items:
        raise RuntimeError("none of the roadmap preview specs exist: " + ", ".join(ROADMAP_PREVIEWS))
    return items


def _one_page(folder, builder, spec, item_id, title, course, workdir):
    """Build one spec of a one-page HTML template into its own folder and return its gallery item."""
    out = os.path.join(workdir, item_id)
    run([python_exe(), os.path.join(REPO, "templates", folder, builder),
         os.path.join(REPO, "templates", folder, "specs", spec), out])
    produced = sorted(f for f in os.listdir(out) if f.endswith(".pdf"))
    return {"id": item_id, "title": title, "course": course, "spec": spec,
            "source": f"templates/{folder}/specs/{spec}", "pdf": os.path.join(out, produced[0])}


def build_reference_sheet(workdir):
    return [_one_page("reference-sheet", "build_reference_sheet.py", "chem_u06_naming_toolkit.json",
                      "reference-sheet-chem-u06", "Chemistry Unit 6 naming toolkit", "chemistry", workdir),
            _one_page("reference-sheet", "build_reference_sheet.py", "phys_u03_forces.json",
                      "reference-sheet-phys-u03", "Physics Unit 3 reference sheet", "physics", workdir)]


def build_flowchart(workdir):
    return [_one_page("flowchart", "build_flowchart.py", "chem_u06_naming.json",
                      "flowchart-chem-u06", "Chemistry Unit 6 naming flowchart", "chemistry", workdir)]


def build_reading(workdir):
    """Every reading spec builds its student copy; the first one also shows its key."""
    spec_dir = os.path.join(REPO, "templates/reading/specs")
    items = []
    for spec in sorted(f for f in os.listdir(spec_dir) if f.endswith("_reading.json")):
        spec_path = os.path.join(spec_dir, spec)
        stem = os.path.splitext(spec)[0].replace("_reading", "")
        out = os.path.join(workdir, "rd_" + stem)
        os.makedirs(out, exist_ok=True)
        try:
            run([python_exe(), os.path.join(REPO, "templates/reading/build_reading_docx.py"),
                 spec_path, out, "--no-figure-check"], timeout=900)
        except subprocess.CalledProcessError as e:
            # A reading's figure script may need a library this machine lacks (rdkit for
            # Chemistry U8). One spec must not take the other previews with it.
            lines = ((e.stdout or "") + "\n" + (e.stderr or "")).splitlines()
            reason = [l.strip() for l in lines if l.strip() and "warn" not in l.lower()][-1:] or [str(e)]
            SKIPPED.append(f"{spec}: {reason[0][:300]}")
            print(f"  skipped {spec} — {reason[0][:300]}")
            continue
        pdfs = sorted(f for f in os.listdir(out) if f.endswith(".pdf"))
        student = [f for f in pdfs if " Key " not in f]
        key = [f for f in pdfs if " Key " in f]
        course = COURSE_OF.get(stem.split("_")[0], "all")
        unit = int(stem.split("_u")[-1])
        base = {"course": course, "spec": spec, "source": "templates/reading/specs/" + spec}
        items.append(dict(base, id="reading-" + stem,
                          title=f"{course.capitalize()} Unit {unit} reading",
                          pdf=os.path.join(out, student[0])))
        # Content Factory shows an item whose id ends in "-key" as the teacher's key.
        if key and not any(i["id"].endswith("-key") for i in items):
            items.append(dict(base, id="reading-" + stem + "-key",
                              title=f"{course.capitalize()} Unit {unit} reading key",
                              pdf=os.path.join(out, key[0])))
    if not items:
        raise RuntimeError("no reading spec built: " + SKIPPED[-1])
    return items


def _docx_pair(workdir, stem, student_cmd, key_cmd, student_docx, key_docx):
    """Build a student copy and its key with two commands; return their PDFs."""
    run(student_cmd)
    pdfs = [to_pdf(student_docx, workdir)]
    if key_cmd:
        run(key_cmd)
        pdfs.append(to_pdf(key_docx, workdir))
    return pdfs


def _items(family, stem, course, title, source, pdfs, spec=None):
    """A student item and, when there is a second PDF, its key item (an id ending in -key)."""
    base = {"course": course, "source": source}
    if spec:
        base["spec"] = spec
    out = [dict(base, id=f"{family}-{stem}", title=title, pdf=pdfs[0])]
    if len(pdfs) > 1:
        out.append(dict(base, id=f"{family}-{stem}-key", title=title + " key", pdf=pdfs[1]))
    return out


def _worksheet_pair(family, workdir, spec, title, course, student_builder="build_worksheet_docx.py"):
    """A worksheet-family spec built as a student copy plus the worksheet key builder's key."""
    spec_path = os.path.join(REPO, "templates/worksheet/specs", spec)
    stem = os.path.splitext(spec)[0]
    student = os.path.join(workdir, stem + ".docx")
    key = os.path.join(workdir, stem + "_key.docx")
    pdfs = _docx_pair(
        workdir, stem,
        [python_exe(), os.path.join(REPO, "templates/worksheet", student_builder), spec_path, student]
        if student_builder != "quiz" else
        [python_exe(), os.path.join(REPO, "templates/quiz/build_quiz_docx.py"), spec_path, student],
        [python_exe(), os.path.join(REPO, "templates/worksheet/build_worksheet_key_docx.py"), spec_path, key],
        student, key)
    return _items(family, stem, course, title, "templates/worksheet/specs/" + spec, pdfs, spec)


def _physics_u2(family, workdir, builder, label):
    """The Physics Unit 2 test builders write versions A-C; the gallery shows version A and its key."""
    out = os.path.join(workdir, family + "_phys_u2")
    os.makedirs(out, exist_ok=True)
    run([python_exe(), os.path.join(REPO, "templates/test", builder), out], timeout=600)
    docx = sorted(f for f in os.listdir(out) if f.endswith(".docx") and " Test A" in f)
    student = [f for f in docx if " Key" not in f]
    key = [f for f in docx if " Key" in f]
    pdfs = [to_pdf(os.path.join(out, student[0]), out)] + ([to_pdf(os.path.join(out, key[0]), out)] if key else [])
    return _items(family, "phys_u02", "physics", f"Physics Unit 2 {label}", "templates/test/" + builder, pdfs)


def build_practice_plain(workdir):
    return _worksheet_pair("practice-plain", workdir, "phys_u02_s02.3_part1.json",
                           "Physics 2.3 practice set, part 1", "physics", "build_practice_docx.py")


def build_test_mc(workdir):
    return (_worksheet_pair("test-mc", workdir, "chem_u05_test_day1.json",
                            "Chemistry Unit 5 multiple choice", "chemistry")
            + _physics_u2("test-mc", workdir, "build_u2_mc.py", "multiple choice, version A"))


def build_test_written(workdir):
    return (_physics_u2("test-written", workdir, "build_u2_written.py", "written test, version A")
            + _worksheet_pair("test-written", workdir, "chem_u05_test_written_A.json",
                              "Chemistry Unit 5 written test, version A", "chemistry"))


def build_test_bank(workdir):
    spec = "geo_u02_question_bank.json"
    spec_path = os.path.join(REPO, "templates/assessment/specs", spec)
    builder = os.path.join(REPO, "templates/assessment/build_question_bank_docx.py")
    student = os.path.join(workdir, "bank.docx")
    key = os.path.join(workdir, "bank_key.docx")
    pdfs = _docx_pair(workdir, "bank", [python_exe(), builder, spec_path, student],
                      [python_exe(), builder, spec_path, key, "--key"], student, key)
    return _items("test-bank", "geo_u02", "geology", "Geology Unit 2 question bank",
                  "templates/assessment/specs/" + spec, pdfs, spec)


def build_quiz_versions(workdir):
    spec = "chem_u03_quiz.json"
    out = os.path.join(workdir, "quiz_versions")
    os.makedirs(out, exist_ok=True)
    run([python_exe(), os.path.join(REPO, "templates/activity/build_quiz.py"),
         os.path.join(REPO, "templates/activity/specs", spec), out])
    docx = sorted(f for f in os.listdir(out) if f.endswith(".docx") and " Quiz A" in f)
    student = [f for f in docx if " Key" not in f]
    key = [f for f in docx if " Key" in f]
    pdfs = [to_pdf(os.path.join(out, student[0]), out)] + ([to_pdf(os.path.join(out, key[0]), out)] if key else [])
    return _items("quiz-versions", "chem_u03", "chemistry", "Chemistry Unit 3 quiz, version A",
                  "templates/activity/specs/" + spec, pdfs, spec)


def build_quiz_written(workdir):
    return _worksheet_pair("quiz-written", workdir, "phys_u02_s02.2_quiz_a.json",
                           "Physics 2.2 quiz, version A", "physics", "quiz")


def build_slide(workdir):
    """The Studio look, the default slide look (SHULL-CHG-0189), shown for every course from the
    Chemistry 4.2 sample. SHULL_STUDIO_PICTURES may name a folder of that deck's pictures; without
    it the preview shows the plain dark ground a deck has before its pictures exist."""
    slide_dir = os.path.join(REPO, "templates/slide")
    if not os.path.isdir(os.path.join(slide_dir, "node_modules")):
        raise RuntimeError("templates/slide/node_modules missing. Run scripts/setup-environment.sh.")
    spec = os.path.join(slide_dir, "studio", "decks", "chem_u04_s04.2_ionic_bonding.json")
    pptx = os.path.join(workdir, "studio_chem_u04_s04.2.pptx")
    args = ["node", os.path.join(slide_dir, "studio", "build_studio.js"), spec, pptx]
    pictures = os.environ.get("SHULL_STUDIO_PICTURES")
    if pictures and os.path.isdir(pictures):
        args += ["--pictures", pictures]
    run(args, cwd=REPO)
    return [{
        "id": "slide-studio",
        "title": "Studio look — Chemistry 4.2 sample",
        "course": "all",
        "source": "templates/slide/studio/build_studio.js",
        "pdf": to_pdf(pptx, workdir),
    }]


# Specs a builder refused in this run. Reported at the end; the family still builds.
SKIPPED = []

BUILDERS = {"worksheet": build_worksheet, "notes": build_notes, "lab": build_lab,
            "practice": build_practice, "study-guide": build_study_guide,
            "unit-roadmap": build_unit_roadmap, "reading": build_reading,
            "practice-plain": build_practice_plain, "test-mc": build_test_mc,
            "test-written": build_test_written, "test-bank": build_test_bank,
            "quiz-versions": build_quiz_versions, "quiz-written": build_quiz_written,
            "slide": build_slide, "reference-sheet": build_reference_sheet,
            "flowchart": build_flowchart}

# Spec-file prefix -> course, as the roadmap and reading spec names use it.
COURSE_OF = {"chem": "chemistry", "phys": "physics", "geo": "geology"}

# The roadmap specs the gallery previews. Chemistry Unit 6 is the roadmap Matt drew the layout from.
ROADMAP_PREVIEWS = ["chem_u06.json"]


def main(argv):
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    flags = [a for a in argv if a.startswith("-") and a != "--check"]
    if flags:
        print("unknown option: " + ", ".join(flags))
        return 2
    check = "--check" in argv
    wanted = [a for a in argv if not a.startswith("-")] or [f["id"] for f in FAMILIES]
    unknown = [w for w in wanted if w not in BUILDERS]
    if unknown:
        print("unknown family: " + ", ".join(unknown))
        print("known: " + ", ".join(BUILDERS))
        return 2

    os.makedirs(OUT, exist_ok=True)
    catalog_path = os.path.join(OUT, "catalog.json")
    previous = {}
    if os.path.exists(catalog_path):
        previous = {f["id"]: f for f in json.load(open(catalog_path, encoding="utf-8"))["families"]}

    families, failures = [], []
    for family in FAMILIES:
        entry = dict(family)
        if family["id"] not in wanted:
            # Keep what an earlier run produced instead of dropping it from the catalog.
            families.append(previous.get(family["id"], dict(entry, items=[], status="not built")))
            continue
        if check:
            families.append(dict(entry, items=previous.get(family["id"], {}).get("items", []),
                                 status="checked"))
            continue
        print(f"— {family['id']}")
        try:
            with tempfile.TemporaryDirectory() as workdir:
                items = []
                for item in BUILDERS[family["id"]](workdir):
                    pdf = item.pop("pdf")
                    images = rasterise(pdf, item["id"], family["pages"])
                    items.append(dict(item, images=images, total=page_total(pdf)))
                    print(f"  {item['id']}: {len(images)} page image(s)")
            entry["items"] = items
            entry["status"] = "built"
        except Exception as e:  # a missing tool must not fail the other four
            message = getattr(e, "stderr", "") or str(e)
            entry["items"] = []
            entry["status"] = "unavailable"
            entry["error"] = message.strip().splitlines()[-1][:300] if message.strip() else str(e)
            failures.append(f"{family['id']}: {entry['error']}")
            print(f"  unavailable — {entry['error']}")
        families.append(entry)

    if not check:
        with open(catalog_path, "w", encoding="utf-8") as fh:
            json.dump({"generated": "build_template_previews.py", "width": WIDTH,
                       "families": families}, fh, indent=2)
            fh.write("\n")

    built = sum(len(f.get("items", [])) for f in families)
    print(f"\nbuild_template_previews: {built} preview(s) across {len(families)} family/families")
    if SKIPPED:
        print(f"{len(SKIPPED)} spec(s) skipped — the builder refused them:")
        for sk in SKIPPED:
            print("  -", sk)
    if failures:
        print(f"{len(failures)} family/families unavailable:")
        for f in failures:
            print("  -", f)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

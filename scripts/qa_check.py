#!/usr/bin/env python3
"""Run every mechanical check in the QA gate over a finished deliverable, in one call.

    python3 scripts/qa_check.py JOB_FOLDER_OR_FILES... [--expect "Name 1.docx" --expect ...]
                                [--pages DIR] [--dpi 110] [--no-render]

standards/QA_GATE.md has two halves. The judgment half (does it read right, is the science
right, is anything clipped on the page) needs a model looking at the pages. The mechanical
half does not: fonts, ink, page count, slide geometry, file names, a separate key, codes that
exist. Until now each of those was a separate command whose full output a model read and
then summarised. This runs them all and prints one short table, so the Designer can check
its own build without spending a visual pass on it, and the Auditor starts its pass knowing
what the scripts already proved (SHULL-CHG-0179).

It runs the existing audits, it does not restate them:
  audit_fonts.py         every PDF (`--key` on key files)
  audit_print_ink.py     every print PDF (not slide decks)
  audit_slide_geometry.py every .pptx
plus, here:
  names      every --expect name exists, and nothing unexpected sits beside it
  key        a file with answers that has a Key name beside it (reported, not guessed)
  codes      a section code in a file name (C6.2, P3.4, G1.1) exists in that course's DECISIONS.md

With --pages it also rasterises every page into DIR (one PNG per page, named
<file> p<N>.png) and lists them, so the Auditor's visual pass opens images that already
exist instead of rendering them itself. It never looks at them: that is the Auditor's job.

Exit 0 when every check passes, 1 when any fails, 2 on bad arguments. A check that cannot run
(no soffice, no fonttools) is a FAIL, never a skip: the gate says stop, not assume.
"""
import argparse, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)

DOC_EXT = (".pdf", ".docx", ".pptx")
COURSE_BY_LETTER = {"C": "chemistry", "P": "physics", "G": "geology"}
# A section code at the start of a name: "C6.2 Practice Set - ...", "P3.4 Quiz A - ...".
NAME_CODE = re.compile(r"^([CPG])(\d{1,2})\.(\d)\b")
# A key file: "... Key - ...", "..._Key.docx", or a name ending in Key.
IS_KEY = re.compile(r"(?:^|[\s_])Key(?:[\s_.-]|$)")


def run(args):
    """Run one audit script; (exit code, combined output)."""
    try:
        p = subprocess.run([sys.executable, *args], capture_output=True, text=True, cwd=REPO)
        return p.returncode, (p.stdout + p.stderr).strip()
    except OSError as e:
        return 1, str(e)


def to_pdf(path, tmp):
    """The PDF for a file: itself, or a soffice conversion into tmp. None if it can't convert."""
    if path.lower().endswith(".pdf"):
        return path
    try:
        subprocess.run(["soffice", "--headless", "--norestore", "--convert-to", "pdf", "--outdir", tmp, path],
                       check=True, capture_output=True, timeout=300)
    except (OSError, subprocess.SubprocessError):
        return None
    out = os.path.join(tmp, os.path.splitext(os.path.basename(path))[0] + ".pdf")
    return out if os.path.exists(out) else None


def page_count(pdf):
    """Pages in a PDF: PyMuPDF (what the gate uses), else poppler's pdfinfo. None if neither can read it."""
    try:
        import pymupdf
        with pymupdf.open(pdf) as d:
            return len(d)
    except Exception:
        pass
    try:
        out = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, timeout=60).stdout
        m = re.search(r"^Pages:\s+(\d+)", out, re.M)
        return int(m.group(1)) if m else None
    except (OSError, subprocess.SubprocessError):
        return None


def render(pdf, label, outdir, dpi):
    """One PNG per page in outdir, named '<label> p<N>.png': PyMuPDF, else poppler's pdftoppm."""
    os.makedirs(outdir, exist_ok=True)
    paths = []
    try:
        import pymupdf
    except ImportError:
        pymupdf = None
    if pymupdf:
        with pymupdf.open(pdf) as d:
            for i, page in enumerate(d):
                p = os.path.join(outdir, f"{label} p{i + 1}.png")
                page.get_pixmap(dpi=dpi).save(p)
                paths.append(p)
        return paths
    n = page_count(pdf) or 0
    for i in range(1, n + 1):
        stem = os.path.join(outdir, f"{label} p{i}")
        subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-f", str(i), "-l", str(i), "-singlefile", pdf, stem],
                       check=True, capture_output=True, timeout=120)
        paths.append(stem + ".png")
    return paths


def last_line(text):
    lines = [l for l in text.splitlines() if l.strip()]
    return lines[-1][:140] if lines else ""


def gather(targets):
    files = []
    for t in targets:
        if os.path.isdir(t):
            for fn in sorted(os.listdir(t)):
                if fn.lower().endswith(DOC_EXT) and not fn.startswith("."):
                    files.append(os.path.join(t, fn))
        elif os.path.isfile(t):
            files.append(t)
        else:
            raise FileNotFoundError(t)
    return files


def check_codes(name):
    """None if the name carries no section code; else (ok, detail)."""
    m = NAME_CODE.match(name)
    if not m:
        return None
    from _shullos import section_codes
    course = COURSE_BY_LETTER[m.group(1)]
    code = f"{int(m.group(2))}.{m.group(3)}"
    codes = section_codes(course)
    if codes is None:
        return False, f"{course} has no DECISIONS.md"
    return (code in codes), f"{m.group(1)}{code} {'is' if code in codes else 'is NOT'} in courses/{course}/DECISIONS.md"


def main():
    ap = argparse.ArgumentParser(description="Every mechanical QA gate check, one table.")
    ap.add_argument("targets", nargs="+", help="a job folder, or the files to check")
    ap.add_argument("--expect", action="append", default=[], help="a file name the job must contain (repeat)")
    ap.add_argument("--pages", help="rasterise every page into this folder for the visual pass")
    ap.add_argument("--dpi", type=int, default=110)
    a = ap.parse_args()
    try:
        files = gather(a.targets)
    except FileNotFoundError as e:
        print(f"qa_check: not found: {e}", file=sys.stderr)
        return 2

    rows = []  # (file, check, PASS/FAIL, detail)
    names = {os.path.basename(f) for f in files}

    # names: the job's list, exactly
    for want in a.expect:
        rows.append(("(job)", "names", "PASS" if want in names else "FAIL", want if want in names else f"missing: {want}"))
    if a.expect:
        for extra in sorted(names - set(a.expect)):
            rows.append(("(job)", "names", "FAIL", f"not in the job's list: {extra}"))

    # key: a keyed name implies a student file beside it, and the reverse is reported
    for n in sorted(names):
        if IS_KEY.search(os.path.splitext(n)[0]):
            continue
        stem, ext = os.path.splitext(n)
        keyed = [k for k in names if k != n and IS_KEY.search(k) and os.path.splitext(k)[1] == ext
                 and re.sub(r"[\s_]*Key\b", "", os.path.splitext(k)[0]).replace("  ", " ").strip() == stem]
        rows.append((n, "key", "INFO", f"key beside it: {keyed[0]}" if keyed else "no key file beside it (fine if it has no answers)"))

    tmp = tempfile.mkdtemp(prefix="qa-")
    pdfs = {os.path.splitext(f)[0] for f in files if f.lower().endswith(".pdf")}
    for f in files:
        n = os.path.basename(f)
        c = check_codes(n)
        if c is not None:
            rows.append((n, "codes", "PASS" if c[0] else "FAIL", c[1]))
        # A .docx shipped with its own PDF is checked through that PDF, once (the PDF is what prints).
        if f.lower().endswith(".docx") and os.path.splitext(f)[0] in pdfs:
            rows.append((n, "render", "INFO", "checked through its PDF beside it"))
            continue
        pdf = to_pdf(f, tmp)
        if not pdf:
            rows.append((n, "render", "FAIL", "soffice could not convert it; the gate says stop (QA_GATE.md §1)"))
            continue
        pc = page_count(pdf)
        rows.append((n, "pages", "PASS" if pc else "FAIL", f"{pc} page(s)" if pc else "PyMuPDF could not open the PDF"))
        is_key = bool(IS_KEY.search(os.path.splitext(n)[0]))
        code, out = run([os.path.join(HERE, "audit_fonts.py"), *(["--key"] if is_key else []), pdf])
        rows.append((n, "fonts", "PASS" if code == 0 else "FAIL", last_line(out)))
        if f.lower().endswith(".pptx"):
            code, out = run([os.path.join(HERE, "audit_slide_geometry.py"), f])
            rows.append((n, "slides", "PASS" if code == 0 else "FAIL", last_line(out)))
        else:
            code, out = run([os.path.join(HERE, "audit_print_ink.py"), pdf, "--quiet"])
            rows.append((n, "ink", "PASS" if code == 0 else "FAIL", last_line(out) or ("within budget" if code == 0 else "over budget")))
        if a.pages:
            try:
                ps = render(pdf, os.path.splitext(n)[0], a.pages, a.dpi)
                rows.append((n, "rendered", "INFO", f"{len(ps)} PNG(s) in {a.pages}"))
            except Exception as e:  # noqa: BLE001 - reported, not hidden
                rows.append((n, "rendered", "FAIL", f"could not rasterise: {e}"))

    fails = [r for r in rows if r[2] == "FAIL"]
    print(f"qa_check: {len(files)} file(s), {len(fails)} failure(s)")
    print("| File | Check | Result | Detail |")
    print("|---|---|---|---|")
    for r in sorted(rows, key=lambda r: (r[2] != "FAIL", r[0], r[1])):
        print("| " + " | ".join(str(x).replace("|", "/") for x in r) + " |")
    print("\nNot checked here (the Auditor's visual and judgment pass): clipped text, grayscale, voice, "
          "every number re-solved, key handwriting, density and adjacency (QA_GATE.md §3, 4, 7, 9, 10).")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

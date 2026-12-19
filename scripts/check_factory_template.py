"""Bind a Codex Auditor's template review to the exact files handed to File Butler."""
import argparse
import base64
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "templates"))


def require(ok, problem):
    if not ok:
        raise ValueError(problem)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() if hasattr(hashlib, "file_digest") else hashlib.sha256(stream.read()).hexdigest()


def structure(node):
    # Ignore namespace prefixes and attribute order, preserve actual Word formatting.
    return (node.tag, sorted(node.attrib.items()), node.text, tuple(map(structure, node)))


def worksheet_headers(path, ticket, resource, role):
    from docx import Document
    from _shull_docx import Palette, TEXT_W_IN, print_header, align_tables

    doc = Document(path)
    course, unit = ticket["course"], int(ticket["unit"])
    pal = Palette(course)
    sections = resource.get("sections", [])
    found, headers = [], []
    for i, table in enumerate(doc.tables):
        if not table.rows or len(table.columns) != 2:
            continue
        left = table.cell(0, 0)
        if not left.paragraphs or not re.match(r"^U\d+\s*/", left.paragraphs[0].text.strip()):
            continue
        require(headers or i == 0, "The first worksheet table must be the WorkWork header")
        runs = [r for r in left.paragraphs[0].runs if r.text]
        require(len(runs) == 2 and len(left.paragraphs) == 2, "Missing code chip or title")
        code, label = [r.text.strip() for r in runs]
        title = left.paragraphs[1].text.strip()
        prefix = course.upper() + " · "
        require(label.startswith(prefix) and title, "Wrong course or empty title")
        kind = label[len(prefix):]
        require(kind and ("ANSWER KEY" in kind) == (role == "key"), "Wrong student/key label")
        require(code.startswith(f"U{unit:02d} / S"), "Wrong unit chip")
        codes = re.findall(r"S(\d+\.\d+)", code)
        require(codes and all(c in sections for c in codes), "Wrong section chip")
        found.extend(codes)
        reference = Document()
        expected = print_header(reference, pal, unit=unit, code=code, kind=kind,
                                title=title, width=TEXT_W_IN)
        align_tables(reference)
        require(structure(table._tbl) == structure(expected._tbl),
                f"{path.name} {code} differs from print_header. Rebuild with the worksheet builder.")
        headers.append([p.text for cell in expected.rows[0].cells for p in cell.paragraphs])
    require(headers, f"{path.name} has no WorkWork worksheet header")
    require(found[0] == sections[0] and found[-1] == sections[-1], "Header span differs from the ticket")
    return headers


def pdf_headers(path, headers):
    import fitz
    def compact(text):
        return ''.join(text.split()).casefold()
    with fitz.open(path) as pdf:
        tops = [compact(page.get_text(clip=fitz.Rect(0, 0, page.rect.width, page.rect.height * .30))) for page in pdf]
    for header in headers:
        require(any(all(compact(line) in top for line in header) for top in tops),
                f"{path.name} does not show the matching Word header. Export the checked DOCX again.")


def inspect(job, builder):
    ticket = json.loads((job / "job.json").read_text(encoding="utf-8-sig"))
    template = ticket["template"]
    source = (ROOT / builder).resolve()
    require(source.is_file() and source.is_relative_to((ROOT / "templates").resolve()),
            "Name the actual WorkWork builder or template file under templates/")
    files = {}
    for resource in ticket["resources"]:
        headers = {}
        for o in sorted(resource["outputs"], key=lambda o: o["format"] != "docx"):
            path = (job / o["expectedName"]).resolve()
            require(path.parent == job, "Output outside the job folder")
            if o.get("required") is False and not path.exists():
                continue
            require(path.is_file() and path.stat().st_size, f"Missing or empty output {path.name}")
            files[path.name] = digest(path)
            if template != "worksheet":
                continue
            variant = tuple(o.get(k) for k in ("role", "version", "differentiation"))
            if o["format"] == "docx":
                headers[variant] = worksheet_headers(path, ticket, resource, o["role"])
            elif o["format"] == "pdf":
                require(variant in headers, "The matching worksheet DOCX is missing")
                pdf_headers(path, headers[variant])
    require(files, "No outputs to verify")
    if template == "worksheet":
        require(source == ROOT / "templates/worksheet/build_worksheet_docx.py",
                "Use the canonical worksheet builder")
    return dict(template=template, job=ticket["jobId"], ticket=digest(job / "job.json"),
                builder=builder, builderHash=digest(source), files=files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    folder = parser.add_mutually_exclusive_group(required=True)
    folder.add_argument("--job")
    folder.add_argument("--encoded-job")
    parser.add_argument("--record", metavar="TEMPLATE_SOURCE")
    args = parser.parse_args()
    job = Path(args.job or base64.b64decode(args.encoded_job).decode()).resolve()
    receipt = job / ".template-audit.json"
    if args.record:
        result = inspect(job, args.record)
        require(not receipt.is_symlink(), "Invalid audit path")
        receipt.write_text(json.dumps(result, indent=2), encoding="utf-8")
    else:
        require(receipt.is_file(), "Independent template check missing. Have the Auditor run --record.")
        record = json.loads(receipt.read_text(encoding="utf-8"))
        require(inspect(job, record["builder"]) == record, "Files or template changed. Repeat the independent audit.")
    print("Template check passed")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        sys.exit(f"Template check failed: {error}")

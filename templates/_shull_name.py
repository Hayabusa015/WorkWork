"""The SHULL filename grammar, in one place for the Python builders.

Rule and worked examples: standards/NAMING.md §2 (SHULL-CHG-0024, short topics SHULL-CHG-0041,
course-level SHULL-CHG-0069, course letter SHULL-CHG-0148). The JS builders and the app use
templates/shull_name.cjs, which implements the same grammar; both are pinned to the same
examples by their tests, and both pin the same COURSE_LETTER map.
"""
import os, re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_BAD = re.compile(r'[\\/:*?"<>|]')


def clean(text):
    """A topic goes in a filename: drop characters Windows and Drive sync refuse."""
    return re.sub(r"\s{2,}", " ", _BAD.sub("", str(text))).strip(" .")


MAX_TOPIC = 20

# The course prefix (SHULL-CHG-0148). Kept equal to COURSE_LETTER in shull_name.cjs by the tests.
COURSE_LETTER = {"chemistry": "C", "physics": "P", "geology": "G"}
_COURSE_ALIASES = {"chem": "chemistry", "phys": "physics", "geo": "geology"}


def course_letter(course):
    """The one-letter prefix for a course. Accepts the course folder name (chemistry, physics,
    geology) or the short form the repo uses (chem/CHEM, phys/PHYS, geo/GEO); raises otherwise."""
    key = str(course or "").strip().lower()
    key = _COURSE_ALIASES.get(key, key)
    if key not in COURSE_LETTER:
        raise ValueError(f"unknown course {course!r}: expected chemistry, physics or geology "
                         "(or chem, phys, geo)")
    return COURSE_LETTER[key]


def short_title(course, key):
    """The short title for a section ("1.3") or a unit ("U1"), read from the Short titles
    table in courses/<course>/DECISIONS.md (SHULL-CHG-0041). None if there is no row: a name
    without a topic is correct, an invented or auto-shortened topic is not."""
    path = os.path.join(REPO, "courses", course, "DECISIONS.md")
    try:
        text = open(path).read()
    except OSError:
        return None
    m = re.search(r"^## Short titles\s*$(.*?)(?=^## )", text, re.S | re.M)
    if not m:
        return None
    key = str(key).strip()
    key = "U" + key[1:].lstrip("0") if key[:1].upper() == "U" else key
    for row in re.finditer(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$", m.group(1), re.M):
        k = row.group(1)
        k = "U" + k[1:].lstrip("0") if k[:1].upper() == "U" else k
        if k == key:
            return clean(row.group(2)) or None
    return None


def reference_titles(course):
    """The course-level topics: every row coded REF in the Short titles table of
    courses/<course>/DECISIONS.md (SHULL-CHG-0069). Empty if there are none."""
    path = os.path.join(REPO, "courses", course, "DECISIONS.md")
    try:
        text = open(path).read()
    except OSError:
        return []
    m = re.search(r"^## Short titles\s*$(.*?)(?=^## )", text, re.S | re.M)
    if not m:
        return []
    rows = re.finditer(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$", m.group(1), re.M)
    return [t for t in (clean(r.group(2)) for r in rows if r.group(1).strip().upper() == "REF") if t]


EXAM = {"midterm": "Midterm", "final": "Final"}
EXAM_DESCRIPTOR = "Written"  # SHULL-CHG-0170


def exam_units(units):
    """The units an exam covers, as NAMING §2 writes them (SHULL-CHG-0166): a run is a range
    ("Units 1-4"), anything else is listed ("Units 1, 2 and 4"). An exam covers two or more units."""
    try:
        lst = sorted({int(u) for u in (units or [])})
    except (TypeError, ValueError):
        lst = []
    if len(lst) < 2 or any(u < 0 for u in lst):
        raise ValueError("an exam covers two or more units, given as unit numbers")
    if all(b == a + 1 for a, b in zip(lst, lst[1:])):
        return f"Units {lst[0]}-{lst[-1]}"
    return "Units " + ", ".join(str(u) for u in lst[:-1]) + f" and {lst[-1]}"


def document_name(type_, sections, unit, topic=None, unit_title=None,
                  version=None, key=False, ext="docx", descriptor=None, scope=None, *, course, units=None):
    """`course` is required (keyword-only) and gives the one-letter prefix (SHULL-CHG-0148).
    `type_` may use underscores ("Practice_Set"); the name uses spaces.
    scope="course" is a whole-year document: Reference only, no code (SHULL-CHG-0069).
    scope="midterm" or "final" is an exam: Study_Guide or Test, with `units` (SHULL-CHG-0166)."""
    letter = course_letter(course)
    if scope in EXAM:
        # Exam-level (SHULL-CHG-0166): Study_Guide or Test; a study guide never has a version.
        if str(type_) not in ("Study_Guide", "Test"):
            raise ValueError(f"an exam name is for Study_Guide or Test only, not {type_!r}")
        if version and str(type_) == "Study_Guide":
            raise ValueError("an exam study guide takes no version letter")
        # The one exam descriptor (SHULL-CHG-0170): "Written" follows the units, Test only, any course.
        desc = "" if descriptor is None else str(descriptor)
        if desc and desc != EXAM_DESCRIPTOR:
            raise ValueError(f'an exam name takes no descriptor except "{EXAM_DESCRIPTOR}", not "{desc}"')
        if desc and str(type_) != "Test":
            raise ValueError(f'the exam descriptor "{EXAM_DESCRIPTOR}" is for Test only, not "{type_}"')
        label = str(type_).replace("_", " ")
        if version:
            label += f" {version}"
        if key:
            label += " Key"
        return f"{letter} {EXAM[scope]} {label} - {exam_units(units)}{' ' + desc if desc else ''}.{ext}"
    if scope == "course":
        if str(type_) != "Reference":
            raise ValueError(f"course-level names are for Reference only, not {type_!r}")
        if version or key:
            raise ValueError("a course-level Reference takes no version or key")
        tail = clean(topic) if topic else ""
        if not tail:
            raise ValueError("a course-level name always has a topic: a REF row in the course "
                             "Short titles table")
        if len(tail) > MAX_TOPIC:
            raise ValueError(f"topic {tail!r} is {len(tail)} characters; the limit is {MAX_TOPIC}. "
                             "Use the short title from the course decisions file.")
        return f"{letter} Reference - {tail}.pdf"
    label = str(type_).replace("_", " ")
    if version:
        label += f" {version}"
    if key:
        label += " Key"
    sections = [str(s) for s in sections]
    if len(sections) == 1:
        head, tail = f"{letter}{sections[0]}", topic
    else:
        head, tail = f"{letter} Unit {int(unit)}", unit_title
    name = f"{head} {label}"
    if tail:
        tail = clean(tail)
        if len(tail) > MAX_TOPIC:
            raise ValueError(f"topic {tail!r} is {len(tail)} characters; the limit is {MAX_TOPIC}. "
                             "Use the short title from the course decisions file.")
        name += f" - {tail}"
    if descriptor:
        # A word that tells two files apart (Longhand, Day 2, Version 1). Not limited, and a word
        # the short title already has is dropped.
        have = {w.lower() for w in (tail or "").split()}
        extra = " ".join(w for w in clean(descriptor).split() if w.lower() not in have)
        if extra:
            name += f" {extra}" if tail else f" - {extra}"
    return f"{name}.{ext}"

#!/usr/bin/env python3
"""Start a Unit Roadmap or Unit Reading spec for any course and unit.

    python3 templates/new_unit_spec.py roadmap <course> <unit>
    python3 templates/new_unit_spec.py reading <course> <unit>

    course: chemistry | physics | geology
    unit:   a unit number in courses/<course>/DECISIONS.md

Writes a starter spec ready to fill in:

    roadmap  templates/unit-roadmap/specs/<chem|phys|geo>_u<NN>.json
    reading  templates/reading/specs/<chem|phys|geo>_u<NN>_reading.json
             plus a figure script, make_<chem|phys|geo>_u<NN>_figures.py, that draws nothing
             until you add figures

The section codes are read from the course's curriculum map, so the spec starts with exactly
the unit's taught sections, in order. Titles are not copied in: both builders read them from
DECISIONS.md when they build (a fact lives in one place). Every line you have to write says
TODO, and both builders refuse a spec that still has one, so a starter spec can never print.

An existing spec is never overwritten.

Fill-in guide: templates/unit-roadmap/README.md and templates/reading/README.md.
"""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ABBR = {"chemistry": "chem", "physics": "phys", "geology": "geo"}
TEAR_OFF_INSTRUCTION = "Due ASAP. No late work will be accepted. We will start the unit with this."


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def taught_sections(course, unit):
    """The unit's taught section codes, in order, read the way the roadmap builder reads them."""
    roadmap = load(HERE / "unit-roadmap" / "build_unit_roadmap.py", "build_unit_roadmap")
    _, title, sections = roadmap.unit_from_decisions(course, unit)
    return title, [code for code, _, _ in sections]


def roadmap_spec(course, unit, codes):
    return {
        "_comment": (
            f"Unit Roadmap spec. Unit title, phase and section titles come from courses/{course}/"
            "DECISIONS.md; do not add them here. 'measured' must agree with that file's assessment "
            "section. Standards are optional: if you have no verified codes, delete every section's "
            "'standards' and the four standards_* keys, and the page prints without a standards "
            "column. A wrong code is worse than none. Guide: templates/unit-roadmap/README.md."
        ),
        "course": course,
        "unit": unit,
        "grades": "TODO: grade band, e.g. Grades 10–12",
        "big_idea": "TODO: two or three sentences on what the unit is about. **Bold** the one or two ideas it rests on.",
        "builds_on": [
            "TODO: earlier unit or section this unit uses, e.g. U3 · S3.7 Ion Formation",
            "TODO: another prerequisite, or delete this line",
        ],
        "standards_label": "TODO: column heading, e.g. Ohio Standards",
        "standards_source": "TODO: e.g. Ohio's Learning Standards for Science (adopted 2018) · Course",
        "sections": {
            code: {
                "focus": f"TODO: a few words on what {code} covers",
                "ican": [
                    f"I can **TODO verb** TODO: first learning target for {code}.",
                    f"I can **TODO verb** TODO: second learning target for {code}.",
                    f"I can **TODO verb** TODO: third learning target for {code}.",
                ],
                "standards": {"main": ["TODO code"], "support": []},
            }
            for code in codes
        },
        "standards_key": [
            ["TODO code", "TODO short name", "TODO: what it covers, and how this unit uses it."],
        ],
        "measured": [
            "TODO: daily practice line",
            "TODO: quiz line",
            "TODO: unit test line(s), as the course DECISIONS.md assessment section says",
        ],
    }


def reading_spec(course, unit, codes, figure_script):
    body = []
    vocab = []
    for code in codes:
        term = f"TODO term {code}"
        vocab.append({"term": term, "section": code,
                      "def": f"TODO: the definition of the {code} term, as the key will show it"})
        body += [
            {"type": "section", "code": code},
            {"type": "sub", "text": f"TODO: first sub-heading for {code}"},
            {"type": "p", "text": f"TODO: open with something students know. Define each new term in bold where it first appears: **{term}** is TODO."},
            {"type": "p", "text": "TODO: the next paragraph. Add more \"p\", \"sub\", \"figure\", \"equation\", \"steps\" or \"math\" blocks as needed."},
            {"type": "example", "n": f"{code}", "title": f"TODO: the worked example's question for {code}.",
             "grid": {"head": ["Step", "Result"], "rows": [["TODO step", "TODO result"], ["TODO step", "TODO result"]]},
             "after": "TODO: one or two sentences on why it works, or how to check it."},
            {"type": "onYourOwn", "n": f"{code}", "q": f"TODO: a practice question like Example {code}.", "workIn": 1.0,
             "solution": {"steps": ["TODO step", "TODO step"], "answer": "TODO answer"}},
            {"type": "connection", "title": "TODO: short title",
             "text": f"TODO: a real-world connection for {code}. One per section; no bold terms here."},
        ]
    return {
        "$comment": (
            f"{course.title()} U{unit} unit reading. Section titles and the unit title are read from "
            f"courses/{course}/DECISIONS.md, never typed here. Up to ten vocabulary terms: each is "
            "bold exactly once in the body, at the sentence that defines it. One Connection per "
            "section, one tear-off question per section. Format: workflows/unit-textbook.md. "
            "Guide: templates/reading/README.md."
        ),
        "course": course,
        "unit": unit,
        "sections": codes,
        "kind": "Unit Reading",
        "banned": [],
        "pageBudget": {"target": 8, "max": 10, "even": True},
        "figures": {"dir": "figures", "script": figure_script},
        "front": {
            "layout": "opener",
            "listTitle": "In this unit",
            "how": [
                "TODO: step 1, e.g. Read one section at a time with a pencil.",
                "Each term in **bold** is defined where it first appears. Work each On Your Own in its box before you move on.",
                f"Tear off the last sheet. Answer its {len(codes)} questions, write the definitions, and turn it in.",
            ],
            "why": {"title": "Why It Matters",
                    "text": "TODO: a short opener that makes students want to read the unit."},
            "refreshers": {"title": "Key Refreshers", "items": [
                {"codes": ["TODO earlier code, e.g. 3.7"], "text": "TODO: one fact from an earlier unit this unit uses. Two to five refreshers, or delete \"refreshers\" if there are none."},
                {"codes": ["TODO earlier code"], "text": "TODO: a second fact from an earlier unit."},
            ]},
        },
        "vocab": vocab,
        "body": body,
        "tearOff": {
            "instruction": TEAR_OFF_INSTRUCTION,
            "lines": 5,
            "questions": [
                {"n": code, "q": f"TODO: the tear-off question for {code}, one question ending in a question mark?",
                 "answer": "TODO: the key's answer.", "accept": "TODO: what else earns credit, or delete this line."}
                for code in codes
            ],
            "vocabMode": "write",
            "vocabLines": 2,
            "vocabTitle": f"Unit {unit} vocabulary",
            "vocabNote": "Write each definition in your own words, using the reading. Each term is in bold where it is first defined.",
        },
        "key": {"teacherNotes": [
            "TODO: sources for every fact and number, and anything a substitute needs to know.",
        ]},
        "keyLabel": "Answer Key",
    }


FIGURE_STUB = '''#!/usr/bin/env python3
"""Figures for the {course} U{unit} unit reading.

    python3 {name} OUT_DIR

The reading builder runs this before it builds. Draw each figure the spec names in a
"figure" block (its "image" file name) into OUT_DIR. Until the spec has figures, it
draws nothing. Look at make_chem_u06_figures.py for a worked example.
"""
import os
import sys


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
'''


def main():
    if len(sys.argv) != 4 or sys.argv[1] not in ("roadmap", "reading") or sys.argv[2] not in ABBR:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    kind, course = sys.argv[1], sys.argv[2]
    try:
        unit = int(sys.argv[3])
    except ValueError:
        print(f"unit must be a number, not {sys.argv[3]!r}", file=sys.stderr)
        return 2
    title, codes = taught_sections(course, unit)
    stem = f"{ABBR[course]}_u{unit:02d}"
    if kind == "roadmap":
        path = HERE / "unit-roadmap" / "specs" / f"{stem}.json"
        spec = roadmap_spec(course, unit, codes)
        extra = None
    else:
        path = HERE / "reading" / "specs" / f"{stem}_reading.json"
        script = f"make_{stem}_figures.py"
        spec = reading_spec(course, unit, codes, script)
        extra = HERE / "reading" / "specs" / script
    if path.exists():
        print(f"{path.relative_to(HERE.parent)} already exists; it was not changed.", file=sys.stderr)
        return 1
    path.write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(HERE.parent)}  ({course.title()} U{unit} {title}: {', '.join(codes)})")
    if extra and not extra.exists():
        extra.write_text(FIGURE_STUB.format(course=course.title(), unit=unit, name=extra.name))
        print(f"wrote {extra.relative_to(HERE.parent)}")
    if kind == "reading":
        sys.path.insert(0, str(HERE))
        from _shull_name import short_title
        if not short_title(course, f"U{unit}"):
            print(f"Note: U{unit} has no row in the Short titles table of courses/{course}/DECISIONS.md, "
                  "and a reading's file name needs one, so the build will stop until it has one. "
                  "That table is a course decision: ask for the short title to be added there.")
    print("Fill in every TODO, then build. Guide:",
          "templates/unit-roadmap/README.md" if kind == "roadmap" else "templates/reading/README.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Guided notes are strictly recall. The build refuses a question.

    "I dont want questions about the slides in the guided notes. I wanted
     guided notes just for them to write what is on the slide. Its strictly
     recall. Record the definition, record the table, record the steps,
     record the concept etc."
                                                    — Matthew Shull, 2026-09-20

This had been stated before and came back, because it was written down nowhere
and the opposite was written down everywhere: the template README, both example
specs and the student-facing "how these notes work" box all described the cue
column as questions to quiz yourself with. A rule that only lives in a document
is not a mechanism. This is the mechanism.

The packet is the page a student fills in while the slide is up. The cue column
names the thing to record - a definition, a table, a sequence, a concept - and
the notes side is where it gets written. Asking a question there changes the
task from recording to answering, which is what a practice set is for.

Both renderers import this. One rule, one place.
"""
import re

# A question mark anywhere, or an opener that makes one. "Whole-number ratios"
# is a recall prompt and "Who discovered it?" is not, so the openers match on a
# word boundary rather than a prefix.
QUESTION_MARK = re.compile(r"\?")
OPENERS = (
    "what", "why", "how", "when", "where", "which", "who", "whom", "whose",
    "is", "are", "was", "were", "do", "does", "did", "can", "could",
    "should", "would", "will", "has", "have", "had",
)
OPENER = re.compile(r"^\s*(?:%s)\b" % "|".join(OPENERS), re.I)

# Where the rule applies. The summary box, the "still fuzzy on" prompt and the
# closing big-picture line are the student reflecting on their own notes, not
# being quizzed on a slide, and are deliberately out of scope.
FIELDS = ("cues", "lead", "notes")


def rows(section):
    """Every row of a section, whichever schema it is written in.

    A legacy spec keeps its rows on the section; a paged spec (SHULL-CHG-0033) keeps
    them under section["pages"][i]["rows"]. Walking only the first is how every paged
    packet went unchecked, so this walks both.
    """
    yield from section.get("rows", []) or []
    for page in section.get("pages", []) or []:
        yield from page.get("rows", []) or []


def offences(spec):
    """Every question in a notes spec's cue column or notes lines.

    Returns a list of (section code, field, text). Empty means the packet is
    recall throughout.
    """
    found = []
    for section in spec.get("sectionsContent", []):
        code = section.get("code", "?")
        for row in rows(section):
            for field in FIELDS:
                entries = row.get(field) or []
                if isinstance(entries, (str, dict)):
                    entries = [entries]
                for entry in entries:
                    if isinstance(entry, str):
                        text = entry
                    else:
                        # A notes line is a string, a {"text": ...} line, or a
                        # {"prompt": ..., "answer": ...} writing line.
                        text = entry.get("text") or entry.get("prompt") or ""
                    # A must-write line is marked with a leading *; the mark is
                    # not part of the sentence.
                    body = str(text).lstrip("*").strip()
                    if QUESTION_MARK.search(body) or OPENER.match(body):
                        found.append((code, field, body))
    return found


# An inline blank is a run of underscores standing in for a word. SHULL-CHG-0069 (section 3 is
# the rule, and brand/SHULL_DESIGN_SYSTEM.md section 11 is its home; section 8 asked for this
# mechanism). Header `fields` (NAME ____ DATE ____) are not in FIELDS and stay exempt, and so do
# fill-in tables and the worked example's `Answer:` ruled line.
INLINE_BLANK = re.compile(r"_{3,}")


def _entries(spec):
    """Yield (section code, field, text) for every cue, lead and notes line in a spec."""
    for section in spec.get("sectionsContent", []):
        code = section.get("code", "?")
        for row in rows(section):
            for field in FIELDS:
                entries = row.get(field) or []
                if isinstance(entries, (str, dict)):
                    entries = [entries]
                for entry in entries:
                    text = entry if isinstance(entry, str) else (
                        entry.get("text") or entry.get("prompt") or "")
                    yield code, field, str(text).lstrip("*").strip()


def blank_offences(spec):
    """Every cue or notes line with an inline underscore blank, as (code, field, text).

    Empty means no inline blanks. Kept apart from offences() so the question rule and the
    blank rule report separately.
    """
    return [(c, f, t) for c, f, t in _entries(spec) if INLINE_BLANK.search(t)]


def check(spec, builder):
    """Print the refusal and return 1, or return 0. Callers return the result."""
    import sys
    blanks = blank_offences(spec)
    if blanks:
        print(f"{builder}: guided notes use no inline fill-in blanks (SHULL-CHG-0069), "
              "and these have one:", file=sys.stderr)
        for code, field, text in blanks:
            where = "cue column" if field == "cues" else "notes line"
            print(f"   {code} \u00b7 {where}: {text}", file=sys.stderr)
        print("\nWrite a cue that names what to record and give it ruled lines sized to the\n"
              "answer. See brand/SHULL_DESIGN_SYSTEM.md section 11.", file=sys.stderr)
    found = offences(spec)
    if not found:
        return 1 if blanks else 0
    print(f"{builder}: guided notes are strictly recall, and these are questions:",
          file=sys.stderr)
    for code, field, text in found:
        where = "cue column" if field == "cues" else "notes line"
        print(f"   {code} · {where}: {text}", file=sys.stderr)
    print("\nA guided-notes packet is what a student writes while the slide is up. Name the\n"
          "thing to record - \"Definition - singularity\", \"The three pieces of evidence\",\n"
          "\"Steps of nebular theory, in order\" - rather than asking for it. Questions about\n"
          "the material belong in a practice set or a quiz, not here.", file=sys.stderr)
    return 1


def ruled_lines(text):
    """How many ruled lines a notes line gets. One rule, both renderers.

    This used to be "a line ending in ? gets two", which the recall rule above
    makes unreachable - there are no questions left to give room to. A label the
    student writes *under* is what needs the room now: "Define protostar:",
    "Core:", "Sunspots:". A line with its blanks inline is filled in place and
    takes one.
    """
    body = str(text).lstrip("*\u270e").rstrip()
    return 2 if body.endswith(":") else 1

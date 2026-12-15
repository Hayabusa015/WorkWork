#!/usr/bin/env python3
"""List every unfilled image slot in a deck spec, with a prompt for each.

SHULL_Slide_System_v2 section 5 defines the image loop: Claude supplies a prompt per
slide, Matt generates and saves it, Claude places it. Step one had no mechanism - the
T-7 audit found a deck with ten empty image wells and no way to get from the JSON to a
finished deck. This is step one.

**It does not invent subject matter.** The deck spec declares what each image is OF,
under `imageSubjects`. A slot with no declared subject gets no prompt - it gets a line
saying the author has to say what the picture is. A script guessing "a photograph that
evokes isotopes" from a headline is how a deck ends up with seven interchangeable
stock-looking images, which is the definition of slop in the standard.

    python3 scripts/image_prompts.py templates/slide/decks/<spec>.json
    python3 scripts/image_prompts.py templates/slide/studio/decks/<spec>.json [--pictures <dir>] [--json]

A Studio spec (SHULL-CHG-0186) declares each slide's "picture" and "background" with the file
name and a "subject"; this script prints the shared style paragraph and a prompt for each file
that is not in the pictures folder yet.
"""
import json, os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "templates", "slide"))

# Slots whose content is a hand-built figure, never a photograph. Anything a student
# reads as science - a number, a label, a formula - is built. A generated Bohr diagram
# has the wrong electron count in a way nobody catches at a glance.
BUILT_ONLY = {"diagram"}

STYLE = (
    "Photorealistic, dramatic studio photography. Matte near-black background. Warm key "
    "light from the upper left, deep shadow on the right. Shallow depth of field, soft "
    "falloff into black at the edges. No text, no labels, no numbers, no watermarks, no "
    "people. Wide 16:9 landscape, subject centred with generous negative space. Clean, "
    "editorial, museum-catalog quality."
)


# The Studio deck look (SHULL-CHG-0186): Matt's Bonding and Molecular Structure deck. One style
# paragraph is pasted once at the start of a ChatGPT chat; then one prompt per missing file. The
# hexes are read from brand/tokens.json, never typed here.
STUDIO_LOOK = (
    "a cinematic, glossy, high-contrast digital render "
    "on a dark charcoal ground ({ground}), lit with warm {primary_name} ({primary}) rim light and "
    "cool {secondary_name} ({secondary}) fill, soft smoky wisps of haze in those two colours, "
    "shallow depth of field. No text, letters, labels, numbers, chemical symbols, logos, "
    "watermarks or people."
)
STUDIO_STYLE = "Match this look for every image I ask for: " + STUDIO_LOOK + " Wide 16:9 landscape unless I say otherwise."
COLOUR_NAMES = {"chemistry": ("orange", "cyan-blue"), "physics": ("amber", "violet"),
                "geology": ("teal", "burnt orange")}
BACKGROUND = ("An abstract background that is almost entirely dark charcoal. {subject} The left two "
              "thirds, the top band and the bottom inch must stay nearly black and plain, because "
              "the slide's text, footer and slide number sit there.")


def studio(spec, spec_path, pictures, as_json=False):
    """Prompts for every Studio picture and background whose file is not there yet.

    With --json (SHULL-CHG-0188) the same list is printed as one JSON object, for Content Factory
    to hand to Codex: the look without the chat wording, and per file its slide, kind, shape,
    subject text and the spec's "check" line (what an Auditor must see before it is placed)."""
    tokens = json.load(open(os.path.join(REPO, "brand", "tokens.json")))
    course = spec["course"]
    # One section, or a whole unit's deck (SHULL-CHG-0191): "sections" lists its codes.
    where = spec["section"] if spec.get("section") is not None else f"Unit {int(spec['unit'])}"
    c = tokens["courses"][course]
    names = COLOUR_NAMES.get(course, ("warm", "cool"))
    pics = pictures or (os.path.join(os.path.dirname(os.path.abspath(spec_path)), spec["pictures"])
                        if spec.get("pictures") else
                        os.path.join(os.path.dirname(os.path.abspath(spec_path)), "pictures",
                                     os.path.splitext(os.path.basename(spec_path))[0]))
    rows = []
    entries = [(i, key, sl.get(key)) for i, sl in enumerate(spec["slides"], 1)
               for key in ("picture", "background")]
    if spec.get("background"):
        entries.insert(0, ("all", "background", spec["background"]))
    for i, key, p in entries:
        if not p or os.path.exists(os.path.join(pics, p["file"])):
            continue
        if not p.get("subject"):
            rows.append((i, key, p["file"], None, None))
            continue
        if key == "background":
            text = BACKGROUND.format(subject=p["subject"])
            shape = "16:9"
        else:
            text = p["subject"]
            shape = "square, 1:1" if p.get("shape") == "square" else "16:9"
        rows.append((i, key, p["file"], f"{text}", (shape, p.get("check"))))
    colours = dict(ground=tokens["ground"]["asphalt"]["hex"], primary=c["primary"]["hex"],
                   secondary=c["secondary"]["hex"], primary_name=names[0], secondary_name=names[1])
    if as_json:
        out = {"schema": "shull.pictures/1", "course": course, "section": where,
               "sections": [str(x) for x in spec.get("sections") or [spec.get("section")]],
               "folder": os.path.abspath(pics), "style": STUDIO_LOOK.format(**colours),
               "pictures": [], "undeclared": []}
        for i, key, fname, text, extra in rows:
            if text is None:
                out["undeclared"].append({"slide": i, "kind": key, "file": fname})
                continue
            shape, check = extra
            out["pictures"].append({"slide": i, "kind": key, "file": fname,
                                    "shape": "1:1" if shape.startswith("square") else "16:9",
                                    "subject": text, "check": check or None})
        # ASCII only: on Windows stdout is not UTF-8, and a subject with H₂O or Na⁺ would otherwise stop the list.
        print(json.dumps(out, indent=2, ensure_ascii=True))
        return 0
    if not rows:
        print(f"Studio pictures - {course.upper()} {where}: all in place in {pics}")
        return 0
    print(f"Studio pictures still missing - {course.upper()} {where}")
    print(f"Save each as PNG in: {pics}\n")
    print("Paste once at the start of the ChatGPT chat:\n")
    print("  " + STUDIO_STYLE.format(**colours) + "\n")
    for i, key, fname, text, extra in rows:
        if text is None:
            print(f"  slide {i!s:>3}  {key}: {fname}\n    No subject declared. Say what the picture is OF in the spec.\n")
            continue
        shape, check = extra
        print(f"  slide {i!s:>3}  {key}: {fname}  ({shape})\n    {text}")
        if check:
            print(f"    Check before class: {check}")
        print()
    print(f"{len(rows)} file(s) missing. The deck builds without them: a missing picture leaves no "
          "frame, and a missing background leaves the plain dark ground.")
    return 0


def main():
    spec = json.load(open(sys.argv[1]))
    if spec.get("look") == "studio":
        pictures = sys.argv[sys.argv.index("--pictures") + 1] if "--pictures" in sys.argv else None
        return studio(spec, sys.argv[1], pictures, as_json="--json" in sys.argv)
    course, unit, section = spec["course"], spec["unit"], spec["section"]
    slots = __import__("subprocess").run(
        ["node", "-e",
         f'process.env.SHULL_COURSE="{course}";'
         'const b=require("./build");console.log(JSON.stringify(b.SLOTS));'],
        cwd=os.path.join(REPO, "templates", "slide"),
        capture_output=True, text=True)
    if slots.returncode:
        print(slots.stderr, file=sys.stderr); return 1
    SLOTS = json.loads(slots.stdout)

    rows, built, undeclared = [], [], []
    for i, sl in enumerate(spec["slides"], 1):
        declared = SLOTS.get(sl["master"], {})
        filled = set((sl.get("images") or {}).keys())
        for name in declared:
            if name in ("eyebrow", "code", "headline", "subhead", "number", "keyq",
                        "problem", "work", "answer", "mustwrite") or re.search(r"_[lb]$", name):
                continue
            if name in filled:
                continue
            if name in (sl.get("unusedImages") or []):
                continue   # deliberately left empty; SHULL-CHG-0066 item 3
            f = sl.get("fields", {})
            subject = f.get("headline", "").replace("\n", " ")
            frame = f.get("subhead", "").replace("\n", " ")
            declared_subject = (sl.get("imageSubjects") or {}).get(name)
            if name in BUILT_ONLY:
                built.append((i, sl["master"], name, subject))
                continue
            if not declared_subject:
                undeclared.append((i, sl["master"], name, subject))
                continue
            # Named for what it is a picture of, per NAMING.md section 3 - never for the
            # slot, or two slides both want chem_u01_s1.4_concept.png.
            slug = re.sub(r"[^a-z0-9]+", "_", declared_subject.lower()).strip("_")[:34]
            fname = f"{course[:4]}_u{int(unit):02d}_s{section}_{slug}.png"
            rows.append((i, sl["master"], name, fname, declared_subject, frame))

    print(f"Image slots still empty — {course.upper()} U{int(unit):02d} S{section}\n")
    if built:
        print("HAND-BUILT, never generated:")
        for i, m, name, subject in built:
            print(f"  slide {i:>2}  {name:<10} {subject}")
            print(f"            Build it. Anything with a number or a label is built.\n")
    if undeclared:
        print("NO SUBJECT DECLARED — no prompt can be written for these:\n")
        for i, m, name, headline in undeclared:
            print(f"  slide {i:>2}  {m}  [{name}]   headline: {headline!r}")
        print('\n  Add an "imageSubjects" entry to each of these slides in the spec, saying what')
        print("  the picture is OF. A prompt guessed from a headline produces an image that could")
        print("  belong to any slide in any deck, which is the thing the standard calls slop.\n")
    if rows:
        print("GENERATE these, save under the given filename, and hand them back:\n")
        for i, m, name, fname, subject, frame in rows:
            print(f"  slide {i:>2}  {m}  [{name}]")
            print(f"    file:   _Brand/Image Library/{course.title()}/{fname}")
            print(f"    prompt: {subject}. {STYLE}\n")
    total = len(rows) + len(undeclared)
    if total:
        print(f"{total} image slot(s) outstanding. The deck is not classroom-ready until they are "
              f"placed.")
    else:
        print("No photographic slots outstanding.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

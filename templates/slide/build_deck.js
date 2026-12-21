/* Build a section's deck, or a whole unit's, from a JSON spec, on the twelve-layout masters.
 *
 * One section: "section": "4.2". A whole unit (SHULL-CHG-0191): "sections": ["7.1", ..., "7.4"],
 * and the slide that starts each section (normally its 02_SECTION_TITLE) carries "section": "7.2".
 * Each listed section is started once, in the listed order; every slide after it carries that
 * section's code in its footer, and slides before the first carry the unit's code only.
 *
 *   SHULL_COURSE=chemistry node build_deck.js decks/chem_u01_s01.4_isotopes.json out.pptx
 *
 * Optional spec features (both backwards-compatible; absent = no change):
 *   Run markup inside any field string:  ^{...} superscript run,  _{...} subscript run.
 *     "Mg^{2+}"  "10^{-19} J"  "3d^{5}"  "H_{2}O"  - the run keeps the placeholder's size,
 *     font and colour (a baseline-shift attribute only). Use the true minus U+2212 in a
 *     superscript only after confirming Archivo carries it. A string with no markup is
 *     passed through untouched. Line caps and the 110-char must-write check count the
 *     text with markup stripped. No nesting; an unclosed "^{" is an error.
 *   Teacher notes:  "notes": "text" on a slide object -> that slide's speaker notes.
 *
 * The masters come from build.js; this file only places content into them. That split
 * is the point: a deck can never introduce geometry or colour of its own, because it
 * has no way to. Everything it can set is a placeholder the master already declared.
 */
const fs = require("fs");
const path = require("path");

const specPath = process.argv[2];
if (!specPath) {
  console.error("usage: SHULL_COURSE=<course> node build_deck.js <spec.json> [out.pptx]");
  process.exit(1);
}
const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));

// The spec declares its own course. Trusting an env var over the spec is how a
// Chemistry deck gets built in Geology teal.
process.env.SHULL_COURSE = spec.course;

const pres = require("./build");
const K = require("./tokens.generated");

const COURSE_CODE = { chemistry: "CHEM", physics: "PHYS", geology: "GEO" };
const code = COURSE_CODE[spec.course];
if (!code) { console.error(`unknown course "${spec.course}"`); process.exit(1); }

/* Step 0 of workflows/build-deliverable.md: confirm the section code exists in that
 * course's DECISIONS.md before anything is built. Not in a skill, not in a filename
 * someone suggested - in the decisions file.
 *
 * This check runs HERE, at the build, because that is where it bites. T-10 found the
 * gap: a spec declaring Chemistry 1.9 produced a finished deck footered U01 S01.9, and
 * nothing objected. A wrong footer on a printed packet is the exact defect the naming
 * standard was written to stop, and a rule that lives only in a workflow document is
 * not a mechanism. */
const DECISIONS = path.join(__dirname, "..", "..", "courses", spec.course, "DECISIONS.md");
if (!fs.existsSync(DECISIONS)) {
  console.error(`build_deck: no decisions file at ${DECISIONS} — cannot verify the section code`);
  process.exit(1);
}
const decisions = fs.readFileSync(DECISIONS, "utf8");
const mapEnd = decisions.indexOf("## Course sequencing rules");
const curriculum = mapEnd > 0 ? decisions.slice(0, mapEnd) : decisions;
const known = new Set((curriculum.match(/(?<![\d.])\d{1,2}\.\d(?![\d])/g) || []));
const UNIT_DECK = Array.isArray(spec.sections);
if (UNIT_DECK && spec.section != null) { console.error('build_deck: a spec names "section" or "sections", not both'); process.exit(1); }
const CODES = UNIT_DECK ? spec.sections.map(String) : [String(spec.section)];
if (!CODES.length || CODES.includes("undefined") || new Set(CODES).size !== CODES.length) {
  console.error('build_deck: a spec needs "section", or "sections" listing each code once'); process.exit(1);
}
for (const c of CODES) {
  if (!known.has(c)) {
    console.error(`build_deck: section ${c} is not in courses/${spec.course}/DECISIONS.md`);
    console.error("Nothing is built against a code that is not in the decisions file. Stop and ask.");
    process.exit(1);
  }
  if (parseInt(spec.unit, 10) !== parseInt(c.split(".")[0], 10)) {
    console.error(`build_deck: unit ${spec.unit} disagrees with section ${c}`);
    process.exit(1);
  }
}
/* Which section each slide belongs to (a whole unit's deck: the last slide that named one). */
const SLIDE_SECTION = [];
{
  const started = [], bad = [];
  let current = UNIT_DECK ? null : CODES[0];
  spec.slides.forEach((sl, i) => {
    if (sl.section != null) {
      const c = String(sl.section);
      if (!UNIT_DECK) { if (c !== CODES[0]) bad.push(`slide ${i + 1} names section ${c}, but this deck is ${CODES[0]}`); }
      else if (!CODES.includes(c)) bad.push(`slide ${i + 1} names section ${c}, which "sections" does not list`);
      else if (started.includes(c)) bad.push(`slide ${i + 1} starts section ${c} a second time`);
      else { started.push(c); current = c; }
    }
    SLIDE_SECTION.push(current);
  });
  if (UNIT_DECK) {
    const none = CODES.filter((c) => !started.includes(c));
    if (none.length) bad.push(`no slide starts ${none.join(", ")}; give the slide that opens each section "section"`);
    else if (started.join() !== CODES.join()) bad.push(`sections start in the order ${started.join(", ")}; "sections" lists ${CODES.join(", ")}`);
  }
  if (bad.length) { console.error("build_deck: " + bad.join("\nbuild_deck: ")); process.exit(1); }
}

/* PNG header read, so an image can be fitted to its slot without pulling in a library. */
function pngSize(file) {
  const b = fs.readFileSync(file, { start: 0, end: 32 });
  if (b.length < 24 || b.readUInt32BE(0) !== 0x89504e47) return null;
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
}

const pad = (n) => String(n).padStart(2, "0");
const UNIT = `U${pad(spec.unit)}`;
const sectCode = (c) => `S${pad(c.split(".")[0])}.${c.split(".")[1]}`;
const { documentName, shortTitle } = require("../shull_name.cjs");
const sectionTopic = shortTitle(fs.readFileSync(DECISIONS, "utf8"), CODES[0]);
// A unit deck is named for the unit's short title (a U<n> row in the Short titles table), as Content Factory names it.
const unitShort = UNIT_DECK && CODES.length > 1 ? shortTitle(decisions, `U${parseInt(spec.unit, 10)}`) : undefined;
let OUT = process.argv[3];
if (!OUT) {
  try { OUT = documentName({ course: spec.course, type: "Slides", sections: CODES, unit: spec.unit, topic: sectionTopic, unitTitle: unitShort, extension: "pptx" }); }
  catch (e) { console.error(`build_deck: no file name for this deck: ${e.message}. Give the output path.`); process.exit(1); }
}

const EYEBROW = `UNIT ${pad(spec.unit)}  •  ${spec.course.toUpperCase()}`;
const footerCode = (c) => (c ? `${UNIT} • ${sectCode(c)}` : UNIT);

/* The line caps are the reason this file exists rather than someone hand-placing text.
   Slide System v2: over the cap you split the slide, you never shrink type to fit. */
const CAPS = K.lineCaps;

/* The tab under a must-write bar: which notes block this slide fills (SHULL-CHG-0054).
   One run at the 16pt floor, sized to its text and right-aligned to the bar. Every bar
   leaves at least 0.28 in above the footer, which is what one 16pt line needs. */
const TAB_PT = 16;
const tabText = (title, write) => write ? `\u270E  IN YOUR NOTES:  ${title}` : `CHECK YOUR WORK  \u00B7  ${title}`;
const tabWidth = (text) => 0.13 * text.length + 0.4;
function notesTab(s, slot, title, write) {
  const text = tabText(title, write);
  const w = tabWidth(text);
  s.addText(text, { x: slot.x + slot.w - w, y: slot.y, w, h: slot.h, fontFace: K.fonts.body,
    fontSize: TAB_PT, bold: true, color: write ? K.ground.parchment : K.ground.graphite,
    align: "center", valign: "middle", margin: 0,
    fill: { color: write ? K.ground.asphalt : K.ground.parchment } });
}

const problems = [];
let n = 0;

/* ^{..} / _{..} markup. Returns null when the string has none, so plain text takes
   exactly the path it always did. Otherwise returns pptxgenjs text runs; "\n" becomes
   breakLine on the preceding run, matching how pptxgenjs treats it in a plain string. */
const MARK = /([\^_])\{([^{}]*)\}/g;
const hasMarkup = (t) => { MARK.lastIndex = 0; return MARK.test(t); };
const stripMarkup = (t) => t.replace(MARK, "$2");
function toRuns(text) {
  const runs = [];
  const lines = text.split("\n");
  lines.forEach((line, li) => {
    let last = 0, m;
    const push = (t, o) => { if (t) runs.push({ text: t, options: o || {} }); };
    MARK.lastIndex = 0;
    while ((m = MARK.exec(line))) {
      push(line.slice(last, m.index));
      push(m[2], m[1] === "^" ? { superscript: true } : { subscript: true });
      last = m.index + m[0].length;
    }
    push(line.slice(last));
    if (li < lines.length - 1) {
      if (!runs.length) runs.push({ text: "", options: {} });
      runs[runs.length - 1].options.breakLine = true;
    }
  });
  return runs;
}

for (const slide of spec.slides) {
  n += 1;
  const s = pres.addSlide({ masterName: slide.master });
  const fields = Object.assign({}, slide.fields);

  const declared = pres.PLACEHOLDERS[slide.master];
  if (!declared) { problems.push(`slide ${n}: no master named ${slide.master}`); continue; }

  // Furniture every slide carries - but only where the master actually declares it.
  // 02_SECTION_TITLE has no eyebrow; adding one anyway is not a no-op, it is a stray
  // text box in whatever font the renderer picks.
  if (declared.includes("eyebrow") && !("eyebrow" in fields)) fields.eyebrow = EYEBROW;
  if (declared.includes("code") && !("code" in fields)) {
    fields.code = slide.master === "12_DECK_INDEX" ? "TEMPLATE" : footerCode(SLIDE_SECTION[n - 1]);
  }

  /* Images go into a named slot, never at coordinates. A deck that could place an image
     at an arbitrary x/y would be a deck that can invent geometry, which is the one thing
     this split exists to prevent. The image is fitted inside the slot and centred, so a
     wrong aspect ratio letterboxes instead of stretching. */
  /* An image slot the slide does not use (SHULL-CHG-0066 item 3). The master draws the
     well, and a slide cannot delete a master's shape, so the well is painted over in the
     slide's own ground. Nothing moves: the space stays empty. Added before any text so
     it sits under everything else on the slide. */
  for (const slotName of slide.unusedImages || []) {
    const well = (pres.WELLS[slide.master] || {})[slotName];
    if (!well) { problems.push(`slide ${n} (${slide.master}): no image slot "${slotName}" to leave unused`); continue; }
    if (slide.images && slotName in slide.images) {
      problems.push(`slide ${n}: image slot "${slotName}" is both filled and marked unused`); continue;
    }
    const pad = 0.03;   // the well's outline straddles its edge
    for (const r of well.rects) {
      s.addShape("rect", { x: Math.max(0, r.x - pad), y: Math.max(0, r.y - pad),
                           w: r.w + 2 * pad, h: r.h + 2 * pad,
                           fill: { color: well.color } });
    }
    for (const r of well.redraw) {
      s.addShape("rect", { x: r.x, y: r.y, w: r.w, h: r.h, line: r.line });
    }
    delete fields[slotName];
  }

  /* `reveal` stacks a second image of the same size over a slot, so a click can show the
     answer after the class predicts: same slot, same fit, so it lands exactly on top. */
  const placements = Object.entries(slide.images || {}).map(([k, v]) => [k, v, "img"])
    .concat(Object.entries(slide.reveal || {}).map(([k, v]) => [k, v, "reveal"]));
  for (const [slotName, imgRel, kind] of placements) {
    const slot = (pres.SLOTS[slide.master] || {})[slotName];
    if (!slot) { problems.push(`slide ${n} (${slide.master}): no slot "${slotName}"`); continue; }
    const imgPath = path.resolve(path.dirname(specPath), imgRel);
    if (!fs.existsSync(imgPath)) { problems.push(`slide ${n}: image not found — ${imgRel}`); continue; }
    const dim = pngSize(imgPath);
    let { x, y, w, h } = slot;
    if (dim) {
      const scale = Math.min(w / dim.w, h / dim.h);
      const fw = dim.w * scale, fh = dim.h * scale;
      x += (w - fw) / 2; y += (h - fh) / 2; w = fw; h = fh;
    }
    s.addImage({ path: imgPath, x, y, w, h, objectName: `${kind}:${slotName}`,
      altText: slide.alt && slide.alt[slotName] ? slide.alt[slotName] : path.basename(imgPath) });
    delete fields[slotName];   // the slot's prompt text is replaced by the image
  }

  /* SHULL-CHG-0054: a must-write bar means "this goes in your notes", and it says where.
     `notes` names the notes block the slide fills (its title, which is this slide's
     headline). `notes: false` marks a slide with nothing new to write - a solution slide -
     and its bar reads CHECK ONLY. A spec that names its notes packet (`notesPacket`)
     must say one or the other on every slide that has a bar. */
  const hasBar = declared.includes("mustwrite");
  if (hasBar && !("mwlabel" in fields)) fields.mwlabel = slide.notes === false ? "CHECK ONLY" : "MUST WRITE";
  if (typeof slide.notes === "string") {
    if (!hasBar) {
      problems.push(`slide ${n} (${slide.master}): "notes" needs a must-write bar, and this layout has none. ` +
                    "Students write from a slide with a bar: use 03, 07, 09 or 10.");
    } else if (tabWidth(tabText(slide.notes, true)) > pres.SLOTS[slide.master].notestab.w) {
      problems.push(`slide ${n}: notes tab "${slide.notes}" is wider than the must-write bar`);
    } else {
      notesTab(s, pres.SLOTS[slide.master].notestab, slide.notes, true);
    }
  } else if (slide.notes === false && hasBar) {
    notesTab(s, pres.SLOTS[slide.master].notestab, "nothing new to write", false);
  } else if (spec.notesPacket && hasBar) {
    problems.push(`slide ${n} (${slide.master}): it has a must-write bar, so say which notes block it fills ` +
                  `("notes": "<block title>") or that it has nothing to write ("notes": false)`);
  }

  for (const [ph, txt] of Object.entries(fields)) {
    if (txt === null || txt === undefined) continue;
    if (!declared.includes(ph)) {
      problems.push(`slide ${n} (${slide.master}): no placeholder "${ph}" — declared: ${declared.join(", ")}`);
      continue;
    }
    const str = String(txt);
    if (/[\^_]\{/.test(str.replace(MARK, ""))) { problems.push(`slide ${n}: field ${ph}: unbalanced ^{ or _{ markup`); continue; }
    s.addText(hasMarkup(str) ? toRuns(str) : str, { placeholder: ph, objectName: `ph:${ph}` });
  }

  /* Builds: click groups, in order. Each name is a placeholder ("a2_b") or an image
     ("img:diagram", "reveal:diagram"). Everything not named is on the slide from the start.
     The timing XML is written by scripts/add_slide_builds.py after the file exists. */
  const named = new Set(Object.keys(fields).map(k => `ph:${k}`)
    .concat(Object.keys(slide.images || {}).map(k => `img:${k}`))
    .concat(Object.keys(slide.reveal || {}).map(k => `reveal:${k}`)));
  for (const group of slide.builds || []) {
    for (const nm of group) {
      const full = nm.includes(":") ? nm : `ph:${nm}`;
      if (!named.has(full)) problems.push(`slide ${n}: build names "${nm}", which is not on the slide`);
    }
  }
  if (slide.notes) s.addNotes(String(slide.notes));

  // Cap check. A card body of five lines is a slide that should have been two slides.
  const bodyKeys = Object.keys(fields).filter(k => /_b$/.test(k) || k === "mustwrite" || k === "subhead");
  for (const k of bodyKeys) {
    const lines = stripMarkup(String(fields[k] || "")).split("\n").filter(l => l.trim()).length;
    const cap = k === "mustwrite" ? 2 : 4;
    if (lines > cap) problems.push(`slide ${n} (${slide.master}) field ${k}: ${lines} lines, cap ${cap}`);
  }
  const mwLen = fields.mustwrite ? stripMarkup(String(fields.mustwrite)).length : 0;
  if (mwLen > 110) {
    problems.push(`slide ${n}: must-write is ${mwLen} chars — it has to fit one bar`);
  }
}

if (problems.length) {
  console.error(`build_deck: refusing to write — ${problems.length} problem(s)`);
  for (const p of problems) console.error("  " + p);
  console.error(`\nLine caps: ${JSON.stringify(CAPS)}`);
  console.error("Over a cap, split the slide. Never shrink type to fit.");
  process.exit(1);
}

pres.writeFile({ fileName: OUT }).then(f => {
  console.log(`wrote ${f}  —  ${code} ${UNIT} ${CODES.map(sectCode).join(", ")}, ${n} slides`);
  // pptxgenjs stores its zip parts almost uncompressed - about 5x larger than it
  // needs to be. Found during T-7, when the file size turned out to matter.
  const r = require("child_process").spawnSync(
    "python3", [path.join(__dirname, "..", "..", "scripts", "repack_pptx.py"), f],
    { encoding: "utf8" });
  if (r.status === 0) process.stdout.write(r.stdout);
  else console.error("repack skipped:", (r.stderr || "").trim());
  if (spec.slides.some(sl => (sl.builds || []).length)) {
    // Placeholders ignore objectName, so the post-processor finds them by their layout
    // index instead; it needs each master's placeholder names in declared order to do that.
    const phMap = path.join(require("os").tmpdir(), `shull_ph_${process.pid}.json`);
    fs.writeFileSync(phMap, JSON.stringify(spec.slides.map(sl => pres.PLACEHOLDERS[sl.master])));
    const b = require("child_process").spawnSync(
      "python3", [path.join(__dirname, "..", "..", "scripts", "add_slide_builds.py"), f, specPath, phMap],
      { encoding: "utf8" });
    fs.unlinkSync(phMap);
    if (b.status === 0) process.stdout.write(b.stdout);
    else { console.error("add_slide_builds failed:", (b.stderr || "").trim()); process.exitCode = 1; }
  }
});

/* SHULL OS: the Studio deck look (SHULL-CHG-0186).
 *
 *   node templates/slide/studio/build_studio.js <spec.json> [out.pptx] [--pictures <dir>]
 *
 * A spec is one section ("section": "4.2") or a whole unit's deck ("sections": ["7.1", ..., "7.4"],
 * SHULL-CHG-0191): then each listed section has its own opener slide, in the listed order, and the
 * slides after an opener belong to that section (its code is in their footer). A whole-unit deck may
 * start with a unit opener: an opener slide with no "section".
 *
 * A second look beside the twelve-layout template in ../build.js, taken from Matt's Chemistry
 * Units 04-05 Bonding and Molecular Structure deck: dark ground on every slide, a breadcrumb,
 * a periodic-table button (Chemistry), framed topic pictures, brown-header tables, an
 * orange-ruled takeaway bar and a numbered chip on every slide. Short noun-phrase titles only.
 *
 * Who makes what (Matt, 2026-12-13): Claude writes the content and the structure; ChatGPT or
 * Codex makes the visual layer, a picture and a background for each slide, fitted to its
 * topic. Anything a student reads as science (a number, a label, an electron count) is built
 * here, never generated.
 *
 * Pictures are optional, so a deck is always teachable before they exist:
 *   - an opener with no art specified can use a local FENIX backdrop (see README);
 *   - a slide's "picture" file missing -> no frame is drawn and the text takes the full width;
 *   - a slide's "background" file missing -> the deck's shared "background", else the plain
 *     dark ground. Figure slides always keep the plain ground, because their click build
 *     hides an electron under a ground-coloured disc.
 * Missing files are listed at the end of the build. scripts/image_prompts.py writes the
 * ChatGPT prompts for exactly those files.
 *
 * Colours come from brand/tokens.json through ../tokens.generated.js. The course, unit and
 * section titles come from the course DECISIONS.md, so a spec never types a course fact.
 */
const fs = require("fs");
const path = require("path");
const { execFileSync } = require("child_process");

const HERE = __dirname, SLIDE = path.join(HERE, ".."), REPO = path.join(SLIDE, "..", "..");
const PptxGenJS = require(path.join(SLIDE, "node_modules", "pptxgenjs"));
const JSZip = require(path.join(SLIDE, "node_modules", "jszip"));
const K = require(path.join(SLIDE, "tokens.generated"));
const { documentName, shortTitle } = require(path.join(REPO, "templates", "shull_name.cjs"));

/* ---------- arguments and spec ---------- */
const args = process.argv.slice(2);
const pi = args.indexOf("--pictures");
const pictureArg = pi >= 0 ? args.splice(pi, 2)[1] : null;
if (pi >= 0 && !pictureArg) { console.error("build_studio: --pictures needs a folder"); process.exit(1); }
const [specPath, outArg] = args;
if (!specPath) {
  console.error("usage: node build_studio.js <spec.json> [out.pptx] [--pictures <dir>]");
  process.exit(1);
}
const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));
const fail = (msg) => { console.error(`build_studio: ${msg}`); process.exit(1); };
if (spec.look !== "studio") fail(`"${specPath}" is not a Studio spec ("look": "studio")`);
const CO = K.courses[spec.course];
if (!CO) fail(`unknown course "${spec.course}"`);

/* ---------- course facts from DECISIONS.md (never typed in a spec) ----------
 * Read by app/curriculum.mjs, the same parser the app's section picker uses, so the builder and
 * the picker can never disagree. It skips retired, folded and dropped codes. */
const DECISIONS = path.join(REPO, "courses", spec.course, "DECISIONS.md");
const decisions = fs.readFileSync(DECISIONS, "utf8");
const CUR = JSON.parse(execFileSync(process.execPath, ["--input-type=module", "-e",
  `import { parseCurriculum } from ${JSON.stringify("file://" + path.join(REPO, "app", "curriculum.mjs"))};
   import fs from "fs";
   console.log(JSON.stringify(parseCurriculum(fs.readFileSync(${JSON.stringify(DECISIONS)}, "utf8"), ${JSON.stringify(spec.course)})));`]).toString());
/* One section ("section") or a whole unit's deck ("sections", SHULL-CHG-0191). */
const UNIT_DECK = Array.isArray(spec.sections);
if (UNIT_DECK && spec.section != null) fail('a spec names "section" (one section) or "sections" (a whole unit\'s deck), not both');
const CODES = UNIT_DECK ? spec.sections.map(String) : [String(spec.section)];
if (!CODES.length || CODES.includes("undefined")) fail('a spec needs "section", or "sections" with at least one code');
if (new Set(CODES).size !== CODES.length) fail(`"sections" lists a code twice: ${CODES.join(", ")}`);
const UNIT = CUR.units.find((u) => u.unit === Number(spec.unit));
const TITLE_OK = (t) => !/[*#`]|\s---\s/.test(t) && t.length <= 80;
/* code -> { title, short, opener }: the short title where the course has one. The curriculum parser can
 * carry a unit's trailing notes into its last section's title; a title with markdown in it is never
 * shown or written into the file. */
const SECTIONS = new Map(CODES.map((code) => {
  if (Number(code.split(".")[0]) !== Number(spec.unit)) fail(`unit ${spec.unit} disagrees with section ${code}`);
  const sec = UNIT && UNIT.sections.find((x) => x.code === code);
  if (!sec) fail(`section ${code} (unit ${spec.unit}) is not a live code in courses/${spec.course}/DECISIONS.md. Nothing is built against a code that is not in the decisions file, or one that is retired.`);
  const short = shortTitle(decisions, code);
  const opener = short || sec.title;
  if (!TITLE_OK(opener)) fail(`the title read for ${code} from DECISIONS.md is not clean ("${opener.slice(0, 60)}..."). Add a row for ${code} to the Short titles table.`);
  return [code, { title: sec.title, short, opener }];
}));
const UNIT_TITLE = UNIT.title;
/* The unit's short title (a U<n> row in the Short titles table) names a unit deck's file and its unit
 * opener, as it names Content Factory's expected file; else the full unit title. */
const UNIT_SHORT = shortTitle(decisions, `U${Number(spec.unit)}`) || UNIT_TITLE;
if (UNIT_DECK && !TITLE_OK(UNIT_SHORT)) fail(`the unit title read for unit ${spec.unit} from DECISIONS.md is not clean ("${UNIT_SHORT.slice(0, 60)}..."). Add a U${Number(spec.unit)} row to the Short titles table.`);

const pad = (n) => String(n).padStart(2, "0");
const COURSE_LABEL = CO.label;
const CRUMB = `SHULL ${COURSE_LABEL} / ${pad(spec.unit)} / ${UNIT_TITLE.toUpperCase()}`;
const UNIT_FOOT = `${COURSE_LABEL} UNIT ${Number(spec.unit)}`;
const footFor = (code) => (code ? `${COURSE_LABEL} ${code}` : UNIT_FOOT);
const ONE = CODES.length === 1;   // one section, whichever way the spec names it
const topic = ONE ? SECTIONS.get(CODES[0]).opener : UNIT_SHORT;
let OUT = outArg;
if (!OUT) {
  try { OUT = path.join(process.cwd(), documentName({ course: spec.course, type: "Slides", sections: CODES, unit: spec.unit, topic, unitTitle: UNIT_SHORT, extension: "pptx" })); }
  catch (e) { fail(`no file name for this deck: ${e.message}. Give the output path, or add a short title to the Short titles table.`); }
}

/* Which section each slide belongs to. One-section deck: every slide is that section's. Whole-unit
 * deck: an opener with "section" starts that section, an opener without one is the unit opener, and
 * every other slide belongs to the opener before it (null: the unit's own slides, before the first
 * section opener). Each listed section has exactly one opener, in the listed order. */
const structure = [];
const SLIDE_SECTION = [];
{
  let current = UNIT_DECK ? null : CODES[0];
  const opened = [];
  spec.slides.forEach((sl, i) => {
    const n = i + 1;
    if (sl.layout === "opener") {
      if (!UNIT_DECK) {
        if (sl.section != null && String(sl.section) !== CODES[0]) structure.push(`slide ${n}: the opener names section ${sl.section}, but this deck is ${CODES[0]}.`);
      } else if (sl.section == null) {
        if (opened.length) structure.push(`slide ${n}: a unit opener (an opener with no "section") comes before the first section's opener.`);
        current = null;
      } else {
        const code = String(sl.section);
        if (!SECTIONS.has(code)) structure.push(`slide ${n}: the opener names section ${code}, which "sections" does not list.`);
        else if (opened.includes(code)) structure.push(`slide ${n}: section ${code} already has an opener.`);
        else { opened.push(code); current = code; }
      }
    } else if (sl.section != null) {
      structure.push(`slide ${n}: only an opener names a section; this slide belongs to the opener before it.`);
    }
    SLIDE_SECTION.push(current);
  });
  if (UNIT_DECK) {
    const missingOpeners = CODES.filter((c) => !opened.includes(c));
    if (missingOpeners.length) structure.push(`no opener slide for ${missingOpeners.join(", ")}. A whole-unit deck gives every listed section its own opener ({ "layout": "opener", "section": "${missingOpeners[0]}" }).`);
    else if (opened.join() !== CODES.join()) structure.push(`the section openers run ${opened.join(", ")}; "sections" lists ${CODES.join(", ")}. Put them in the same order.`);
  }
}
const openerTitle = (i) => (SLIDE_SECTION[i] ? SECTIONS.get(SLIDE_SECTION[i]).opener : UNIT_SHORT);
const PICS = pictureArg || spec.pictures && path.resolve(path.dirname(specPath), spec.pictures)
  || path.join(path.dirname(specPath), "pictures", path.basename(specPath, ".json"));

/* ---------- colours (tokens only) and geometry ---------- */
const G = K.ground, F = K.fonts.body;
const C = {
  ground: G.asphalt, text: G.white, soft: G.parchment, muted: G.mutedOnDark,
  primary: CO.primary, secondary: CO.secondary,
  panel: G.graphite, bar: G.graphite, cell: G.graphite, head: G.tableHeader, rule: G.ruleOnDark,
  innerElectron: G.ruleHairline,
};
const W = K.geom.W, H = K.geom.H, X = 0.5, CW = W - 2 * X;   // Studio keeps 0.5 in side margins
const FLOOR = K.floor;   // 16 pt: everything a student reads from a seat

/* ---------- rules a spec must meet (refuse, never shrink) ---------- */
const plain = (t) => String(t || "").replace(/[\^_]\{([^}]*)\}/g, "$1");
/* Estimated wrapped lines: greedy word wrap at a characters-per-inch figure for Trade Gothic Next
 * (about 0.5 em a character; 18 pt is 8 characters an inch). Deliberately a little pessimistic. */
function lines(t, widthIn, pt) {
  const perLine = Math.max(1, Math.floor(widthIn * 136 / pt));
  // Capitals and wide letters take more room than the average character.
  const len = (w) => w.length + 0.4 * (w.match(/[A-Z MW]/g) || []).length;
  let n = 1, cur = 0;
  for (const w of plain(t).split(/\s+/).filter(Boolean)) {
    const wl = len(w);
    if (wl > perLine) {   // a word wider than the line breaks across lines
      n += (cur ? 1 : 0) + Math.ceil(wl / perLine) - 1;
      cur = wl % perLine || perLine;
      continue;
    }
    if (cur && cur + 1 + wl > perLine) { n += 1; cur = wl; } else cur += (cur ? 1 : 0) + wl;
  }
  return n;
}
const LINE = (pt) => pt * 1.05 / 72 + 0.02;   // inches a line takes
const TITLE_LINE = 44 * 1.2 / 72;            // the opener title's line, measured looser
const BODY_FLOOR_Y = 6.0;                     // nothing may run into the takeaway rule at 6.12
const BLOCK_TOP = 2.45, TABLE_TOP = 2.5, ROW_H = 0.52;
/* Blocks stack by their own wrapped height, never by a fixed gap, so a long one cannot overrun
 * the next. Widths are those beside a picture whenever the slide declares one, so a deck that
 * fits before its pictures exist still fits once they are placed. */
function stack(list, w) {
  let y = BLOCK_TOP;
  const at = (list || []).map((b) => {
    const h = lines(b.body, w, 18) * LINE(18);
    const here = { y, h };
    y += Math.max(1.15, 0.38 + h + 0.3);
    return here;
  });
  const last = at[at.length - 1];
  return { at, end: last ? last.y + 0.38 + last.h : BLOCK_TOP };
}
/* Each table row is as tall as its tallest wrapped cell. */
function rowHeights(sl) {
  const cols = sl.table[0].length, colW = sl.colW || Array(cols).fill(6.6 / cols);
  return sl.table.map((r) => Math.max(ROW_H, ...r.map((c, j) => lines(c, colW[j] - 0.2, 18) * LINE(18) + 0.08)));
}
const sum = (a) => a.reduce((x, y) => x + y, 0);
const blockW = (sl, hasPic) => sl.layout === "figure" ? 4.1 : hasPic ? 5.9 : CW - 0.5;
const tableTextW = (hasPic) => (hasPic ? 6.9 : CW - 0.5);
const TABLE_MAX_W = 7.6 - X - 0.15;   // left of the picture
const openerTitleW = (hasPic) => (hasPic ? 4.9 : 9.5);
const problems = [...structure];
spec.slides.forEach((sl, i) => {
  const n = i + 1, t = plain(sl.title);
  if (sl.layout !== "opener") {
    if (!t) problems.push(`slide ${n}: no title`);
    if (/\?/.test(t)) problems.push(`slide ${n}: the title "${t}" is a question. Titles are short noun phrases ("Bond Dipoles"); put the question in the subtitle.`);
    if (t.split(/\s+/).length > 6) problems.push(`slide ${n}: the title "${t}" is over 6 words. Shorten it.`);
  }
  if (plain(sl.subtitle).length > 120) problems.push(`slide ${n}: the subtitle is ${plain(sl.subtitle).length} characters; the cap is 120.`);
  if (sl.layout !== "opener" && lines(sl.title, 9.6, 32) > 1) problems.push(`slide ${n}: the title "${t}" would wrap. Shorten it.`);
  if (sl.layout === "table" && !(Array.isArray(sl.table) && sl.table.length > 1)) problems.push(`slide ${n}: a table slide needs "table": a header row and at least one data row.`);
  if ((sl.blocks || []).length > 3) problems.push(`slide ${n}: ${sl.blocks.length} blocks; the cap is 3. Split the slide.`);
  (sl.blocks || []).forEach((b, j) => { if (plain(b.body).length > 110) problems.push(`slide ${n}: block ${j + 1} is ${plain(b.body).length} characters; the cap is 110.`); });
  if (plain(sl.takeaway).length > 95) problems.push(`slide ${n}: the takeaway is ${plain(sl.takeaway).length} characters; the cap is 95.`);
  if (sl.table && sl.table.length - 1 > K.lineCaps.tableDataRows) problems.push(`slide ${n}: ${sl.table.length - 1} table rows; the cap is ${K.lineCaps.tableDataRows}.`);
  const declaresPic = !!(sl.picture && sl.picture.file);
  if (sl.blocks && sl.blocks.length) {
    const st = stack(sl.blocks, blockW(sl, declaresPic));
    if (st.end > BODY_FLOOR_Y) problems.push(`slide ${n}: the blocks run to ${st.end.toFixed(2)} in, into the takeaway. Shorten them or split the slide.`);
  }
  if (sl.layout === "table" && Array.isArray(sl.table)) {
    const bottom = TABLE_TOP + sum(rowHeights(sl));
    const end = sl.text ? bottom + 0.3 + lines(sl.text, tableTextW(declaresPic), 18) * LINE(18) : bottom;
    if (end > BODY_FLOOR_Y) problems.push(`slide ${n}: ${sl.text ? "the table and its text run" : "the table runs"} to ${end.toFixed(2)} in, into the takeaway. Use fewer or shorter rows, or split the slide.`);
    const cw = (sl.colW || []).reduce((a, b) => a + b, 0);
    if (declaresPic && cw > TABLE_MAX_W) problems.push(`slide ${n}: the table is ${cw.toFixed(2)} in wide; beside a picture it may be ${TABLE_MAX_W.toFixed(2)} in.`);
  }
  if (sl.layout === "opener") {
    const ot = openerTitle(i), code = SLIDE_SECTION[i];
    const tl = lines(ot, openerTitleW(declaresPic), 44);
    if (tl > 2) problems.push(`slide ${n}: the opener title "${ot}" would take ${tl} lines; ${code ? `add a short title for ${code} to the Short titles table in DECISIONS.md` : "add a short U${Number(spec.unit)} title to the Short titles table, or start the deck with the first section's opener"}.`);
  }
  if (sl.layout === "figure" && sl.background) problems.push(`slide ${n}: a figure slide keeps the plain ground; remove its background.`);
});
if (problems.length) fail("the spec breaks the Studio rules:\n  " + problems.join("\n  "));

/* ---------- pictures: present or listed as missing ---------- */
const missing = [];
const have = (f) => f && fs.existsSync(path.join(PICS, f));
function pictureFile(sl, n, key) {
  const p = sl[key];
  if (!p || !p.file) return null;
  if (have(p.file)) return path.join(PICS, p.file);
  missing.push(`slide ${n} ${key}: ${p.file}`);
  return null;
}

/* ---------- drawing helpers ---------- */
const pres = new PptxGenJS();
pres.layout = "LAYOUT_WIDE";
pres.author = "Matthew Shull";
pres.company = "SHULL Science";
pres.title = ONE ? `SHULL ${COURSE_LABEL} ${CODES[0]} ${topic}` : `SHULL ${COURSE_LABEL} Unit ${Number(spec.unit)} ${UNIT_SHORT}`;

function runs(t, base = {}) {
  const out = [];
  String(t).split(/(\^\{[^}]*\}|_\{[^}]*\})/).forEach((p) => {
    if (!p) return;
    const m = p.match(/^([\^_])\{(.*)\}$/);
    if (m) out.push({ text: m[2], options: { ...base, [m[1] === "^" ? "superscript" : "subscript"]: true } });
    else out.push({ text: p, options: { ...base } });
  });
  return out;
}
const txt = (s, t, o) => s.addText(runs(t, { color: o.color || C.text, bold: !!o.bold }), {
  x: o.x, y: o.y, w: o.w, h: o.h, fontFace: F, fontSize: o.size || 18, align: o.align || "left",
  valign: o.valign || "top", margin: 0, objectName: o.name, lineSpacingMultiple: 1.05,
});
const colorOf = (k) => ({ primary: C.primary, secondary: C.secondary, text: C.text })[k || "primary"] || C.primary;

const PT = spec.course === "chemistry" && spec.periodicTable !== false;
const content = spec.slides;
const REF = content.length + 1;   // the hidden periodic-table slide

const SHARED_BG = spec.background && spec.background.file
  ? (have(spec.background.file) ? path.join(PICS, spec.background.file) : (missing.push(`deck background: ${spec.background.file}`), null))
  : null;
const placedBg = new WeakSet();
const bgPlaced = (s) => placedBg.has(s);
// FENIX is decoration. A request for art, even a file still to come, wins.
// Keep the right side clear of text. Never reject a previously valid long title.
const FENIX_WIDTH = 7.5;
function openerBackdrop(sl, title) {
  if (sl.fenix === false || spec.fenix === false || sl.picture || sl.background || spec.background) return null;
  if (lines(title, FENIX_WIDTH, 44) > 2 || lines(sl.subtitle, FENIX_WIDTH, 20) > 2) return null;
  const file = path.join(HERE, "assets", "fenix", spec.course + ".jpg");
  return fs.existsSync(file) ? file : null;
}

function ground(s, n, sl, plainGround, fallback = null) {
  const bg = plainGround ? null : (pictureFile(sl, n, "background") || SHARED_BG || fallback);
  s.background = bg ? { path: bg } : { color: C.ground };
  if (bg) placedBg.add(s);
}
function chrome(s, n, sl, { thumb = true, plainGround = false, groundDone = false, onPicture = false } = {}) {
  if (!groundDone) ground(s, n, sl, plainGround);
  // Over a picture or background the muted 9 pt footer can vanish into a glow (SHULL-CHG-0187):
  // there the footer is white and the number chip gets a dark edge.
  const overPicture = onPicture || bgPlaced(s);
  const footColor = overPicture ? C.text : C.muted;
  txt(s, CRUMB, { x: X, y: 0.32, w: 8, h: 0.3, size: 11, bold: true });
  if (thumb && PT) {
    s.addShape(pres.ShapeType.rect, { x: 10.42, y: 0.12, w: 2.62, h: 1.32, fill: { color: C.ground }, line: { color: C.rule, width: 0.75 } });
    s.addImage({ path: path.join(HERE, "assets", "periodic_table_thumb.png"), x: 10.47, y: 0.17, w: 2.52, h: 1.22, hyperlink: { slide: REF, tooltip: "Open the periodic table" } });
    txt(s, "PERIODIC TABLE • CLICK TO ENLARGE", { x: 10.42, y: 1.48, w: 2.62, h: 0.2, size: 8, color: C.muted });
  }
  txt(s, "SHULL SCIENCE", { x: X, y: 7.05, w: 3, h: 0.25, size: 9, color: footColor });
  txt(s, footFor(SLIDE_SECTION[n - 1]), { x: 9.6, y: 7.05, w: 2.5, h: 0.25, size: 9, color: footColor, align: "right" });
  s.addShape(pres.ShapeType.roundRect, { x: 12.25, y: 6.93, w: 0.6, h: 0.42, fill: { color: C.primary },
    line: overPicture ? { color: C.ground, width: 1.5 } : { color: C.primary }, rectRadius: 0.08 });
  txt(s, String(n), { x: 12.25, y: 6.93, w: 0.6, h: 0.42, size: 16, bold: true, color: C.ground, align: "center", valign: "middle" });
}
function heading(s, title, sub) {
  txt(s, title, { x: X, y: 0.78, w: 9.6, h: 0.75, size: 32, bold: true });
  if (sub) txt(s, sub, { x: X, y: 1.62, w: 9.6, h: 0.62, size: 18, color: C.soft });
}
function takeaway(s, t) {
  if (!t) return;
  s.addShape(pres.ShapeType.line, { x: X, y: 6.12, w: CW, h: 0, line: { color: C.primary, width: 1.5 } });
  s.addShape(pres.ShapeType.roundRect, { x: X, y: 6.2, w: CW, h: 0.58, fill: { color: C.bar }, line: { color: C.bar }, rectRadius: 0.06 });
  txt(s, t, { x: X + 0.2, y: 6.2, w: CW - 0.4, h: 0.58, size: 18, bold: true, valign: "middle" });
}
function blocks(s, list, x, w) {
  const { at } = stack(list, w);
  (list || []).forEach((b, i) => {
    const name = b.reveal ? `c${b.reveal}_block${i}` : undefined;
    txt(s, b.label, { x, y: at[i].y, w, h: 0.34, size: 18, bold: true, color: colorOf(b.color), name: name && name + "_label" });
    txt(s, b.body, { x, y: at[i].y + 0.38, w, h: at[i].h, size: 18, name: name && name + "_body" });
  });
}
function picture(s, file, x, y, w, h, caption) {
  s.addShape(pres.ShapeType.rect, { x: x - 0.04, y: y - 0.04, w: w + 0.08, h: h + 0.08, fill: { color: C.panel }, line: { color: C.rule, width: 0.75 } });
  s.addImage({ path: file, x, y, w, h, sizing: { type: "cover", w, h } });
  if (caption) txt(s, caption, { x, y: y + h + 0.1, w, h: 0.34, size: 16, color: C.secondary, align: "center" });
}
function table(s, rows, x, y, colW, rowH) {
  const body = rows.map((r, i) => r.map((c) => ({
    text: runs(c, { color: C.text, bold: i === 0 }),
    options: { fill: { color: i === 0 ? C.head : C.cell }, valign: "middle" },
  })));
  s.addTable(body, { x, y, colW, rowH, fontFace: F, fontSize: 18, border: { type: "solid", color: C.rule, pt: 0.75 }, margin: [0.04, 0.1, 0.04, 0.1] });
}

/* ---------- built figure: Bohr electron transfer ---------- */
const SUP = { 1: "", 2: "2", 3: "3" };
function bohrTransfer(s, fig) {
  const from = fig.from, to = fig.to;
  const moves = from.shells[from.shells.length - 1];
  const toLast = to.shells[to.shells.length - 1];
  if (moves > 3 || toLast + moves !== 8) fail(`the transfer ${from.symbol} -> ${to.symbol} does not leave ${to.symbol} with 8 outer electrons`);
  const cap = (k) => (k === 0 ? 2 : 8);
  for (const a of [from, to]) a.shells.forEach((e, k) => { if (e > cap(k)) fail(`${a.symbol} level ${k + 1} holds ${e}; at most ${cap(k)} are drawn`); });
  const levels = Math.max(from.shells.length, to.shells.length);
  if (levels > 4) fail("a Bohr figure draws at most four levels");
  const R = Array.from({ length: levels }, (_, k) => 0.5 + k * (levels > 3 ? 0.26 : 0.3));
  const two = [-90, 90], eight = [0, 180, -90, 90, -45, 45, 135, 225];   // order: facing first
  const pos = (cx, cy, k, deg) => [cx + R[k] * Math.cos(deg * Math.PI / 180), cy + R[k] * Math.sin(deg * Math.PI / 180)];
  const dot = (x, y, color, name) => s.addShape(pres.ShapeType.ellipse, { x: x - 0.08, y: y - 0.08, w: 0.16, h: 0.16, fill: { color }, line: { color }, objectName: name });
  const outerFrom = [0, 45, -45], openTo = [180, 135, 225];
  const atom = (cx, cy, a, color, outerAngles) => {
    R.slice(0, a.shells.length).forEach((r) => s.addShape(pres.ShapeType.ellipse, { x: cx - r, y: cy - r, w: 2 * r, h: 2 * r, line: { color: C.rule, width: 1 }, fill: { type: "none" } }));
    s.addShape(pres.ShapeType.ellipse, { x: cx - 0.3, y: cy - 0.3, w: 0.6, h: 0.6, fill: { color: C.panel }, line: { color: C.secondary, width: 1.5 } });
    txt(s, a.symbol, { x: cx - 0.3, y: cy - 0.3, w: 0.6, h: 0.6, size: 18, bold: true, align: "center", valign: "middle" });
    a.shells.forEach((e, k) => {
      const outer = k === a.shells.length - 1;
      const angles = k === 0 ? two : outer ? outerAngles(e) : eight;
      angles.slice(0, e).forEach((deg, i) => dot(...pos(cx, cy, k, deg), outer ? color : C.innerElectron, `c0_${a.symbol}_${k}_${i}`));
    });
  };
  const A = [2.0, 3.85], B = [6.3, 3.85];
  atom(A[0], A[1], from, C.primary, (e) => outerFrom.slice(0, e));
  atom(B[0], B[1], to, C.secondary, (e) => eight.filter((d) => !openTo.slice(0, moves).includes(d)).slice(0, e));
  const kA = from.shells.length - 1, kB = to.shells.length - 1;
  outerFrom.slice(0, moves).forEach((deg, i) => {
    const [ex, ey] = pos(A[0], A[1], kA, deg), [gx, gy] = pos(B[0], B[1], kB, openTo[i]);
    s.addShape(pres.ShapeType.ellipse, { x: ex - 0.12, y: ey - 0.12, w: 0.24, h: 0.24, fill: { color: C.ground }, line: { color: C.ground }, objectName: `c1_leaves${i}` });
    s.addShape(pres.ShapeType.ellipse, { x: ex - 0.1, y: ey - 0.1, w: 0.2, h: 0.2, fill: { type: "none" }, line: { color: C.primary, width: 1, dashType: "dash" }, objectName: `c1_ghost${i}` });
    dot(gx, gy, C.primary, `c1_gains${i}`);
  });
  const [ax] = pos(A[0], A[1], kA, 0), [bx] = pos(B[0], B[1], kB, 180);
  s.addShape(pres.ShapeType.line, { x: ax + 0.2, y: A[1], w: bx - ax - 0.4, h: 0, line: { color: C.primary, width: 2.5, endArrowType: "triangle" }, objectName: "c1_arrow" });
  const cfg = (sh) => sh.join(", ");
  const ionFrom = from.shells.slice(0, -1), ionTo = [...to.shells.slice(0, -1), 8];
  txt(s, `${from.name}   ${cfg(from.shells)}`, { x: A[0] - 1.6, y: 5.07, w: 3.2, h: 0.34, size: 18, align: "center", color: C.soft });
  txt(s, `${to.name}   ${cfg(to.shells)}`, { x: B[0] - 1.6, y: 5.07, w: 3.2, h: 0.34, size: 18, align: "center", color: C.soft });
  txt(s, `${from.symbol}^{${SUP[moves]}+}   ${cfg(ionFrom)}`, { x: A[0] - 1.6, y: 5.5, w: 3.2, h: 0.36, size: 20, bold: true, align: "center", color: C.primary, name: "c2_ion_from" });
  txt(s, `${to.symbol}^{${SUP[moves]}−}   ${cfg(ionTo)}`, { x: B[0] - 1.6, y: 5.5, w: 3.2, h: 0.36, size: 20, bold: true, align: "center", color: C.secondary, name: "c2_ion_to" });
}

/* ---------- the slides ---------- */
const NOTE = "Generated imagery is illustrative.";
const notesFor = (sl, picturesOnSlide) => [picturesOnSlide ? NOTE : null, ...[].concat(sl.notes || [])].filter(Boolean).join("\n");

content.forEach((sl, i) => {
  const n = i + 1, s = pres.addSlide();
  if (sl.layout === "opener") {
    const code = SLIDE_SECTION[i], ot = openerTitle(i);
    const backdrop = openerBackdrop(sl, ot);
    ground(s, n, sl, false, backdrop);
    const pic = pictureFile(sl, n, "picture");
    if (pic) s.addImage({ path: pic, x: 5.6, y: 0, w: W - 5.6, h: H, sizing: { type: "cover", w: W - 5.6, h: H } });
    chrome(s, n, sl, { thumb: false, groundDone: true, onPicture: !!pic });   // after the picture, so the footer sits on top
    const titleW = backdrop ? FENIX_WIDTH : openerTitleW(!!pic);
    const subW = backdrop ? FENIX_WIDTH : (pic ? 4.6 : 8.5);
    txt(s, code || `UNIT ${pad(spec.unit)}`, { x: X, y: 2.1, w: 4.9, h: 0.4, size: 20, bold: true, color: C.primary });
    const th = lines(ot, titleW, 44) * TITLE_LINE;
    txt(s, ot, { x: X, y: 2.55, w: titleW, h: th, size: 44, bold: true });
    if (sl.subtitle) txt(s, sl.subtitle, { x: X, y: 2.55 + th + 0.25, w: subW, h: 1.0, size: 20, color: C.soft });
    s.addNotes(notesFor(sl, !!pic || bgPlaced(s)));
    return;
  }
  const plainGround = sl.layout === "figure";
  chrome(s, n, sl, { plainGround });
  heading(s, sl.title, sl.subtitle);
  if (sl.layout === "figure") {
    if (!sl.figure || sl.figure.type !== "bohr-transfer") fail(`slide ${n}: a figure slide needs a built figure ("type": "bohr-transfer")`);
    bohrTransfer(s, sl.figure);
    blocks(s, sl.blocks, 8.75, 4.1);
    takeaway(s, sl.takeaway);
    s.addNotes(notesFor({ notes: ["Built figure, no generated image.", ...[].concat(sl.notes || [])] }, false));
    return;
  }
  const pic = pictureFile(sl, n, "picture");
  if (sl.layout === "content") {
    blocks(s, sl.blocks, X, blockW(sl, !!pic));
    if (pic) picture(s, pic, 6.95, 2.35, 5.85, 3.29, sl.picture.caption);
  } else if (sl.layout === "table") {
    const cols = sl.table[0].length, colW = sl.colW || Array(cols).fill(6.6 / cols);
    const rh = rowHeights(sl);
    table(s, sl.table, X, TABLE_TOP, colW, rh);
    const below = TABLE_TOP + sum(rh) + 0.3;
    if (sl.text) txt(s, sl.text, { x: X, y: below, w: tableTextW(!!pic), h: lines(sl.text, tableTextW(!!pic), 18) * LINE(18), size: 18, color: C.soft });
    if (pic) picture(s, pic, 7.6, TABLE_TOP, 5.2, 2.93, sl.picture.caption);
  } else fail(`slide ${n}: unknown layout "${sl.layout}" (opener, content, figure, table)`);
  takeaway(s, sl.takeaway);
  s.addNotes(notesFor(sl, !!pic || bgPlaced(s)));
});

/* The hidden periodic table, reached from every thumbnail; Back returns to the slide you came from. */
if (PT) {
  const s = pres.addSlide();
  s.hidden = true;   // pptxgenjs ignores addSlide({ hidden: true }); the property is what it writes
  s.background = { color: C.ground };
  txt(s, "Periodic Table", { x: X, y: 0.25, w: 6, h: 0.5, size: 24, bold: true });
  const th = 6.05, tw = th * 1650 / 1275;
  s.addImage({ path: path.join(HERE, "assets", "periodic_table.png"), x: (W - tw) / 2, y: 0.85, w: tw, h: th });
  s.addShape(pres.ShapeType.roundRect, { x: 11.6, y: 0.25, w: 1.25, h: 0.5, fill: { color: C.primary }, line: { color: C.primary }, rectRadius: 0.08, objectName: "back_btn" });
  txt(s, "Back", { x: 11.6, y: 0.25, w: 1.25, h: 0.5, size: 18, bold: true, color: C.ground, align: "center", valign: "middle", name: "back_btn_text" });
  s.addNotes("Reference slide, hidden. Back (or right-click > Last Viewed) returns to the slide you came from.");
}

/* ---------- finish: things pptxgenjs cannot write ---------- */
const LAST_VIEWED = '<a:hlinkClick r:id="" action="ppaction://hlinkshowjump?jump=lastslideviewed"/>';
// pptxgenjs writes every notes line into one run joined by CR LF; PowerPoint shows that as one
// paragraph with stray breaks. Each line becomes its own paragraph.
const notesClean = (x) => x.replace(/<a:p><a:r>(<a:rPr[^>]*\/>)<a:t>([^<]*)<\/a:t><\/a:r>(<a:endParaRPr[^>]*\/>)<\/a:p>/g,
  (_, rpr, text, end) => text.split(/\r?\n/).map((l) => `<a:p><a:r>${rpr}<a:t>${l}</a:t></a:r>${end}</a:p>`).join(""));
(async () => {
  const buf = await pres.write({ outputType: "nodebuffer" });
  const zip = await JSZip.loadAsync(buf);
  for (const name of Object.keys(zip.files)) {
    if (/^ppt\/slides\/slide\d+\.xml$/.test(name)) {
      const x = await zip.file(name).async("string");
      zip.file(name, x.replace(/(<p:cNvPr id="\d+" name="back_btn(?:_text)?">)(<\/p:cNvPr>)/g, `$1${LAST_VIEWED}$2`));
    } else if (/^ppt\/notesSlides\/notesSlide\d+\.xml$/.test(name)) {
      zip.file(name, notesClean(await zip.file(name).async("string")));
    }
  }
  fs.mkdirSync(path.dirname(path.resolve(OUT)), { recursive: true });
  fs.writeFileSync(OUT, await zip.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));
  // Click builds: objects named c<N>_ fade in on click N (scripts/add_named_click_builds.py).
  execFileSync("python3", ["-I", path.join(REPO, "scripts", "add_named_click_builds.py"), OUT], { stdio: "inherit" });
  console.log(`wrote ${OUT}`);
  if (missing.length) {
    console.log(`\n${missing.length} picture(s) not found in ${PICS}; those slides fall back cleanly:`);
    missing.forEach((m) => console.log(`  ${m}`));
    console.log(`Prompts for them: python3 scripts/image_prompts.py ${specPath}`);
  } else console.log("All pictures placed.");
})().catch((e) => fail(e.message));

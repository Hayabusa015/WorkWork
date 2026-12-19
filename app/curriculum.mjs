/* The curriculum, read from courses/<course>/DECISIONS.md at request time.
 *
 * Nothing here is stored. A cached or generated copy of the unit and section
 * map would be a second place a course fact lives, and a stale one is exactly
 * the defect that put a U5 footer on a U4 packet. The decisions file is read,
 * parsed, and thrown away on every request.
 *
 * The three roadmaps are formatted differently, because each was adopted
 * verbatim from the document Matt already had:
 *
 *   ### U1 · The Universe & Solar System — 6 sections    (geology)
 *   **U0 · Physics Math Review** — 4 sections            (physics)
 *   **U0 Foundations of Chemistry** (4 sections)         (chemistry)
 *   **U6 Chemical Nomenclature** (6 section codes, 4 taught) — *note*   (chemistry)
 *
 * All three shapes are read rather than one being imposed on files that were
 * correct already — the same choice templates/_shull_docx.py made.
 */

/* Git checks out CRLF on Windows, and the desktop app IS Windows. Node does not
   translate line endings the way Python's text mode does, so a regex written
   against \n silently stops matching on the machine the app actually runs on.
   Every entry point here normalises first. app/design.test.mjs runs the whole
   module against CRLF text so this cannot come back quietly. */
const lf = text => String(text).replace(/\r\n?/g, '\n');

// The unit heading, in all its shapes. Group 1 is the unit number, group 2
// the title, groups 3/4 the declared section count in either notation. The
// newer Chemistry form, "(6 section codes, 4 taught)" (SHULL-CHG-0125), puts
// its taught count in group 5: a unit's retired and folded codes are listed
// with the unit but are not taught, so the taught count is the one to check.
const UNIT_HEADINGS = [
  /^###\s+U(\d{1,2})\s*[·.:]\s*(.+?)\s*—\s*(\d+)\s+sections?\b/,
  /^\*\*U(\d{1,2})\s*[·.:]?\s*([^*]+?)\*\*\s*(?:—\s*(\d+)\s+sections?\b|\((\d+)\s+sections?(?:\s+codes?,\s*(\d+)\s+taught)?\))/,
];

// A phase heading ends the unit above it without starting a new one.
const PHASE = /^###\s+Phase\b/;
const NEXT_SECTION = /^##\s(?!#)/;

/** The curriculum-map region of a decisions file, or the whole file. */
function mapRegion(text) {
  const start = text.search(/^##\s+Curriculum map/m);
  if (start < 0) return text;
  const rest = text.slice(start + 3);
  const end = rest.search(NEXT_SECTION);
  return end < 0 ? rest : rest.slice(0, end);
}

function unitHeading(line) {
  for (const pattern of UNIT_HEADINGS) {
    const m = line.match(pattern);
    if (m) return {unit: Number(m[1]), title: m[2].trim().replace(/[\s·—-]+$/, ''),
                   declared: Number(m[5] ?? m[3] ?? m[4]) || null};
  }
  return null;
}

// "6.5 — RETIRED", "1.4 Isotopes — FOLDED into 1.3, code retired", "3.5 … — DROPPED, code retired".
const RETIRED_PIECE = /(?:^\s*[—–-]\s*retired\b|[—–-]\s*(?:retired|folded|dropped)\b)/i;

/** The sections listed under one unit heading, backticked or plain. */
function sections(body, unit) {
  const out = [];
  for (const piece of body.split('·')) {
    // `4.1` Plate Boundaries   |   4.1 Plate Boundaries   |   9.5 Spontaneity `EXT`
    const m = piece.match(/^\s*`?(\d{1,2})\.(\d)`?\s+(.+?)\s*$/);
    if (!m || Number(m[1]) !== unit) continue;
    // "6.5 — RETIRED, never reused" is a retired code, not a section (SHULL-CHG-0125).
    if (RETIRED_PIECE.test(m[3])) continue;
    let title = m[3].replace(/`EXT`/g, '').replace(/\s{2,}/g, ' ').trim();
    const ext = /`EXT`/.test(m[3]);
    if (!title) continue;
    out.push({code: `${m[1]}.${m[2]}`, title, ext});
  }
  return out;
}

/**
 * Parse one course's decisions text.
 *
 * Every unit declares how many sections it has. When the parse disagrees with
 * that declaration the unit carries a `warning` and the app says so, because a
 * silently short section list is how a teacher builds against the wrong code.
 */
export function parseCurriculum(text, course) {
  const region = mapRegion(lf(text));
  const lines = region.split(/\r?\n/);
  const units = [];
  let open = null, body = [];

  const close = () => {
    if (!open) return;
    const found = sections(body.join(' '), open.unit);
    if (open.declared && found.length !== open.declared) {
      open.warning = `The decisions file declares ${open.declared} sections for U${open.unit} `
                   + `but ${found.length} could be read. Check courses/${course}/DECISIONS.md `
                   + 'before building against this unit.';
    }
    units.push({...open, sections: found});
    open = null; body = [];
  };

  for (const line of lines) {
    const heading = unitHeading(line);
    if (heading) { close(); open = heading; continue; }
    if (PHASE.test(line)) { close(); continue; }
    // Block quotes are the roadmap's own commentary. They cite section codes
    // ("`4.4` covers all three convergent subtypes") and must not be read as
    // section entries.
    if (!open || /^\s*>/.test(line)) continue;
    body.push(line);
  }
  close();

  units.sort((a, b) => a.unit - b.unit);
  return {course, units};
}

/**
 * Every section code in the file, by the same pattern the print builders use
 * (templates/_shull_docx.py `known_sections`). The picker is cross-checked
 * against this: the app must never offer a code a builder would refuse.
 */
export function knownSections(rawText) {
  const text = lf(rawText);
  const end = text.indexOf('## Course sequencing rules');
  const scope = end > 0 ? text.slice(0, end) : text;
  const known = new Set(scope.match(/(?<![\d.])\d{1,2}\.\d(?![\d])/g) || []);
  // A retired, folded or dropped code ("6.5 — RETIRED, never reused") is never
  // offered or accepted by the app (SHULL-CHG-0125). If the same code is also listed live
  // elsewhere, it stays known.
  const live = new Set(scope.replace(/(?<![\d.])\d{1,2}\.\d[^·\n]*?[—–-]\s*(?:RETIRED|FOLDED|DROPPED)\b/gi, m => m.replace(/(?<![\d.])\d{1,2}\.\d/, '')).match(/(?<![\d.])\d{1,2}\.\d(?![\d])/g) || []);
  return new Set([...known].filter(code => live.has(code)));
}

/** Drop anything the builders would not accept, and say what was dropped. */
export function curriculum(text, course) {
  const parsed = parseCurriculum(text, course);
  const known = knownSections(text);
  for (const unit of parsed.units) {
    const rejected = unit.sections.filter(s => !known.has(s.code));
    if (rejected.length) {
      unit.sections = unit.sections.filter(s => known.has(s.code));
      unit.warning = `${rejected.map(s => s.code).join(', ')} could not be confirmed against the `
                   + 'course decisions and has been withheld.';
    }
  }
  parsed.units = parsed.units.filter(u => u.sections.length);
  // The filename topic (SHULL-CHG-0041): attached so the browser never builds a name from a full title.
  for (const unit of parsed.units) {
    unit.short = shortTitle(text, `U${unit.unit}`);
    for (const s of unit.sections) s.short = shortTitle(text, s.code);
  }
  return parsed;
}

/**
 * The document types, read from standards/NAMING.md rather than listed here.
 * The fixed list is a standard, and a standard lives in exactly one place.
 */
export function documentTypes(namingText) {
  const m = lf(namingText).match(/\*\*Types:\*\*([\s\S]*?)\n\n/);
  if (!m) return [];
  return [...m[1].matchAll(/`([A-Za-z_]+)`/g)].map(x => x[1]);
}

/**
 * The filename from standards/NAMING.md §2 (SHULL-CHG-0024, course letter SHULL-CHG-0148), built by the same
 * helper the repository builders use so the app cannot drift from them.
 */
import {createRequire} from 'node:module';
const {documentName: buildName, courseLetter: buildCourseLetter, COURSE_LETTER: LETTERS, shortTitle: buildShortTitle, referenceTitles: buildReferenceTitles} = createRequire(import.meta.url)('../templates/shull_name.cjs');

/** The short title for a section code ("1.3") or unit ("U1"), from a course's decisions text. */
export const shortTitle = (decisionsText, key) => buildShortTitle(decisionsText, key);

/** The course-level Reference topics (REF rows) from a course's decisions text. SHULL-CHG-0069. */
export const referenceTitles = (decisionsText) => buildReferenceTitles(decisionsText);

/**
 * A course's "Reference folder" table (SHULL-CHG-0194): the document types that file in
 * `[Course]/Reference/` whatever their scope. Each row is {type, descriptor}; descriptor null means
 * every file of that type, otherwise the file's topic must end with that word. No table, no rows.
 */
export function referenceFolder(decisionsText) {
  const m = decisionsText.match(/^## Reference folder[ \t]*$([\s\S]*?)(?=^## |(?![\s\S]))/m);
  if (!m) return [];
  const bare = (x) => x.replace(/`/g, '').trim();
  return [...m[1].matchAll(/^\|([^|\n]+)\|([^|\n]+)\|[ \t]*$/gm)]
    .map((r) => [bare(r[1]), bare(r[2])])
    .filter(([type]) => /^[A-Za-z_]+$/.test(type) && type.toLowerCase() !== 'type')
    .map(([type, d]) => ({type, descriptor: /^(any)?$/i.test(d) ? null : d}));
}

export const COURSE_CODE = {chemistry: 'CHEM', physics: 'PHYS', geology: 'GEO'};

/** The one-letter filename prefix for a course (SHULL-CHG-0148); the map lives in shull_name.cjs. */
export const COURSE_LETTER = LETTERS;
export const courseLetter = (course) => buildCourseLetter(course);

export function documentName({course, type, unit, sections: codes = [], topic, unitTitle, version, key, extension = 'docx', descriptor, scope, units}) {
  return buildName({course, type, sections: codes, unit, topic, unitTitle, version, key, extension, descriptor, scope, units});
}

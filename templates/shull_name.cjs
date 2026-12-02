/* The SHULL filename grammar, in one place for the JS builders and the app.
 * Rule and worked examples: standards/NAMING.md §2 (SHULL-CHG-0024, short topics SHULL-CHG-0041,
 * course-level SHULL-CHG-0069, course letter SHULL-CHG-0148). The Python builders use
 * templates/_shull_name.py, which implements the same grammar; both are pinned to the
 * same examples by their tests, and both pin the same COURSE_LETTER map.
 */
function clean(text) {
  return String(text).replace(/[\\/:*?"<>|]/g, "").replace(/\s{2,}/g, " ").replace(/^[ .]+|[ .]+$/g, "");
}

const MAX_TOPIC = 20;

/* The course prefix (SHULL-CHG-0148). Kept equal to COURSE_LETTER in _shull_name.py by the tests. */
const COURSE_LETTER = Object.freeze({ chemistry: "C", physics: "P", geology: "G" });
const COURSE_ALIASES = { chem: "chemistry", phys: "physics", geo: "geology" };

/* The one-letter prefix for a course: the folder name (chemistry, physics, geology) or the short form
 * the repo uses (chem/CHEM, phys/PHYS, geo/GEO). Throws otherwise. */
function courseLetter(course) {
  let k = String(course ?? "").trim().toLowerCase();
  k = COURSE_ALIASES[k] || k;
  if (!Object.prototype.hasOwnProperty.call(COURSE_LETTER, k)) {
    throw new Error(`unknown course ${JSON.stringify(course ?? null)}: expected chemistry, physics or geology (or chem, phys, geo)`);
  }
  return COURSE_LETTER[k];
}

/* The short title for a section ("1.3") or unit ("U1"), from the Short titles table in a course's
 * DECISIONS.md text (SHULL-CHG-0041). undefined if there is no row: never auto-shortened. */
function shortTitle(decisionsText, key) {
  const m = decisionsText.match(/^## Short titles\s*$([\s\S]*?)(?=^## )/m);
  if (!m) return undefined;
  const norm = (k) => { k = String(k).trim(); return /^u/i.test(k) ? "U" + k.slice(1).replace(/^0+/, "") : k; };
  const want = norm(key);
  for (const row of m[1].matchAll(/^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$/gm)) {
    if (norm(row[1]) === want) return clean(row[2]) || undefined;
  }
  return undefined;
}

/* The course-level topics: every row coded REF in the Short titles table (SHULL-CHG-0069). */
function referenceTitles(decisionsText) {
  const m = decisionsText.match(/^## Short titles\s*$([\s\S]*?)(?=^## )/m);
  if (!m) return [];
  return [...m[1].matchAll(/^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$/gm)]
    .filter((r) => r[1].trim().toUpperCase() === "REF").map((r) => clean(r[2])).filter(Boolean);
}

function documentName({ course, type, sections, unit, topic, unitTitle, version, key = false, extension = "docx", descriptor, scope }) {
  const letter = courseLetter(course); // required (SHULL-CHG-0148)
  if (scope === "course") {
    // Course-level: a whole-year document. Reference only, PDF, no version or key, no code (SHULL-CHG-0069).
    if (String(type) !== "Reference") throw new Error(`course-level names are for Reference only, not "${type}"`);
    if (version || key) throw new Error("a course-level Reference takes no version or key");
    const t = topic ? clean(topic) : "";
    if (!t) throw new Error("a course-level name always has a topic: a REF row in the course Short titles table");
    if (t.length > MAX_TOPIC) throw new Error(`topic "${t}" is ${t.length} characters; the limit is ${MAX_TOPIC}. Use the short title from the course decisions file.`);
    return `${letter} Reference - ${t}.pdf`;
  }
  let label = String(type).replace(/_/g, " ");
  if (version) label += ` ${version}`;
  if (key) label += " Key";
  const codes = sections.map(String);
  const single = codes.length === 1;
  const head = single ? `${letter}${codes[0]}` : `${letter} Unit ${Number(unit)}`;
  const tail = single ? topic : unitTitle;
  const t = tail ? clean(tail) : "";
  if (t.length > MAX_TOPIC) throw new Error(`topic "${t}" is ${t.length} characters; the limit is ${MAX_TOPIC}. Use the short title from the course decisions file.`);
  let name = `${head} ${label}${t ? ` - ${t}` : ""}`;
  if (descriptor) {
    const have = new Set(t.split(/\s+/).map((w) => w.toLowerCase()));
    const extra = clean(descriptor).split(/\s+/).filter((w) => w && !have.has(w.toLowerCase())).join(" ");
    if (extra) name += t ? ` ${extra}` : ` - ${extra}`;
  }
  return `${name}.${extension}`;
}

module.exports = { documentName, courseLetter, COURSE_LETTER, shortTitle, referenceTitles, clean, MAX_TOPIC };

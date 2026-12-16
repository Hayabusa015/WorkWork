// templates/content-factory.json is the list of templates Content Factory (Shull Desktop Suite) offers.
// Content Factory leaves out any entry it can't use, so a mistake here would quietly drop a template
// from Create. These checks catch that in WorkWork, before it ships.
import {test} from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const repo = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const list = JSON.parse(fs.readFileSync(path.join(repo, 'templates', 'content-factory.json'), 'utf8'));
const styles = JSON.parse(fs.readFileSync(path.join(repo, 'templates', 'picture-styles.json'), 'utf8'));
// The families whose builder can place a picture from its spec (templates/README.md, "Pictures made by Codex").
const PICTURE_FAMILIES = new Set(['slide', 'worksheet', 'notes', 'lab', 'reading', 'test-mc']);
const catalog = JSON.parse(fs.readFileSync(path.join(repo, 'app', 'public', 'previews', 'catalog.json'), 'utf8'));

// The Types line in standards/NAMING.md §2: "**Types:** `Slides` · `Guided_Notes` · ..."
function namingTypes() {
  const text = fs.readFileSync(path.join(repo, 'standards', 'NAMING.md'), 'utf8');
  const start = text.indexOf('**Types:**');
  assert.ok(start >= 0, 'standards/NAMING.md has no **Types:** line');
  const block = text.slice(start, text.indexOf('\n\n', start));
  return [...block.matchAll(/`([A-Za-z_]+)`/g)].map(m => m[1]);
}

test('the Content Factory template list has the shull.templates/1 shape', () => {
  assert.equal(list.schema, 'shull.templates/1');
  assert.ok(list.templates && typeof list.templates === 'object' && !Array.isArray(list.templates));
  assert.ok(Object.keys(list.templates).length > 0);
});

test('every listed template is one Content Factory will accept', () => {
  const types = namingTypes();
  const families = new Map(catalog.families.map(f => [f.id, f]));
  for (const [id, t] of Object.entries(list.templates)) {
    assert.match(id, /^[a-z0-9][a-z0-9-]*$/, `${id}: a family name is lower case, digits and -`);
    assert.ok(types.includes(t.type), `${id}: ${t.type} is not a Type in standards/NAMING.md`);
    assert.match(t.skill, /^[a-z0-9][a-z0-9-]*$/, `${id}: bad skill name`);
    assert.ok(fs.existsSync(path.join(repo, '.claude', 'skills', t.skill, 'SKILL.md')),
      `${id}: .claude/skills/${t.skill}/SKILL.md does not exist`);
    assert.ok(Array.isArray(t.formats) && t.formats.length, `${id}: no formats`);
    for (const f of t.formats) assert.ok(['docx', 'pdf', 'pptx', 'xlsx'].includes(f), `${id}: unknown format ${f}`);
    if ('split' in t) assert.ok(['each', 'combined'].includes(t.split), `${id}: split is each or combined`);
    if ('noKey' in t) assert.equal(typeof t.noKey, 'boolean', `${id}: noKey is true or false`);
    // descriptor: the words after the topic that tell two templates of one Type apart
    // (standards/NAMING.md §2, "A descriptor"), e.g. "Multiple Choice" and "Written" for two Tests.
    if ('descriptor' in t) assert.match(t.descriptor, /^[A-Za-z0-9][A-Za-z0-9 ]{0,30}$/, `${id}: descriptor is a few plain words`);
    // pictures: who may make a document's pictures for Content Factory. "codex": Codex on Matt's
    // ChatGPT plan makes them (SHULL-CHG-0188 for slides, SHULL-CHG-0190 for the other documents
    // whose builders can place a picture). pictureStyle is the style Create starts on; it must be a
    // style in templates/picture-styles.json, and "studio" belongs to the Studio deck alone.
    if ('pictures' in t) {
      assert.ok(Array.isArray(t.pictures) && t.pictures.every(x => x === 'codex'), `${id}: pictures lists only "codex"`);
      assert.ok(PICTURE_FAMILIES.has(id), `${id}: its builder cannot place a picture, so Content Factory cannot offer pictures for it`);
      assert.ok(t.pictureStyle in styles.styles, `${id}: pictureStyle "${t.pictureStyle}" is not in templates/picture-styles.json`);
      assert.equal(t.pictureStyle === 'studio', t.type === 'Slides', `${id}: only a slide deck starts on the studio style, and a deck starts on it`);
    } else {
      assert.ok(!('pictureStyle' in t), `${id}: pictureStyle without pictures`);
    }
    // look: the slide look Content Factory starts a deck in (SHULL-CHG-0189). "studio" is
    // templates/slide/studio/, "classic" the twelve layouts in templates/slide/build.js; Matt can pick the other.
    if ('look' in t) {
      assert.ok(['studio', 'classic'].includes(t.look), `${id}: look is "studio" or "classic"`);
      assert.equal(t.type, 'Slides', `${id}: only a slide deck has a look`);
    }
    const known = new Set(['type', 'skill', 'formats', 'split', 'noKey', 'descriptor', 'pictures', 'pictureStyle', 'look']);
    for (const k of Object.keys(t)) assert.ok(known.has(k), `${id}: unknown field ${k}`);
  }
});

test('the picture styles file has the shull.picture-styles/1 shape and every style keeps text out', () => {
  assert.equal(styles.schema, 'shull.picture-styles/1');
  const ids = Object.keys(styles.styles);
  assert.deepEqual(ids.sort(), ['illustration', 'line', 'photo', 'studio']);
  for (const [id, s] of Object.entries(styles.styles)) {
    assert.match(s.name, /^[A-Z][A-Za-z ]{2,30}$/, `${id}: a short name`);
    assert.ok(typeof s.hint === 'string' && s.hint.length > 10 && s.hint.length < 120, `${id}: a one-line hint`);
    if (id === 'studio') { assert.equal(s.text, null, 'studio takes its text from image_prompts.py'); assert.equal(s.print, undefined, 'the deck look keeps its colour'); continue; }
    // Every style but studio is for a printed page that goes through a black and white copier (SHULL-CHG-0195).
    assert.equal(s.print, 'greyscale', `${id}: printed pictures are greyscale`);
    assert.match(s.text, /photocopier/, `${id}: the words ask for copier-ready pictures`);
    assert.ok(typeof s.text === 'string' && s.text.length < 600, `${id}: style text`);
    // A generated picture never carries words or numbers: anything a student reads as science is built.
    assert.match(s.text, /No text, letters, labels, numbers/, `${id}: the style keeps text, labels and numbers out`);
    assert.ok(/^[\x20-\x7e]+$/.test(s.text), `${id}: plain ASCII, so it passes through PowerShell unchanged`);
    assert.ok(!/[%"`$]/.test(s.text), `${id}: no % " \` or $ in a style`);
  }
});

test('every listed template has a gallery family, so Create can show and pick it', () => {
  const families = new Map(catalog.families.map(f => [f.id, f]));
  for (const id of Object.keys(list.templates)) {
    const family = families.get(id);
    assert.ok(family, `${id} is listed for Content Factory but app/public/previews/catalog.json has no family "${id}". Add it to scripts/build_template_previews.py and re-run it.`);
    const folder = /^templates\/([^/]+)\//.exec(family.detail ?? '')?.[1];
    assert.ok(folder && fs.existsSync(path.join(repo, 'templates', folder)),
      `${id}: its gallery family's detail does not point into a templates/ folder`);
  }
});

test('two templates of the same Type are told apart by a descriptor, so their files never share a name', () => {
  const seen = new Map();
  for (const [id, t] of Object.entries(list.templates)) {
    const k = `${t.type}|${t.split ?? 'each'}|${t.descriptor ?? ''}`;
    // The card and plain worksheet layouts are one document drawn two ways: a section gets one or the other.
    if (seen.has(k) && t.type !== 'Practice_Set') {
      assert.fail(`${id} and ${seen.get(k)} would both name files "${t.type}" with no descriptor to tell them apart`);
    }
    seen.set(k, id);
  }
});

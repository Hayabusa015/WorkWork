import {test} from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {spawnSync} from 'node:child_process';
import {curriculum, parseCurriculum, documentTypes, documentName, courseLetter, COURSE_LETTER, shortTitle, referenceTitles, referenceFolder} from './curriculum.mjs';
import {checkScope} from './agents.mjs';

const appRoot = path.dirname(fileURLToPath(import.meta.url));
const repo = path.dirname(appRoot);
const COURSES = ['chemistry', 'physics', 'geology'];
const decisions = course => fs.readFileSync(path.join(repo, 'courses', course, 'DECISIONS.md'), 'utf8');

process.env.SHULL_DATA_DIR = fs.mkdtempSync(path.join(os.tmpdir(), 'shull-design-test-'));
const {startServer} = await import('./server.mjs');

async function withServer(run) {
  const server = await startServer(0);
  try { await run(`http://127.0.0.1:${server.address().port}`); }
  finally { await new Promise(resolve => server.close(resolve)); }
}

const post = (origin, path, body) => fetch(origin + path, {
  method: 'POST',
  headers: {'content-type': 'application/json', origin},
  body: JSON.stringify(body),
});

test('every unit parses the number of sections its own decisions file declares', () => {
  for (const course of COURSES) {
    const {units} = parseCurriculum(decisions(course), course);
    assert.ok(units.length, `${course} produced no units`);
    for (const unit of units) {
      assert.equal(unit.warning, undefined,
        `${course} U${unit.unit}: ${unit.warning}`);
      assert.ok(unit.title, `${course} U${unit.unit} has no title`);
      assert.ok(unit.sections.length, `${course} U${unit.unit} has no sections`);
    }
  }
});

test('every unit heading in each course map becomes a unit, and retired codes are never offered (SHULL-CHG-0125)', () => {
  for (const course of COURSES) {
    const text = decisions(course);
    const start = text.search(/^##\s+Curriculum map/m);
    const rest = start < 0 ? text : text.slice(start + 3);
    const end = start < 0 ? -1 : rest.search(/^##\s(?!#)/m);
    const region = end < 0 ? rest : rest.slice(0, end);
    const headed = [...region.matchAll(/^(?:###\s+|\*\*)U(\d{1,2})\b/gm)].map(m => Number(m[1]));
    const parsed = parseCurriculum(text, course).units.map(u => u.unit);
    assert.deepEqual(parsed, [...new Set(headed)].sort((a, b) => a - b),
      `${course}: a unit heading in the curriculum map did not parse into a unit`);
    const offered = curriculum(text, course).units.flatMap(u => u.sections.map(s => s.code));
    const retired = [...text.matchAll(/(\d{1,2}\.\d)[^·\n]*?[—–-]\s*(?:RETIRED|FOLDED|DROPPED)\b/gi)].map(m => m[1]);
    for (const code of retired) assert.ok(!offered.includes(code), `${course} ${code} is retired but is offered`);
  }
  // The newer Chemistry heading form, with its taught count, in its own right.
  const u = parseCurriculum('## Curriculum map\n**U6 Chemical Nomenclature** (6 section codes, 4 taught) — *note*\n6.1 A · 6.2 B · 6.3 C · 6.4 D · 6.5 — RETIRED, never reused · 6.6 — RETIRED, never reused\n', 'chemistry').units[0];
  assert.equal(u.unit, 6);
  assert.deepEqual(u.sections.map(s => s.code), ['6.1', '6.2', '6.3', '6.4']);
  assert.equal(u.warning, undefined);
});

test('Chemistry parses every unit and the section counts its headings state (SHULL-CHG-0125)', () => {
  const text = decisions('chemistry');
  // Each heading states its count: "(5 sections)" or "(7 section codes, 4 taught)".
  // The taught count is what the app lists; retired and folded codes are not offered.
  const stated = [...text.matchAll(/^\*\*U(\d{1,2})\b.*?\((\d+)\s+sections?(?:\s+codes?,\s*(\d+)\s+taught)?\)/gm)]
    .map(m => [Number(m[1]), Number(m[3] ?? m[2])]);
  assert.ok(stated.length >= 15, 'the Chemistry map should state at least 15 units');
  const units = curriculum(text, 'chemistry').units;
  assert.deepEqual(units.map(u => u.unit), stated.map(([n]) => n));
  assert.deepEqual(units.map(u => u.sections.length), stated.map(([, n]) => n));
  assert.ok(units.every(u => !u.warning), 'a Chemistry unit carries a parse warning');
  const raw = parseCurriculum(text, 'chemistry').units;
  assert.deepEqual(raw.map(u => u.sections.length), stated.map(([, n]) => n));
  // The units 0125 reported missing, and the 2026-12-09 renumbering (SHULL-CHG-0172).
  for (const n of [1, 3, 6, 7, 8]) assert.ok(units.some(u => u.unit === n), `U${n} missing`);
  assert.match(units.find(u => u.unit === 7).title, /Chemical Reactions/);
  assert.match(units.find(u => u.unit === 8).title, /Mole/);
});

test('a section the picker offers is a section the agent workflow accepts', () => {
  // The picker and checkScope read the same file. If they can ever disagree, a
  // teacher picks a section and the run dies after the money is spent.
  for (const course of COURSES) {
    const text = decisions(course);
    for (const unit of curriculum(text, course).units) {
      for (const section of unit.sections) {
        assert.doesNotThrow(
          () => checkScope({course, unit: unit.unit, sections: [section.code]}, text, course),
          `${course} ${section.code} is offered but would be refused`);
      }
    }
    // And every section belongs to the unit it is listed under.
    for (const unit of curriculum(text, course).units) {
      for (const section of unit.sections) {
        assert.equal(Number(section.code.split('.')[0]), unit.unit);
      }
    }
  }
});

test('the roadmap commentary is not read as curriculum', () => {
  // Geology's U4 note says "`4.4` covers all three convergent subtypes". A block
  // quote citing a code must not add a section, or duplicate one.
  for (const course of COURSES) {
    for (const unit of curriculum(decisions(course), course).units) {
      const codes = unit.sections.map(s => s.code);
      assert.equal(new Set(codes).size, codes.length, `${course} U${unit.unit} has a duplicate code`);
    }
  }
});

test('the parsers survive a Windows checkout', () => {
  // Git checks out CRLF on Windows and the desktop app IS Windows, so every
  // parser here must give the same answer either way. It did not: documentTypes
  // matched on \n\n, which CRLF cannot contain, so a Windows install showed an
  // empty document-type list and refused every design request as an unknown
  // type. Caught by the first CI run on a Windows runner, not by this container.
  const crlf = text => text.replace(/\n/g, '\r\n');

  const naming = fs.readFileSync(path.join(repo, 'standards', 'NAMING.md'), 'utf8');
  assert.deepEqual(documentTypes(crlf(naming)), documentTypes(naming));
  assert.ok(documentTypes(crlf(naming)).length >= 10);

  for (const course of COURSES) {
    const text = decisions(course);
    assert.deepEqual(curriculum(crlf(text), course), curriculum(text, course),
      `${course} parses differently from a Windows checkout`);
  }
});

test('document types come from standards/NAMING.md, not from the app', () => {
  const naming = fs.readFileSync(path.join(repo, 'standards', 'NAMING.md'), 'utf8');
  const types = documentTypes(naming);
  for (const expected of ['Slides', 'Guided_Notes', 'Practice_Set', 'Lab', 'Activity']) {
    assert.ok(types.includes(expected), `${expected} missing from the parsed type list`);
  }
  // If NAMING.md's list changes, this parse must follow it rather than a copy here.
  assert.ok(types.length >= 10);
});

test('short titles come from the course decisions file and are never auto-shortened', () => {
  const text = `## Short titles\n\n| Code | Short title |\n|---|---|\n| U1 | 1D Motion |\n| 1.3 | Motion Graphs |\n\n## Decision log\n`;
  assert.equal(shortTitle(text, '1.3'), 'Motion Graphs');
  assert.equal(shortTitle(text, 'U01'), '1D Motion');
  assert.equal(shortTitle(text, '1.4'), undefined);
  assert.throws(() => documentName({course: 'physics', type: 'Lab', unit: 1, sections: ['1.3'], topic: 'Position-Velocity-Acceleration Graphing'}), /limit is 20/);
  assert.equal(documentName({course: 'physics', type: 'Lab', unit: 1, sections: ['1.3'], topic: shortTitle(text, '1.3')}), 'P1.3 Lab - Motion Graphs.docx');
  assert.equal(documentName({course: 'chemistry', type: 'Practice_Set', unit: 2, sections: ['2.3'], topic: 'Electron Configs', descriptor: 'Longhand', key: true}),
    'C2.3 Practice Set Key - Electron Configs Longhand.docx');
  assert.equal(documentName({course: 'physics', type: 'Lab', unit: 1, sections: ['1.3'], topic: 'Motion Graphs', descriptor: 'Motion Graphs Version 1'}),
    'P1.3 Lab - Motion Graphs Version 1.docx');
});

test('the filename follows the NAMING grammar: short, section-led, with the course letter (SHULL-CHG-0148)', () => {
  // Section-level: letter then code, no space.
  assert.equal(documentName({course: 'chemistry', type: 'Practice_Set', unit: 5, sections: ['5.3'], topic: 'Moles'}),
    'C5.3 Practice Set - Moles.docx');
  assert.equal(documentName({course: 'chemistry', type: 'Practice_Set', unit: 5, sections: ['5.3'], topic: 'Moles', key: true, extension: 'pdf'}),
    'C5.3 Practice Set Key - Moles.pdf');
  assert.equal(documentName({course: 'geology', type: 'Practice_Set', unit: 4, sections: ['4.1'], topic: 'Layers of the Earth'}),
    'G4.1 Practice Set - Layers of the Earth.docx');
  assert.equal(documentName({course: 'physics', type: 'Quiz', unit: 1, sections: ['1.4'], topic: 'Reaction Time',
                             version: 'A', key: true, extension: 'pdf'}),
    'P1.4 Quiz A Key - Reaction Time.pdf');
  assert.equal(documentName({course: 'geology', type: 'Slides', unit: 10, sections: ['10.2'], extension: 'pptx'}),
    'G10.2 Slides.pptx');
  // Unit-level: letter, space, "Unit".
  assert.equal(documentName({course: 'chemistry', type: 'Study_Guide', unit: 6, sections: ['6.1', '6.2'], unitTitle: 'Nomenclature', extension: 'pdf'}),
    'C Unit 6 Study Guide - Nomenclature.pdf');
  assert.equal(documentName({course: 'chemistry', type: 'Guided_Notes', unit: 3, sections: ['3.1', '3.2', '3.3'],
                             unitTitle: 'Atomic Structure'}),
    'C Unit 3 Guided Notes - Atomic Structure.docx');
  assert.equal(documentName({course: 'physics', type: 'Test', unit: 2, sections: ['2.1', '2.2'], unitTitle: '2D Motion', version: 'B'}),
    'P Unit 2 Test B - 2D Motion.docx');
  assert.equal(documentName({course: 'geology', type: 'Test', unit: 8, sections: ['8.1', '8.2'], unitTitle: 'Rocks: Part 1'}),
    'G Unit 8 Test - Rocks Part 1.docx');
});

test('the course letter is required, derived from the course, and matches the Python helper', () => {
  for (const [forms, letter] of [[['chemistry', 'chem', 'CHEM'], 'C'], [['physics', 'phys', 'PHYS'], 'P'], [['geology', 'geo', 'GEO'], 'G']]) {
    for (const course of forms) assert.equal(courseLetter(course), letter);
  }
  for (const bad of ['biology', '', undefined, 'C']) assert.throws(() => courseLetter(bad), /unknown course/);
  assert.throws(() => documentName({type: 'Lab', unit: 1, sections: ['1.3']}), /unknown course/);
  assert.throws(() => documentName({course: 'biology', type: 'Lab', unit: 1, sections: ['1.3']}), /unknown course/);
  const py = spawnSync('python3', ['-c', 'import json,sys; sys.path.insert(0, sys.argv[1]); from _shull_name import COURSE_LETTER; print(json.dumps(COURSE_LETTER))',
    fileURLToPath(new URL('../templates', import.meta.url))], {encoding: 'utf8'});
  if (py.error) return; // no python3 here: the Python test pins the other direction
  assert.equal(py.status, 0, py.stderr);
  assert.deepEqual(JSON.parse(py.stdout), {...COURSE_LETTER});
});

test('a whole-year Reference is named at course level: letter, no code (SHULL-CHG-0069, -0148)', () => {
  const text = `## Short titles\n\n| Code | Short title |\n|---|---|\n| U1 | Matter & Atoms |\n| REF | Polyatomic Ions |\n| REF | Multi-Charge Metals |\n| REF | Full Packet |\n\n## Decision log\n`;
  assert.deepEqual(referenceTitles(text), ['Polyatomic Ions', 'Multi-Charge Metals', 'Full Packet']);
  assert.equal(documentName({course: 'chemistry', type: 'Reference', scope: 'course', topic: 'Polyatomic Ions'}), 'C Reference - Polyatomic Ions.pdf');
  assert.equal(documentName({course: 'chemistry', type: 'Reference', scope: 'course', topic: 'Multi-Charge Metals'}), 'C Reference - Multi-Charge Metals.pdf');
  assert.equal(documentName({course: 'chemistry', type: 'Reference', scope: 'course', topic: 'Full Packet'}), 'C Reference - Full Packet.pdf');
  assert.equal(documentName({course: 'physics', type: 'Reference', scope: 'course', topic: 'Course Outline'}), 'P Reference - Course Outline.pdf');
  assert.equal(documentName({course: 'geology', type: 'Reference', scope: 'course', topic: 'Course Outline'}), 'G Reference - Course Outline.pdf');
  assert.throws(() => documentName({course: 'chemistry', type: 'Organizer', scope: 'course', topic: 'Naming'}), /Reference only/);
  assert.throws(() => documentName({course: 'chemistry', type: 'Reference', scope: 'course'}), /always has a topic/);
  assert.throws(() => documentName({course: 'chemistry', type: 'Reference', scope: 'course', topic: 'Metals with Multiple Charges'}), /limit is 20/);
});

test('the curriculum endpoint serves each course and refuses anything else', async () => {
  await withServer(async origin => {
    for (const course of COURSES) {
      const body = await (await fetch(`${origin}/api/curriculum?course=${course}`)).json();
      assert.ok(body.units.length, `${course} returned no units`);
      assert.equal(body.source, `courses/${course}/DECISIONS.md`);
      assert.ok(body.contentTypes.length);
    }
    assert.equal((await fetch(origin + '/api/curriculum?course=biology')).status, 400);
    assert.equal((await fetch(origin + '/api/curriculum')).status, 400);
  });
});

test('only types with a builder behind them are offered as buildable', async () => {
  await withServer(async origin => {
    const {contentTypes} = await (await fetch(origin + '/api/curriculum?course=geology')).json();
    const buildable = contentTypes.filter(t => t.app).map(t => t.type).sort();
    // The worksheet builder is the only one wired into this app.
    assert.deepEqual(buildable, ['Activity', 'Practice_Set']);
    // Nothing offers a key as a choice: a key is always a second file.
    assert.ok(!contentTypes.some(t => t.type === 'Key'));
    // A type this app cannot build must say where it does build.
    for (const t of contentTypes.filter(t => !t.app && t.family)) {
      assert.ok(t.command, `${t.type} is a repository build but names no command`);
    }
  });
});

test('a design request is checked against the course decisions before anything is spent', async () => {
  await withServer(async origin => {
    const base = {course: 'geology', unit: 4, sections: ['4.1'], type: 'Practice_Set'};
    const reject = async (patch, expected) => {
      const r = await post(origin, '/api/design', {...base, ...patch});
      assert.equal(r.status, 400);
      assert.match((await r.json()).error, expected);
    };

    await reject({course: 'biology'}, /Select a course/);
    await reject({type: 'Nonsense'}, /Unknown document type/);
    // A type with no builder here names the repository command instead.
    await reject({type: 'Slides'}, /cannot build Slides yet.*templates\/slide/s);
    await reject({type: 'Quiz'}, /No template builds Quiz yet/);
    // A code that is not in the decisions file, and one from another unit.
    await reject({sections: ['4.9']}, /not in the course decisions/);
    await reject({sections: ['5.1']}, /Invalid section code/);
    await reject({sections: []}, /at least one section/);
    await reject({unit: 99}, /Invalid section code|not in/);

    // A valid selection gets all the way to the credentials check, which is the
    // last gate — the scope is proven for free, before any key is required.
    const ok = await post(origin, '/api/design', base);
    assert.equal(ok.status, 400);
    assert.match((await ok.json()).error, /Connect your Anthropic key/);
  });
});

test('a midterm or final is named at exam level: Midterm or Final, then the units (SHULL-CHG-0166)', () => {
  assert.equal(documentName({course: 'chemistry', type: 'Study_Guide', scope: 'midterm', units: [1, 2, 3, 4]}), 'C Midterm Study Guide - Units 1-4.docx');
  assert.equal(documentName({course: 'chemistry', type: 'Test', scope: 'midterm', units: [1, 2, 3, 4], version: 'A'}), 'C Midterm Test A - Units 1-4.docx');
  assert.equal(documentName({course: 'chemistry', type: 'Test', scope: 'final', units: [1, 2, 3, 4, 5, 6, 7, 8], key: true}), 'C Final Test Key - Units 1-8.docx');
  assert.equal(documentName({course: 'geology', type: 'Study_Guide', scope: 'final', units: [4, 1, 2]}), 'G Final Study Guide - Units 1, 2 and 4.docx');
  assert.throws(() => documentName({course: 'physics', type: 'Lab', scope: 'final', units: [1, 2]}), /Study_Guide or Test only/);
  assert.throws(() => documentName({course: 'physics', type: 'Study_Guide', scope: 'final', units: [1, 2], version: 'A'}), /no version letter/);
  assert.throws(() => documentName({course: 'physics', type: 'Test', scope: 'midterm', units: [2]}), /two or more units/);
});

test('an exam Test takes the descriptor Written after the units, for any course, and no other (SHULL-CHG-0170)', () => {
  assert.equal(documentName({course: 'physics', type: 'Test', scope: 'midterm', units: [1, 2, 3, 4], version: 'A', descriptor: 'Written'}), 'P Midterm Test A - Units 1-4 Written.docx');
  assert.equal(documentName({course: 'physics', type: 'Test', scope: 'midterm', units: [1, 2, 3, 4], version: 'B', descriptor: 'Written'}), 'P Midterm Test B - Units 1-4 Written.docx');
  for (const [course, L] of [['chemistry', 'C'], ['physics', 'P'], ['geology', 'G']]) {
    for (const version of ['A', 'B', 'C']) {
      assert.equal(documentName({course, type: 'Test', scope: 'midterm', units: [1, 2, 3, 4], version, descriptor: 'Written'}), `${L} Midterm Test ${version} - Units 1-4 Written.docx`);
      assert.equal(documentName({course, type: 'Test', scope: 'final', units: [1, 2, 3, 4], version, key: true, descriptor: 'Written'}), `${L} Final Test ${version} Key - Units 1-4 Written.docx`);
    }
  }
  assert.equal(documentName({course: 'physics', type: 'Test', scope: 'midterm', units: [1, 2, 3, 4], version: 'A'}), 'P Midterm Test A - Units 1-4.docx');
  assert.equal(documentName({course: 'physics', type: 'Test', scope: 'midterm', units: [1, 2, 4], version: 'A', descriptor: 'Written'}), 'P Midterm Test A - Units 1, 2 and 4 Written.docx');
  for (const descriptor of ['Longhand', 'written', 'Problems']) {
    assert.throws(() => documentName({course: 'physics', type: 'Test', scope: 'midterm', units: [1, 2], descriptor}), /no descriptor except/);
  }
  assert.throws(() => documentName({course: 'physics', type: 'Study_Guide', scope: 'midterm', units: [1, 2], descriptor: 'Written'}), /for Test only/);
});

test('Reference folder table: the types a course files in [Course]/Reference whatever their scope (SHULL-CHG-0194)', () => {
  const chem = fs.readFileSync(new URL('../courses/chemistry/DECISIONS.md', import.meta.url), 'utf8');
  assert.deepEqual(referenceFolder(chem), [{type: 'Reference', descriptor: null}, {type: 'Organizer', descriptor: 'Flowchart'}]);
  for (const c of ['physics', 'geology']) {
    assert.deepEqual(referenceFolder(fs.readFileSync(new URL(`../courses/${c}/DECISIONS.md`, import.meta.url), 'utf8')), []);
  }
  assert.deepEqual(referenceFolder('## Reference folder\n\n| Type | Descriptor |\n|---|---|\n| Reference | any |\n'), [{type: 'Reference', descriptor: null}]);
  assert.deepEqual(referenceFolder('## Other\n| Reference | any |\n'), []);
});

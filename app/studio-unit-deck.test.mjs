// The Studio builder makes one section's deck or a whole unit's (SHULL-CHG-0191). These checks run the
// builder itself, so they need templates/slide/node_modules (scripts/setup-environment.sh); without it
// they are skipped.
import {test} from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';

const repo = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const builder = path.join(repo, 'templates', 'slide', 'studio', 'build_studio.js');
const ready = fs.existsSync(path.join(repo, 'templates', 'slide', 'node_modules', 'pptxgenjs'));
const opts = {skip: ready ? false : 'templates/slide/node_modules is not installed'};

const content = (title) => ({layout: 'content', title, blocks: [{label: 'Idea', body: 'One short line.'}], takeaway: 'One takeaway.'});
const unitSpec = (slides, extra = {}) => ({look: 'studio', course: 'chemistry', unit: 7, sections: ['7.1', '7.2'], slides, ...extra});
function build(spec) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'studio-unit-'));
  const file = path.join(dir, 'spec.json');
  fs.writeFileSync(file, JSON.stringify(spec));
  const r = spawnSync(process.execPath, [builder, file, path.join(dir, 'out.pptx')], {encoding: 'utf8'});
  return {ok: r.status === 0, out: `${r.stdout}${r.stderr}`, dir};
}

test('a whole-unit deck builds: a unit opener, then each listed section\'s opener in order', opts, () => {
  const r = build(unitSpec([
    {layout: 'opener'},
    {layout: 'opener', section: '7.1'}, content('Reactants and Products'),
    {layout: 'opener', section: '7.2'}, content('Conservation of Mass'),
  ]));
  assert.ok(r.ok, r.out);
  assert.ok(fs.existsSync(path.join(r.dir, 'out.pptx')));
});

test('a whole-unit deck refuses a missing, unlisted, repeated or out-of-order section opener', opts, () => {
  assert.match(build(unitSpec([{layout: 'opener', section: '7.1'}, content('Reactants and Products')])).out, /no opener slide for 7\.2/);
  assert.match(build(unitSpec([{layout: 'opener', section: '7.1'}, {layout: 'opener', section: '7.3'}, {layout: 'opener', section: '7.2'}])).out, /names section 7\.3, which "sections" does not list/);
  assert.match(build(unitSpec([{layout: 'opener', section: '7.1'}, {layout: 'opener', section: '7.1'}, {layout: 'opener', section: '7.2'}])).out, /section 7\.1 already has an opener/);
  assert.match(build(unitSpec([{layout: 'opener', section: '7.2'}, {layout: 'opener', section: '7.1'}])).out, /Put them in the same order/);
  assert.match(build(unitSpec([{layout: 'opener', section: '7.1'}, {layout: 'opener'}, {layout: 'opener', section: '7.2'}])).out, /a unit opener .* comes before the first section's opener/);
  assert.match(build(unitSpec([{layout: 'opener', section: '7.1'}, {...content('Reactants and Products'), section: '7.2'}, {layout: 'opener', section: '7.2'}])).out, /only an opener names a section/);
});

test('a spec names one section or a unit\'s sections, never both, and only live codes of its unit', opts, () => {
  assert.match(build(unitSpec([{layout: 'opener', section: '7.1'}], {section: '7.1'})).out, /not both/);
  assert.match(build(unitSpec([{layout: 'opener', section: '7.1'}, {layout: 'opener', section: '6.1'}], {sections: ['7.1', '6.1']})).out, /unit 7 disagrees with section 6\.1/);
  assert.match(build(unitSpec([{layout: 'opener', section: '7.1'}], {sections: ['7.1', '7.1']})).out, /lists a code twice/);
});

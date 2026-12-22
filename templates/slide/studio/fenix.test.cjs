// Run after the normal Studio setup. Inspect the exported PowerPoint, not just the spec.
const { test } = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { tmpdir } = require("node:os");
const { execFileSync } = require("node:child_process");
const JSZip = require("../node_modules/jszip");
const art = path.join(__dirname, "assets", "fenix");
const opener = { layout: "opener" };

async function render(t, options) {
  const dir = fs.mkdtempSync(path.join(tmpdir(), "fenix-test-"));
  t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
  const spec = path.join(dir, "test.json"), out = path.join(dir, "test.pptx");
  fs.writeFileSync(spec, JSON.stringify({ look: "studio", periodicTable: false, ...options }));
  const log = execFileSync(process.execPath, [path.join(__dirname, "build_studio.js"), spec, out, "--pictures", art], { encoding: "utf8" });
  const zip = await JSZip.loadAsync(fs.readFileSync(out));
  const slides = await Promise.all(options.slides.map((_, i) => zip.file("ppt/slides/slide" + (i+1) + ".xml").async("string")));
  const images = await Promise.all(zip.file(/^ppt\/media\/[^/]+$/).map(f => f.async("nodebuffer")));
  return { log, images, slides };
}

for (const [course, unit, code] of [["chemistry", 0, "0.1"], ["physics", 5, "5.1"], ["geology", 3, "3.2"]]) {
  test(course + " defaults to course art only on openers", async t => {
    const { slides, images } = await render(t, { course, unit, sections: [code],
      slides: [opener, { ...opener, section: code }, { layout: "content", title: "Review" }] });
    const expected = fs.readFileSync(path.join(art, course + ".jpg"));
    assert.ok(images.length && images.every(img => img.equals(expected)));
    for (const slide of slides.slice(0,2)) {
      assert.match(slide, /<p:bg>.*?<a:blipFill/);
      assert.match(slide, /SHULL SCIENCE/);
    }
    assert.doesNotMatch(slides[2], /<a:blipFill/);
  });
}
const section = {course:"chemistry", unit:0, section:"0.1"};
test("deck and slide opt-outs retain plain openers", async t => {
  for (const opts of [{fenix:false, slides:[opener]}, {slides:[{...opener,fenix:false}]}]) {
    assert.equal((await render(t, {...section, ...opts})).images.length, 0);
  }
});
test("explicit pictures, slide and shared backgrounds win", async t => {
  const file = { file:"physics.jpg" };
  for (const opts of [{background:file, slides:[opener]}, {slides:[{...opener,background:file}]},
    {slides:[{...opener,picture:file}]}]) {
    const {images} = await render(t,{...section, ...opts});
    assert.equal(images.length,1);
    assert.ok(images[0].equals(fs.readFileSync(path.join(art,file.file))));
  }
});
test("a missing requested file stays in the report and gets no substitute", async t => {
  const {log,images} = await render(t, {...section, slides:[{...opener,background:{file:"absent.jpg"}}]});
  assert.match(log,/slide 1 background: absent.jpg/);
  assert.equal(images.length,0);
});

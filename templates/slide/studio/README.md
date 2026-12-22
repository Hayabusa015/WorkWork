# Studio deck look

**Authority:** `governance/proposals/SHULL-CHG-0186-studio-deck-look.md`. Taken from Matt's
Chemistry Units 04-05 Bonding and Molecular Structure deck, with his two changes: short
noun-phrase titles and a slide number on every slide.

A second look beside the twelve-layout template in `../build.js`, chosen per deck. The twelve
layouts are unchanged.

## Who makes what

Matt, 2026-12-13: Claude gets the information and sets up the slides; ChatGPT or Codex makes
the visual layer, a picture and a background for each slide, fitted to its topic. In practice:

| Layer | Made by |
| --- | --- |
| Content, titles, layout, tables, labels, click builds | Claude, in the spec |
| Science a student reads: electron counts, ion labels, numbers | Built by this builder, never generated |
| Topic pictures and slide backgrounds | ChatGPT or Codex, from the spec's `subject` lines |

In Content Factory the Studio look is where every slide deck starts (`"look": "studio"` on `slide`
in `templates/content-factory.json`, SHULL-CHG-0189); Matt can pick **Classic** for a deck to get the
twelve layouts instead. The template gallery shows this look, from the Chemistry 4.2 sample.

## Build

```bash
node templates/slide/studio/build_studio.js templates/slide/studio/decks/<spec>.json [out.pptx] [--pictures <dir>]
python3 scripts/image_prompts.py templates/slide/studio/decks/<spec>.json [--pictures <dir>]
```

## One section or a whole unit (SHULL-CHG-0191)

A spec is one section's deck (`"section": "4.2"`) or a whole unit's (`"sections": ["7.1", "7.2",
"7.3", "7.4"]`), never both. Matt makes his decks a unit at a time, so in Content Factory a slide
deck covers every section picked (`"split": "combined"` on `slide` in `content-factory.json`).

In a whole-unit deck:

- **Every listed section has one opener**, `{ "layout": "opener", "section": "7.2" }`, in the
  order `"sections"` lists them. Each opener shows that section's code and short title.
- **The slides after an opener belong to that section**: their footer reads `CHEMISTRY 7.2`. No
  other slide names a section.
- **The deck may start with a unit opener**, an opener with no `"section"`: `UNIT 07` and the
  unit title from `DECISIONS.md`. Slides before the first section opener are the unit's own, with
  `CHEMISTRY UNIT 7` in the footer.
- The file is named for the unit (`<letter> Unit <n> Slides - <unit short title>.pptx`, the
  unit's row in the Short titles table, else its title), and
  `image_prompts.py` works the same way on it.
- If any section needs worked examples or must-write blocks (see "Not yet"), the whole deck is
  built in the classic layouts, which take a whole-unit spec the same way (`"sections"`, and
  `"section"` on the slide that starts each one: `templates/slide/build_deck.js`), and the job's
  report says why.

Course, unit and section titles are read from the course `DECISIONS.md` by `app/curriculum.mjs`,
the parser the app's section picker uses; a retired, folded or dropped code is refused. The
opener uses the section's short title where the Short titles table has one. Works for all three
courses; the periodic-table button is Chemistry only (`"periodicTable": false` turns it off).

Pictures are read from `--pictures`, else the spec's `"pictures"` folder, else
`decks/pictures/<spec name>/`. The build lists every missing file, and `image_prompts.py` prints
the shared style paragraph and one ChatGPT prompt per missing file. Drop the files in and build
again. Needs pptxgenjs (`scripts/setup-environment.sh`) and Python 3 for the click builds.

## FENIX opener backgrounds

Studio uses a bundled course background for unit and section openers with no art specified.
Set `"fenix": false` on a deck or an individual opener to keep the previous plain fallback.
The deck opt-out applies to all openers. Any requested picture, slide background or shared
background keeps its normal priority and missing-file behavior. No extra image prompt is queued.
Long titles or subtitles that need the wider text area, and installations missing the local
asset, retain the plain layout. Content, tables, figures and the periodic table are unchanged.

Recommended references for new topic art. Keep the subject on the right, the left side quiet,
and the footer dark. Use a topic-specific picture when it explains the concept better.
These illustrations are decorative. Keep labels, measurements and scientific diagrams editable.

| Chemistry | Physics | Geology |
| --- | --- | --- |
| ![Flask](assets/fenix/chemistry.jpg) | ![Newton's cradle](assets/fenix/physics.jpg) | ![Crystal cluster](assets/fenix/geology.jpg) |

After setup, run `node --test templates/slide/studio/fenix.test.cjs` to check the actual PowerPoint output.

## Pictures are optional

A deck is teachable before any picture exists, so nothing waits on ChatGPT:

- **Missing picture:** no frame and no placeholder text are drawn; the text takes the width.
- **Missing background:** the deck's shared `"background"` (a spec-level `{ "file", "subject" }`),
  else the plain dark ground.
- **Figure slides** always keep the plain ground, because their click build hides the moving
  electron under a ground-coloured disc.

## Pictures by Codex, from Content Factory (SHULL-CHG-0188)

Matt can pick **Pictures: Codex makes them** for a deck in Content Factory. Then, and only then:

1. **Claude builds the deck first, with no pictures**, keeps the spec in the job folder's
   `pictures/` folder, and writes the list of missing files with
   `python3 scripts/image_prompts.py <spec> --pictures <job>/pictures/made --json`. Claude does not
   make, draw or download a picture, and does not run Codex.
2. **Content Factory runs Codex** (`codex exec`), one picture at a time, signed in with Matt's
   ChatGPT plan: never an API key, and it stops before the first picture if Codex is signed in any
   other way. It makes at most the number of pictures Matt set in Content Factory, and it never
   retries a picture by itself. Each prompt is the file's `subject` and this look, from
   `image_prompts.py --json`.
3. **An Auditor checks them**, never the session that built the deck: each picture with a
   `"check"` line against that line and the slide's science, and every picture for text, letters,
   numbers, logos or people, which are never allowed. A picture that fails is moved to
   `pictures/rejected/` with its reason. No picture is edited.
4. **Claude places the ones that passed** and builds the deck again. A slide whose picture was not
   made or was rejected keeps the plain dark ground, as above.

The manual loop (Matt makes them in ChatGPT and saves them) is unchanged. Anything a student reads
as science is still built, never generated.

## Every slide

Breadcrumb `SHULL <COURSE> / <unit> / <UNIT TITLE>` at top left; on Chemistry decks a periodic
table thumbnail at top right that jumps to a hidden full-size table with a Back button; an
orange-ruled takeaway bar; footer `SHULL SCIENCE` and `<COURSE> <section>` (the slide's own section in a whole-unit deck); a numbered chip in the
course colour. Over a picture or background the footer turns white and the chip gets a dark edge,
so neither disappears into a glow (SHULL-CHG-0187). Unit and section titles come from the course `DECISIONS.md`; a spec never types them.

## Layouts

| `layout` | Fields | Notes |
| --- | --- | --- |
| `opener` | `subtitle`, `picture` (square works best), `section` (whole-unit decks) | Section code and section title from `DECISIONS.md`; with no `section` in a whole-unit deck, the unit opener |
| `content` | `title`, `subtitle`, `blocks` (1 to 3), `picture` (+ `caption`), `background`, `takeaway` | |
| `figure` | `title`, `subtitle`, `figure`, `blocks`, `takeaway` | Built figure; plain ground |
| `table` | `title`, `subtitle`, `table` (header row first), `colW`, `text`, `picture`, `background`, `takeaway` | |

A block is `{ "label", "body", "color": "primary" | "secondary" | "text", "reveal": 2 }`;
`reveal: N` makes it appear on click N. Text takes `^{}` superscripts and `_{}` subscripts.

**Figure `bohr-transfer`:** `{ "type": "bohr-transfer", "from": { "symbol", "name", "shells" },
"to": { ... } }`. The metal's outer electrons move to the nonmetal on click 1; the ion labels
(computed, never typed) appear on click 2. The build refuses a transfer that does not leave the
nonmetal with 8 outer electrons.

A picture or background is `{ "file", "subject" }`; a picture may add `"caption"`, `"shape":
"square"` and `"check"` (what to verify before class, printed with its prompt).

## Rules the builder enforces

- **Titles are short noun phrases**: no question mark, six words at most. The question goes in
  the subtitle.
- **Caps**: 3 blocks a slide, 110 characters a block, 95 a takeaway, 120 a subtitle, and a title
  that fits on one line. A table fits about 5 one-line data rows, or 4 with a line of text under
  it; rows grow with wrapped cells. Blocks stack by their wrapped height, measured at the
  width they have beside a picture, and the build refuses a slide whose blocks, or table and
  text, would run into the takeaway; an opener title over two lines; and a table too wide to sit
  beside its picture. Over a cap, split the slide; type never shrinks.
- **16 pt floor** for read text. Below it only navigation: breadcrumb 11, footer 9, thumbnail
  label 8.
- Every slide with a generated picture or background carries "Generated imagery is
  illustrative." in its notes.
- A figure slide's blocks are typed in the spec; check that they name the figure's two atoms.

## Not yet

The Studio look has no worked-example or must-write layouts. A Content Factory deck whose section
needs worked examples with their solution slides, or must-write blocks for its guided notes, is
built in the classic twelve layouts instead, and the job's report says why (SHULL-CHG-0189).

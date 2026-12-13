# scripts — enforcement

| Script | Fails the build when |
|---|---|
| `validate_layers.py` | A course fact (unit title, section code, calendar date, grading percentage) appears in a skill |
| `validate_codes.py` | A `U#/S#.#` code appears anywhere without existing in the matching `courses/*/DECISIONS.md` |
| `validate_tokens.py` | A raw hex value is typed outside `tokens.json` |
| `validate_agents.py` | An agent's `tools:` grant does not match the authority matrix in `governance/GOVERNANCE.md` |
| `validate_schemas.py` | `task-report.schema.json` or `change-proposal.schema.json` accepts something it should reject (or rejects something valid) |
| `validate_references.py` | Any file points at a repository path that does not exist |
| `validate_notes.py` | A guided-notes spec asks a question instead of stating recall content (SHULL-CHG-0023) |
| `validate_profiles.py` | A worksheet course profile doesn't actually refuse what it claims to refuse |
| `validate_change_ids.py` | Two `governance/proposals/` records share a Change ID, beyond the allow-listed duplicates kept under SHULL-CHG-0078 option 1 |
| `audit_fonts.py` | A rendered PDF uses any face but the brand face |
| `audit_print_ink.py` | — read-only; measures marked/heavy ink coverage on a print document |
| `audit_slide_geometry.py` | A built deck has colliding or clipped text, type below the 16pt floor, or a contrast failure |
| `audit_worksheet.py` | — read-only; measures pages-per-section and print ink on a built worksheet |
| `qa_check.py` | Any mechanical QA gate check fails on a deliverable: fonts, ink, page count, slide geometry, the job's file names, section codes. One table; `--pages` also renders every page for the visual pass (SHULL-CHG-0178) |
| `find_session_files.py` | — read-only; lists documents created this session, for `reconcile-session-files` |
| `publish_standards.py` | — publishes `standards/` and `brand/` to Drive `_Brand/Standards/`, one direction only |
| `desk_export.py` | — read-only; exports `governance/proposals/*.md` as a JSON batch for the Secretary's Desk dashboard's `proposals` collection. The records are authoritative; this only reads them. |
| `audit_binding.py` | A printed page has content ink in the hole zone, a hole guide missing or on the wrong edge for the page's parity, or a guide drawn with a fill or a stroke darker than the `ruleHairline` token (SHULL-CHG-0103) |
| `test_key_solution.py` | — run by hand; checks for the key-image scenes in `key_solution.py` (SHULL-CHG-0071) |
| `desktop_queue.py` | — read-only; lists the committed desktop implementation requests (approved records carrying the desktop marker) for the next Claude session |
| `record_desktop_decision.py` | — records the owner's reviewed desktop decision on the exact proposal blob (SHULL-CHG-0124 states the recorder) |
| `repository_desk.py` | — reads WorkWork from a fetched ref; run as a child of the loopback desktop server, not on its own |
| `branch_ledger.py` | — read-only; exports every remote branch (merged into `origin/main` or not), every Change ID carried by more than one record, and each validator's result, as one JSON document for the WorkWork Ledger dashboard. Notes on what a branch holds live in `config/branch-ledger-notes.json`. Git is authoritative; this only reads it. |

| Generator | Writes | From |
|---|---|---|
| `measure_tokens.py` | Contrast and grayscale measurements, written back into `brand/tokens.json` | `brand/tokens.json` itself |
| `build_app_css.py` | `app/public/tokens.generated.css`, `app/public/icon.svg` | `brand/tokens.json` |
| `build_template_previews.py` | `app/public/previews/` — a page image per document template, plus `catalog.json` | each template's own builder |
| `build_diagram_molecule.py` | A branded structure figure (`--out` path) with formula and molar mass; optional explicit H (`--explicit-h`), every C labelled (`--label-carbons`), structure only (`--no-caption`) | a SMILES string, via RDKit; colours from `brand/tokens.json` |
| `build_diagram_nuclear_notation.py` | The carbon-14 nuclear-symbol / hyphen-notation figure for CHEM U01 S1.4 | `brand/tokens.json` |
| `build_lab_css.py` | `templates/lab/shull-lab-tokens.css` | `brand/tokens.json` |
| `build_slide_tokens.py` | `templates/slide/tokens.generated.js` | `brand/tokens.json` |
| `repack_pptx.py` | Recompresses a `.pptx` — pptxgenjs writes its zip almost uncompressed | the `.pptx` itself |
| `image_prompts.py` | Lists every unfilled image slot in a deck spec, with a prompt for each | a deck spec |
| `key_solution.py` | One question's worked solution in the key-handwriting face (SHULL-CHG-0043 Stage 2) | a solution spec; used by key builders, never run on its own |
| `build_app_icon.py` | `build/icon.ico` — the Windows app and installer icon | `build/icon-source.png` |
| `add_click_builds.py` | A `.pptx` with native click-by-click orbital-diagram builds (a `p:timing` tree); `--preview K` writes a static copy after K clicks, `--static` the print and handout variant | a deck `.pptx` and its companion `deck.builds.json` spec |
| `add_slide_builds.py` | Click-to-reveal builds (a 0.3 s fade, the only effect) in a deck written by `templates/slide/build_deck.js` | the deck `.pptx`, its spec in `templates/slide/decks/`, and the `PH_MAP.json` that `build_deck.js` writes |
| `add_named_click_builds.py` | Click-by-click entrance builds, rewriting the `.pptx` in place and repacking: every object named `c<N>_…` fades in on click N, and anything else is always visible | a deck `.pptx` and an optional `builds.json` for placeholder builds |
| `build_diagram_phys_u03.py` | Every science figure for the PHYS U03 (Forces and Motion) section decks, in `templates/slide/assets/phys_u03/` | the `VALUES` defined in the script, so deck, figure and key share one number; colours from `brand/tokens.json` |
| `build_diagram_trends.py` | The CHEM U03 periodic-trend arrows figure (S3.6), and the drawing primitives that `build_diagram_u03_slides.py` imports | `brand/tokens.json` |
| `build_diagram_u03_slides.py` | The figures for the CHEM U03 periodic-trends deck (3.3 radius, 3.4 IE and EN, 3.6 why) | data in the script (NIST first IE, radii, successive IE), primitives from `build_diagram_trends.py` |
| `build_diagram_u02_s02.1_bohr_figures.py` | The hand-built figures for CHEM U02 S2.1 The Bohr Model; no energy value is printed | `brand/tokens.json`; level spacing computed from 1/n² |
| `build_diagram_u02_s02.2_orbitals.py` | The five science figures for CHEM U02 S2.2 (Energy Levels, Sublevels & Orbitals) | numbers checked in the script; `brand/tokens.json` |
| `build_diagram_u02_s02.3_configurations.py` | The hand-built figures for CHEM U02 S2.3 Electron Configurations, and a checker that tests every configuration against Aufbau, Hund and Pauli before drawing | the configurations declared once in the script, which must match the deck spec verbatim |
| `build_diagram_u02_s02.4_stability_valence_ions.py` | The seven hand-built figures for CHEM U02 S2.4 (Electron Stability & Valence Electrons); stops and writes nothing if a configuration does not sum to Z minus the charge | data declared in the script; `brand/tokens.json` |
| `build_diagram_u02_s02.5_spectra.py` | The S2.5 "Atomic & Electron Spectra" figures for CHEM U02, to `templates/slide/assets/chem_u02_s2.5_*.png` | wavelengths computed from the Rydberg relation, never typed; `brand/tokens.json` |

All of these write build artifacts. Never hand-edit one; re-run the script. `build_app_css.py --check`
fails when the generated theme has drifted from the tokens, and is the reason
`validate_tokens.py` can keep the app under the same one-hex rule as the print templates.
`build_template_previews.py` needs the full build toolchain (python-docx, WeasyPrint, pptxgenjs,
LibreOffice, poppler); a family whose tools are missing is reported and skipped rather than
failing the run.

`legacy/` is excluded from every validator.

These three checks would have caught, respectively: the Chemistry skill that was ordered trimmed
and never was; the Geology numbering offset, before a packet printed with the wrong footer; and
every palette conflict in the system, all of which came from the same hex being typed into two
files by hand.

`_shullos.py` is the shared helper every validator above imports (repo-root resolution, the
never-scan list for `legacy/`, `docs/`, `governance/`). Not run on its own.

`hook-drive-guard.sh` is the PreToolUse hook gating Drive trash operations behind logged, explicit
approval — Drive has no permanent delete, only trash, so trash is the destructive operation this
guards. `hook-validate.sh` is the Stop hook that runs every validator above before a session ends;
that is where drift actually gets caught. `setup-environment.sh` is the SessionStart hook that
builds the environment (fonts, Python toolchain) — idempotent, safe to re-run. All three are wired
in `.claude/settings.json`. Hooks start Python through `run-python.sh`, which uses whichever of
`python3`, `python` or `py -3` really runs Python 3: Windows has no `python3` but a Microsoft Store
stand-in that fails, so a hook calling `python3` failed at every start on Matt's PC.

`.github/workflows/validate.yml` runs the same validators and `--check` generators, plus `npm test`,
on every push and pull request. The Stop hook reports and never blocks; the workflow is what puts a
red mark on a commit. A validator added to one list is added to the other.

`build_handwriting_font.py` rebuilds ShullHand (`brand/fonts/ShullHand.ttf` and its alternates map) from the
committed scan in `brand/fonts/source/` (SHULL-CHG-0044). Routine regeneration; the command is in
`brand/fonts/README.md`.

`build_handwriting_sheet.py` writes the printable handwriting-capture sheet (PDF) and its layout manifest
(JSON), used to turn Matt's own handwriting into a key font. A tool, not a validator.

`key_ink.py` is a drawing helper for handwritten-look teacher keys (SHULL-CHG-0043): pencil and pen
text, stacked fractions, boxes, arrows, strike-throughs, and a pencil-grain sketch layer. Colours come
from the `keyInk` tokens; it is used by key builders, never run on its own.

`science_tools.py` is a shared helper (not a validator or generator): optional access to RDKit,
mendeleev and pint, plus brand tokens and fonts. mendeleev is a cross-check only; its values
are never a source for a student page.

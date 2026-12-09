# SHULL-CHG-0070 — Physics notation: write net force as ∑F, not Fnet

> **No conflict with a LOCKED rule.** No existing rule in `courses/physics/DECISIONS.md`, a standard
> or a Physics spec fixes net-force notation (see section 3). This adds a rule. It does not replace one.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0070 |
| **Date** | 2026-11-11 |
| **Source** | User. Matt, in conversation, 2026-11-11, about the Physics U3 guided notes, verbatim: "Also in front of forces. Can we use the sum of symbol, I want to emphasize its the sum of". He attached an image of "∑F = ma". |
| **Current Rule** | None. `courses/physics/DECISIONS.md` has no notation rule for net force. The nearest rules are "Physics-specific build rules — CONFIRMED as discipline standards", **Vectors** (lines 105-106): "Any vector quantity gets a direction, always. Magnitude alone is an incomplete answer for displacement, velocity, acceleration, force, momentum, and field strength." and **Free-body diagrams** (lines 108-110). Neither names a symbol. In practice, built material uses `Fnet` (section 3). |
| **Proposed Rule** | See section 2. |
| **Supersedes** | No written rule. It replaces the unwritten `Fnet` convention used in the U3 deck, the U3 guided-notes specs and the U4.1 practice spec (section 3). |
| **Reason** | Matt wants the symbol itself to show that net force is the sum of all forces on the object. `Fnet` names the result. `∑F` shows the operation. This holds across every Physics unit that uses Newton's 2nd law, so it is a course convention, not a one-off. It affects Physics only, so under CLAUDE.md §2 it belongs in `courses/physics/DECISIONS.md`, not in a standard. |
| **Affected Agents** | Designer (builds notes, slides, practice). Auditor (could check for stray `Fnet` on Physics pages). |
| **Affected Skills** | Physics notes, practice and slide build skills, wherever they type the equation. No skill is known to state `Fnet` as a rule (not exhaustively checked). |
| **Affected Courses** | Physics only (Path A content, recorded as a proposal because the decisions file is only changed against an approval). |
| **Risk** | Low for the rule itself. Medium knock-on: the U3 deck and the U3 notes specs print `Fnet` throughout (section 4). |
| **Recommendation** | Approve. Matt asked for it directly, and it fits the Vectors rule already in force. Answer the questions in section 5 when approving. |
| **Decision** | Approved by the user in chat, 2026-11-11: "yes", answering "Make ∑F the standing Physics notation? Should your slides switch to ∑F too?" Approves the notation rule and switching the U3 deck to ∑F. Recorded by the main session (§4.1). |
| **Status** | **APPROVED** |
| **Implemented By** | Partly: `f716dcf` (2026-11-11, rule paragraph and log entry) and `9ddac40` (2026-11-11, U3 guided notes use sum-of-forces). The U3 deck switch has no commit. Earlier note, kept (the SHA is `f716dcf`): Rule: `courses/physics/DECISIONS.md` ("Net force notation", after **Vectors**, plus a dated decision-log entry) and `change-log/CHANGELOG.md`, edited by the Secretary on 2026-11-11, to be committed by the main session with this Change ID in the message. **SHA of that commit: pending, add it here.** The approved switch of the U3 deck from `Fnet` to `∑F` is **not** done (section 7). |
| **Verified** | **2026-12-07, Secretary (closing pass). Status stays APPROVED: the approved U3 deck switch is not done.** Present on disk: `courses/physics/DECISIONS.md` has the "Net force notation" paragraph after Vectors (line 107) and the dated decision-log entry (line 439 refers to it). **Remaining:** Matt approved switching the U3 deck from `Fnet` to `∑F` (Decision field, question 2). `Fnet` is still in the U3 slide material in the repo: `templates/slide/decks/phys_u03_all.json` (25 occurrences), `phys_u03_specs.py` (23), `phys_u03_s03.2.json` through `phys_u03_s03.6.json`, and `templates/worksheet/specs/phys_u03_slide_solutions.json` and `.py`. When the deck is switched, the guided-notes line "∑F means net force (the slides write Fnet)" in `templates/notes/specs/make_phys_u03_s03.1-s03.6_notes.py` goes stale and is removed in the same pass (§7 F1). This is a classroom deliverable, so it routes through the Overseer. Earlier note, kept: **Partially.** (1) The rule text in `DECISIONS.md` matches section 2 verbatim. (2) Font coverage, checked with fontTools in the implementing session and reported to the Secretary (not re-run by the Secretary, which has no shell): U+2211 is present in Archivo and in `brand/fonts/PatrickHand-Regular.ttf`, and absent from `brand/fonts/ShullHand.ttf`; U+03A3 is absent from Archivo. So ∑ sets in Archivo on a student page, and on a key it falls back per glyph from ShullHand to Patrick Hand under SHULL-CHG-0044, which `audit_fonts.py --key` admits. (3) Question 3 answered in practice by the built U3 notes (section 7). Outstanding: the commit SHA, and the U3 deck switch. |

---

## 1. Matt's request (verbatim)

> "Also in front of forces. Can we use the sum of symbol, I want to emphasize its the sum of"

Attached image: "∑F = ma". 2026-11-11, about the Physics U3 guided notes.

## 2. Proposed Rule (verbatim, not adopted)

A new paragraph in `courses/physics/DECISIONS.md`, "Physics-specific build rules — CONFIRMED as
discipline standards", placed directly after **Vectors** (after line 106):

> **Net force notation.** Net force is written **∑F**, never `Fnet`. Newton's 2nd law is
> **∑F = ma**. Components are **∑Fx** and **∑Fy**, with x and y as subscripts. Equilibrium is
> ∑F = 0, or ∑Fx = 0 and ∑Fy = 0. Typeset the symbol as **U+2211 N-ARY SUMMATION (∑)**, which
> Archivo carries. Do not use U+03A3 GREEK CAPITAL LETTER SIGMA (Σ), which Archivo lacks and which
> would fall back to another face. (SHULL-CHG-0070)

Plus a dated decision-log entry at the top of the Physics decision log (CHANGE_CONTROL §5), citing
this ID.

## 3. Existing notation: what was checked

| Source | What it says | Rule or usage |
|---|---|---|
| `courses/physics/DECISIONS.md` | No "Fnet", "∑F" or "ΣF". "net force" appears only at line 36 (U3 section title), line 121 (misconception list) and line 266 (a 1.3 lab log entry). | No rule |
| Physics U1 specs: `templates/notes/specs/phys_u01_s01.1-s01.4.json`, `templates/worksheet/specs/phys_u01_s01.1-s01.4.json`, `phys_u01_s01.1_extended.json`, `phys_u01_s01.2_10q.json` | No occurrence of Fnet or net force. | No rule |
| Physics U2 specs | **None exist** in `templates/`. | Nothing to check |
| `templates/practice/specs/physics.json` (4.1 Work and Power) | Line 21 `"plain": "Fnet = m a"`. Line 90 answer: "Fnet = +8.0 N; a = Fnet/m". | Usage only |
| `templates/notes/specs/make_phys_u03_s03.1-s03.6_notes.py`, `phys_u03_s03.1-s03.6_notes_student.json`, `phys_u03_s03.1-s03.6_notes_key.json` | `Fnet` throughout, including `Fnet = ma`, `a = Fnet / m`, `Fnet,x`, `Fnet,y`, `Fnet = √(Fx² + Fy²)`. | Usage only |
| `standards/`, `brand/` | No net-force notation. | No rule |
| `docs/LEGACY_SKILL_AND_DESIGN_AUDIT.md` line 480 | "a moving object must have net force" (misconception list, LOCKED). Wording, not notation. Unaffected. | Not notation |

## 4. Knock-on effects (listed here, not part of this change)

| Item | Note |
|---|---|
| **U3 deck** ("SHULL Physics Unit 03 - Forces and Motion.pptx") prints `Fnet` throughout | **Open question for Matt** (question 2). Not edited by this change. |
| U3 guided-notes specs (the three files in section 3) | Being built now. They would need `Fnet` changed to `∑F` and `Fnet,x`/`Fnet,y` to `∑Fx`/`∑Fy`. The magnitude line `Fnet = √(Fx² + Fy²)` would become `∑F = √((∑Fx)² + (∑Fy)²)` or similar. The exact form is Matt's call (question 3). Not edited by this change. |
| `templates/practice/specs/physics.json` (4.1) | Uses `Fnet = m a`. Not edited by this change. |
| Answer keys in ShullHand | `brand/fonts/README.md` line 43: ShullHand v0.2 has "No sigma". Keys fall back per glyph to Patrick Hand (SHULL-CHG-0044). **Not verified** whether Patrick Hand carries U+2211. If it does not, ∑ on a key would fall back again or show a missing-glyph box. Check before building a key with ∑. |
| Archivo coverage of U+2211, and its absence of U+03A3 | Stated in the request. **Not verified** by this session, which has no shell to inspect `brand/fonts/Archivo*.ttf`. Verify during implementation (`Verified:` field). |
| Already-built Physics material in Drive | Stays as built under the no-retrofit policy unless Matt says otherwise. |

## 5. Questions for Matt

1. Approve the rule in section 2, ∑F in place of Fnet for all Physics material?
2. Should the current U3 deck be updated from `Fnet` to `∑F`, or left as built?
3. For the magnitude of a 2-D net force, which form: `∑F = √((∑Fx)² + (∑Fy)²)`, or a simpler
   `|∑F| = √(Fx² + Fy²)` with Fx, Fy understood as the summed components?

## 6. What this does not do

- It does not edit `courses/physics/DECISIONS.md`.
- It does not edit the U3 deck, the U3 notes specs or the 4.1 practice spec.
- It does not change any font file.

(Section 6 describes the record as proposed. Implementation is in the `Implemented By` field.)

## 7. Implementation notes and follow-ups (recorded, not acted on)

Applied 2026-11-11 against the APPROVED Decision recorded at commit `ecd988c` (branch
`claude/focused-mendel-cefeca`). The Change ID was checked free against a fetched `origin/main` and
pushed in commit `4f00ce2` (reported by the main session; the Secretary has no git tool).

**Questions in section 5, as they stand.**

| # | Question | Answer |
|---|---|---|
| 1 | Approve ∑F for all Physics material | Yes ("yes", Decision field). Rule added. |
| 2 | Switch the U3 deck | Yes ("yes", Decision field). Approved but **not done**: out of the Secretary's scope for this task (F1). |
| 3 | 2-D magnitude form | Answered in practice by the built U3 guided notes, which use **∑F = √((∑Fx)² + (∑Fy)²)** (`templates/notes/specs/make_phys_u03_s03.1-s03.6_notes.py` line 516; both U3 notes JSON specs, line 54). Matt did not choose between the two forms himself. The form is recorded in the decision-log entry as what the notes print. It is not written into the rule paragraph, because section 2 did not propose it. |

| # | Follow-up | Where | What it needs |
|---|---|---|---|
| F1 | U3 deck still prints `Fnet`. Matt approved switching it. | "SHULL Physics Unit 03 - Forces and Motion.pptx" | A deck edit by the Designer, then the slide audits. No further approval needed. Not acted on here. When the deck is switched, the guided-notes line "∑F means net force (the slides write Fnet)." becomes stale (`templates/notes/specs/make_phys_u03_s03.1-s03.6_notes.py` line 522, and line 70 of both U3 notes JSON specs) and should be removed in the same pass. |
| F2 | `templates/practice/specs/physics.json` (4.1) still uses `Fnet = m a`. | Lines 21 and 90 | Already-built material stays as built under no-retrofit. Change it the next time 4.1 practice is rebuilt. |
| F3 | Keys: ∑ is not in ShullHand v0.2 and falls back to Patrick Hand. | `brand/fonts/README.md` "Known limits" already says "No sigma". | Nothing now. Check ∑ legibility on the first real key that carries it (`standards/ANSWER_KEYS.md` §7, §9). |
| F4 | An Auditor check for stray `Fnet` or U+03A3 on Physics pages. | `scripts/` | Optional. Its own record if Matt wants it. |

# SHULL-CHG-0062 — Physics student pages: a corrected pattern on question count and tier labels

> **REPEAT x3.** The same correction has come from Matt three times. No conflict with a LOCKED rule
> found this run. The Secretary has not re-checked whether the 2/2/1/1 ramp is LOCKED; the Researcher
> should confirm its status before any decision is applied.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0062 |
| **Date** | 2026-11-08 |
| **Source** | Researcher finding, weekly sweep 2026-11-08 |
| **Current Rule** | Enforced Physics worksheet ramp of 2/2/1/1 questions per tier; tier tag on the student page (grey since SHULL-CHG-0055). See `courses/physics/DECISIONS.md`. |
| **Proposed Rule** | See Decision. Not adopted. |
| **Supersedes** | If adopted: the 2/2/1/1 ramp and the tier tag on Physics student pages, in part. Nothing replaced until Matt answers. |
| **Reason** | Evidence of the same correction three times, from `courses/physics/DECISIONS.md` lines 302-400 and 490-521, SHULL-CHG-0055 and SHULL-CHG-0019. |
| **Affected Agents** | Designer. |
| **Affected Skills** | Worksheet build skill and `templates/worksheet/build_worksheet_docx.py` (not checked this run). |
| **Affected Courses** | Physics. |
| **Risk** | Low to medium. Changes how every Physics worksheet is built. |
| **Recommendation** | Ask Matt; decide once rather than a fourth monkeypatch. |
| **Decision** | Approved by the user via the Secretary's Desk, 2026-11-08T22:43:22.709Z. Still open — Question for Matt, not answered by the click: make "no tier label on the student page" and a larger default ramp (about 9-10 questions) the standing Physics rule, and retire the monkeypatch? Answered in chat 2026-11-08: "Yes, make it the rule" — option text: "Retires the one-off overrides". Approved by the user in chat, 2026-12-07, answering the main session's sweep (questions 1-2). Approved: no tier label on Physics student pages; default Physics ramp 3/3/3/1 (warm-up/practice/challenge/multi-topic). Verbatim: "Question 1. Yes. Question 2. The suggestion is good. 3331." and "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b (rule and skill pointer); 0225205 (builder). Earlier commits `aced342`, `cd43fb7` record decisions only. |
| **Verified** | 2026-12-07, Secretary. **Done in aac9a4b:** the standing-rule entry (no tier label on Physics student pages, default ramp 3/3/3/1) at `courses/physics/DECISIONS.md:334`, and the `build-document` skill ramp paragraph (~line 70) now points at it. Validators and npm test passed (main session). **Status stays APPROVED. Still to do: items (1), (3) and (4) below, the tooling batch; item (2) is now done.** The paragraph below is the earlier closing-pass note, kept as written. Earlier closing pass, 2026-12-07 (before aac9a4b): **the builder and skill change is scheduled as a tooling batch and had not been built.** Confirmed on disk that nothing has changed: `templates/worksheet/build_worksheet_docx.py` still defines `TIERS` (line 63), `RAMP` (line 71) and prints the tier tag from `q["tier"]` (lines 993-995). `courses/physics/DECISIONS.md` mentions the 3/3/3/1 ramp only inside the one-off 2026-09-14 exception entries; no standing-rule entry exists. **What the batch must do:** (1) builder: no tier label on Physics student pages, and `RAMP["physics"]` 3/3/3/1 (warm-up, practice, challenge, multi-topic) (the decision does not address the teacher key's tier labels, so the batch should leave them unless Matt says otherwise); (2) `courses/physics/DECISIONS.md`: a dated entry making both the standing rule and retiring the one-off overrides; (3) `templates/worksheet/README.md` and the worksheet skill text to match; (4) `scripts/validate_profiles.py`, if it encodes the 2/2/1/1 ramp. **2026-12-09, Secretary, builder side closed by reading the files (builds and tests not run by me):** `templates/worksheet/build_worksheet_docx.py:75-79` `RAMP["physics"]` is 3/3/3/1; lines 82-88 `student_tier_tags()` returns false for Physics, used where a student tier tag is drawn (lines 1004 and 1273), the `tier` key itself untouched; lines 1410-1412 let a spec set its own `"ramp"` (Physics only). Specs that relied on the old default carry an explicit ramp: `templates/worksheet/specs/phys_u01_s01.1-s01.4.json:11` and `phys_u03_s03.3_frictionless_inclines.json:14` (both 2/2/1/1); the main session reports their rebuild text is identical to the old builder. The teacher key's labels were not changed by this record's decision, and I did not read the key builder. Item (3): `templates/worksheet/README.md` has no ramp counts to update (grep). Item (4): `scripts/validate_profiles.py:152` case "physics holds the 2/2/1/1 ramp" still reads right in effect, since its base spec `phys_u01_s01.1-s01.4.json` carries the explicit 2/2/1/1 ramp and an extra question is still refused; only the label is out of date (cosmetic, not run). **Remaining, outside this record's files:** `courses/physics/DECISIONS.md:398-401` ("Builder change pending ... the builder still enforces 2/2/1/1 and draws the tag") is now out of date and should read as done; the main session should route that one-line edit. |

Drive verification is not needed; this is a repo-only finding.

---

## 1. The three corrections

| # | Correction | Result so far |
|---|---|---|
| a | Larger sets than the enforced 2/2/1/1 ramp: S1.1 at 4/3/1/1, S1.2 at 3/3/3/1 | Each done by a one-off "not a precedent" monkeypatch |
| b | Tier tag suppressed on S1.2 ("do not add the little buttons") | One-off |
| c | 2026-10-28: "I almost don't even like the difficulty label" | SHULL-CHG-0055 only recoloured the tag grey |

## 2. What this does not do

- It does not change the ramp or the tag. It asks.
- It does not touch any filed worksheet.

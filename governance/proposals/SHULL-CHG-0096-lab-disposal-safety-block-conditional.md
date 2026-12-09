# SHULL-CHG-0096 — Make the lab Alconox/disposal block (and Safety section) conditional on chemicals or glassware

Repeat of: the same one-off exception twice (Physics S1.3 lab, Physics 3.1 lab)

> **CONFLICT WITH A LOCKED RULE.** The lab template is locked (`courses/physics/DECISIONS.md` line
> 409: "Deviation from the locked lab template"), and the Alconox block is stated as verbatim
> boilerplate in `templates/lab/README.md` and the build-lab skill. This record proposes changing
> that rule. **The Secretary does not resolve the conflict.** Matt decides. Until he does, the locked
> rule stands, and each exception still needs its own explicit approval.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0096 |
| **Date** | 2026-11-22 |
| **Source** | Researcher finding, weekly sweep 2026-11-22 (`reports/2026-W47/researcher.md` row 10) |
| **Current Rule** | `templates/lab/README.md` lines 102-103: "**Alconox cleanup block.** Disposal items 4–6 are standing boilerplate. **Keep them verbatim.** Only items 1–3 change per lab." `.claude/skills/build-lab/SKILL.md` lines 31-32: "**The Alconox block** — disposal items 4–6 — is standing boilerplate. **Keep it verbatim.** Only items 1–3 change per lab." |
| **Proposed Rule** | Not adopted. Question for Matt: should the Alconox/disposal block, and the generic Safety section, apply only when a lab uses chemicals or glassware? If yes, this becomes a Path B template change, stated in one place, with the README and skill pointing at it. |
| **Supersedes** | If adopted: `templates/lab/README.md` lines 102-103 and `.claude/skills/build-lab/SKILL.md` lines 31-32, in part. |
| **Reason** | Both Physics labs built so far dropped the block for the same reason: no chemicals or glassware. These are `courses/physics/DECISIONS.md` 2026-09-14 (S1.3 lab, line 409 onward) and 2026-11-12 (3.1 lab, line 276 onward). The 3.1 lab also dropped the Safety section. Each entry says "Not a precedent". This is the same shape as the Physics ramp history (SHULL-CHG-0062): a locked rule that keeps getting a one-off exception for one course. |
| **Affected Agents** | Designer, Builder. |
| **Affected Skills** | build-lab. |
| **Affected Courses** | All three (template is shared). Physics most affected. |
| **Risk** | Medium. It removes safety text from labs. Any condition must be precise enough that a Chemistry or Geology lab with hazards never loses it. |
| **Recommendation** | None. This changes a LOCKED template and the call is Matt's. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (question 5). Approved: the Safety section and the Alconox/disposal block apply only when a lab uses chemicals or glassware. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b (skill); 0225205 (template README and master comments) |
| **Verified** | 2026-12-07, Secretary. `.claude/skills/build-lab/SKILL.md:33-36` states that the Safety section and the Alconox/disposal block apply only when a lab uses chemicals or glassware. Validators and npm test passed on aac9a4b (main session). **Remains, so Status stays APPROVED:** `templates/lab/README.md` lines 102-103 still say "Keep them verbatim" with no condition, and `templates/lab/SHULL_Lab_TEMPLATE_MASTER.html` lines 25-27 still say "no fillable data tables" (also relevant to SHULL-CHG-0157). Both are under `templates/` and need a templates batch so the README and skill agree. **2026-12-09, Secretary, the two remaining items closed by reading the files:** `templates/lab/README.md:105-108` now says the Alconox block is boilerplate when present, that the Safety section and the block apply only when the lab uses chemicals or glassware, and that the rule is stated in `.claude/skills/build-lab/SKILL.md`, not there. `templates/lab/SHULL_Lab_TEMPLATE_MASTER.html:25-29` no longer says only "no fillable data tables"; it allows a Physics copy-only table layout (SHULL-CHG-0157); `:349` marks the Safety block "present only when the lab uses chemicals or glassware", and `:569-570` marks the Alconox block conditional the same way. **Leftover, not in this record's listed items and not touched:** `templates/lab/SHULL_Lab_TEMPLATE_TEACHER_KEY.html:156` still reads "Alconox cleanup block is the standing default and needs no per-lab check", which sits awkwardly with the conditional rule; one line for a later templates edit. |

## Open question

1. Should the Alconox/disposal block, and separately the generic Safety section, apply only when a lab
   uses chemicals or glassware? Or should the locked rule stand, with exceptions approved one at a
   time?

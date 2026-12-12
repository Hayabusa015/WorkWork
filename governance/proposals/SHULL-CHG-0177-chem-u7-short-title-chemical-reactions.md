# SHULL-CHG-0177 — Chemistry U7 short title "Chemical Reactions"

> **No conflict with a LOCKED rule.** One row added to a table that exists to take new rows. Path A,
> course fact, Chemistry only. Nothing CONFLICT, PROVISIONAL or UNKNOWN is converted.

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0177 |
| **Date** | 2026-12-12 |
| **Source** | User. Matt, 2026-12-12, answering a question put while naming the U7 reading. The decision is quoted below as relayed to the Secretary and is not yet recorded by the main session. |
| **Current Rule** | `courses/chemistry/DECISIONS.md`, "Short titles": the U7 row was superseded by the 2026-12-09 U7/U8 swap (SHULL-CHG-0172) and "The Mole" now sits on `\| U8 \| The Mole \|`. U7 Chemical Reactions has no row, so under `standards/NAMING.md` §2 ("No row, no topic") its unit-level files take no topic, for example `C Unit 7 Reading.docx`. |
| **Proposed Rule** | In "Short titles", a new row directly after the `\| U6 \| Nomenclature \|` row: `\| U7 \| Chemical Reactions \|`. A decision-log entry goes at the top of the Chemistry decision log (draft below). "Chemical Reactions" is 18 characters, inside the 20-character limit. |
| **Supersedes** | None. A new short-title row; no rule replaced. |
| **Reason** | So the U7 reading can be named `C Unit 7 Reading - Chemical Reactions.docx`. A builder may not shorten or invent a topic on its own (NAMING §2). |
| **Affected Agents** | Textbook Page Designer, Overseer, Librarian, Auditor (names built after this). Secretary (implementation only). |
| **Affected Skills** | None. `naming` reads `standards/NAMING.md` and the decisions file. |
| **Affected Courses** | Chemistry only. |
| **Risk** | Low. Future U7 unit-level names gain the topic. Files already built or on Drive keep their names until a confirmed, logged rename (NAMING §5). |
| **Recommendation** | Approve. |
| **Decision** | Matt, 2026-12-12, answering "Add the row `U7 \| Chemical Reactions` to the Chemistry Short titles table so the U7 reading can be named `C Unit 7 Reading - Chemical Reactions.docx`?": "Yes, add the row". Recorded by the main session. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | Secretary edit, committed 25d17b6 |
| **Verified** | Yes: validate_codes.py OK; short_title('chemistry','U7') prints Chemical Reactions |

## Draft decision-log entry

```markdown
### 2026-12-12 — U7 short title
U7 Chemical Reactions gets the short title "Chemical Reactions", so its unit-level files are named
`Unit 7 [Type] - Chemical Reactions`, starting with the unit reading. Files already built under U7
keep their names until a confirmed, logged rename. Decided by Matt 2026-12-12 ("Yes, add the row").
Supersedes: None (new short-title row; no rule replaced).
Status: CONFIRMED · SHULL-CHG-0177
```

## Verification plan (after approval)

1. `python scripts/validate_codes.py` passes and counts the new row.
2. `short_title('chemistry','U7')` from `templates/_shull_name.py` returns `Chemical Reactions`.
3. `python scripts/validate_change_ids.py` passes.

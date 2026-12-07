# workflows — multi-step sequences

| File | Owns |
|---|---|
| `build-deliverable.md` | The seven-step completion chain: Overseer → Researcher → Designer → Auditor → Librarian → deployment → task report |
| `weekly-system-review.md` | Researcher and Janitor findings → Secretary proposals → user approval. **Report-only.** |
| `legacy-migration.md` | The decomposition procedure for the remaining legacy artifacts |
| `unit-textbook.md` | The route for a printed unit textbook or textbook-style unit reading, and for a chapter revision, in all three courses: research, build, and independent review |

A task is complete only when the deliverable has been **verified to exist at a verified location**.
A returned message is not a completed task. If any step failed, the report says INCOMPLETE.

*Status: every workflow in the table is written. Both schemas are behaviour-tested by
`scripts/validate_schemas.py`.*

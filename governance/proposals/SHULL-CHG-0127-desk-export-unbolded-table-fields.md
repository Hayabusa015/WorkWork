# SHULL-CHG-0127 — Desk export misreads records whose table field names are not bold

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0127 |
| **Date** | 2026-11-29 |
| **Source** | Janitor finding, weekly sweep 2026-11-29 (`reports/2026-W48/janitor.md` row 6) |
| **Current Rule** | No rule. This is tooling. `scripts/desk_export.py` `table()` matches only `re.match(r"\|\s*\*\*(.+?)\*\*\s*\|\s*(.*?)\s*\|\s*$", line)`, i.e. `\| **Field** \| value \|`. The `__main__` block treats any first argument as the output path: `if len(sys.argv) > 1: Path(sys.argv[1]).write_text(out, ...)`. |
| **Proposed Rule** | Matt chooses one. (a) Tooling: `table()` also accepts unbolded field rows (`\| Status \| IMPLEMENTED \|`), limited to the known field names so ordinary body tables are not read as fields. (b) Records: the Secretary bolds the field names in `SHULL-CHG-0106-textbook-page-designer.md` and `SHULL-CHG-0107-textbook-reading-and-tear-off.md`. Separately: `desk_export.py` gets argument handling (`--help`, and refusing an argument that starts with `-` as an output path). |
| **Supersedes** | Nothing. |
| **Reason** | The Secretary's Desk shows 0106 and 0107 as UNKNOWN, with a blank date, because both records use unbolded field names. Checked and correct: 0102 and 0112 show PENDING, and their Decision fields are blank, so there is no defect there. Running `desk_export.py --help` writes a file named `--help`. |
| **Affected Agents** | Secretary (option b only). |
| **Affected Skills** | None. |
| **Affected Courses** | None. |
| **Risk** | medium |
| **Recommendation** | Option (a). It fixes any future record written the same way, and it leaves the shipped records untouched. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation, option (a). Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **APPROVED** |
| **Implemented By** | |
| **Verified** | |

## Open question

Open question: fix the parser (a), or bold the fields in 0106/0107 (b)?

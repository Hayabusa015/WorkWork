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
| **Status** | **IMPLEMENTED** |
| **Implemented By** | bb51b46 (option a) |
| **Verified** | 2026-12-09, Secretary, by reading the files (no git, tests not run by me). **Option (a) done:** `scripts/desk_export.py:35-43` `FIELD_NAMES` set; `table()` at lines 46-56 reads bold field rows as before and unbolded rows only when the name is in `FIELD_NAMES`; the first occurrence of a field wins, so a later body-table row does not replace it. New `scripts/test_desk_export.py` has 4 tests (bold unchanged; unbolded read; body table and unknown names not read; shipped 0106 and 0107 no longer UNKNOWN, lines 50-55). The main session reports that, across the 177 records, only 0106 and 0107 change in the export; I did not re-run the export. **Not part of this approval:** the Proposed Rule's separate ("Separately") argument handling. The Decision approved "the record's Recommendation, option (a)" only, so that item was not approved and was not built. It stays recorded here as open: `scripts/desk_export.py:132-139` still treats any first argument as the output path (`--help` would still write a file named `--help`), with no `--help` and no refusal of an argument starting with `-`. It would need its own approval. |

## Open question

Open question: fix the parser (a), or bold the fields in 0106/0107 (b)?

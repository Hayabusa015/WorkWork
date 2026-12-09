# SHULL-CHG-0136 — Readings filed with unreachable primary sources and no recorded acceptance

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0136 |
| **Date** | 2026-11-29 |
| **Source** | Researcher finding, weekly sweep 2026-11-29 (`reports/2026-W48/researcher.md` row 6) |
| **Current Rule** | `workflows/unit-textbook.md`, "Independent accuracy and print review" (line 61): "Mark unsupported claims, incorrect science, a wrong key, or unreadable information as blocking. A missing source or uninspected page stays open." |
| **Proposed Rule** | Matt chooses one, for all three courses. (a) The primary-source hosts (openstax.org, nist.gov, bipm.org, iupac.org, cdc.gov, ecfr.gov, pubchem, usgs.gov) are allowed in the session environment's network policy. That is an environment setting Matt changes, not a repository edit. (b) A Path B sentence in `workflows/unit-textbook.md`: a reading may be filed with secondary-only locators when Matt accepts them, in writing, in the filing record. Interim, whatever he chooses: each filing report states whether Matt accepted any open source item. |
| **Supersedes** | Under (b): nothing is replaced; the sentence qualifies "A missing source … stays open". |
| **Reason** | In 3 of 3 readings every primary-source host was refused (proxy 403): Chem U7 audit A-2 (`reports/chem_u07_reading_textbook_audit.md:114`), Chem U6 A-3 (`chem_u06_…:133`), Phys U4 m-7 (`phys_u04_…:56`). Each audit left the item "OPEN, recorded limitation… Matt either accepts this on the record or has the hosts allowed". All three readings were then filed. None of the three filing reports (`reports/drive-operations/2026-11-25_chem-u07-reading-filing.md`, `2026-11-26_chem-u06-reading-filing.md`, `2026-11-26_phys-u04-reading-filing.md`) records his acceptance. |
| **Affected Agents** | Researcher (sourcing), Auditor (open items), Overseer and Librarian (filing record). |
| **Affected Skills** | None. |
| **Affected Courses** | All three. |
| **Risk** | medium |
| **Recommendation** | (a) if Matt is willing to change the environment, because it fixes the cause. Otherwise (b). Either way, adopt the interim step now. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (question 29). Approved: option (a), allow the primary-source hosts in the session environment (an environment setting); adopt the interim step now. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | aac9a4b (interim step) |
| **Verified** | 2026-12-07, Secretary. The interim step is in `workflows/unit-textbook.md:63` (each filing report states whether the teacher accepted any open source item). Option (a) is an environment setting Matt changes; it is not a repository edit, and I cannot confirm it has been made. Validators and npm test passed on aac9a4b (main session). |

## Open question

Open question: allow the primary-source hosts in the environment (a), or add a workflow sentence letting a reading be filed with secondary-only locators when Matt accepts them in the filing record (b)?

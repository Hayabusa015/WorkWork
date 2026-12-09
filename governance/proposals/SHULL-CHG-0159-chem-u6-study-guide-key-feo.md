# SHULL-CHG-0159 — Chem U6 study guide key: B4 FeO missing from the reductions watch list

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0159 |
| **Date** | 2026-12-06 |
| **Source** | Researcher, weekly sweep 2026-12-06 (`reports/2026-W49/researcher.md` N12, row 4) |
| **Current Rule** | `templates/worksheet/specs/make_chem_u06_study_guide.py:99` (key filed 2026-12-01): "Reductions to watch: A24 MnO₂ and B18 SnO₂ (criss-cross gives Mn₂O₄, Sn₂O₄)." B4 FeO is also a reduction (Fe₂O₂ → FeO). |
| **Proposed Rule** | "Reductions to watch: A24 MnO₂, B4 FeO and B18 SnO₂ (criss-cross gives Mn₂O₄, Fe₂O₂, Sn₂O₄)." Teacher-only note, next revision. Routes through the Overseer. |
| **Supersedes** | The sentence quoted above. |
| **Reason** | Incomplete teacher key note. |
| **Affected Agents** | Overseer, Builder |
| **Affected Skills** | None |
| **Affected Courses** | Chemistry |
| **Risk** | low |
| **Recommendation** | Approve. 3 minutes. |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (group A, approve as recommended). Approved: the record's Recommendation. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **IMPLEMENTED** |
| **Implemented By** | f6aefee |
| **Verified** | 2026-12-09, Secretary, on disk plus independent audit. Yes for the approved scope. `templates/worksheet/specs/make_chem_u06_study_guide.py:99` and `chem_u06_study_guide.json:334` now read "Reductions to watch: A24 MnO₂, B4 FeO and B18 SnO₂ (criss-cross gives Mn₂O₄, Fe₂O₂, Sn₂O₄)." Auditor confirmed student files byte-identical. **Open, outside this record's approved scope:** the auditor failed the key overall because the note still omits B5 CaCO₃ and B12 AlN, which also reduce. That is put to Matt as a separate yes/no question; it would need its own record. Not filed to Drive: the revised key is an unticked Ready row in `reports/filing-queue.md`. |

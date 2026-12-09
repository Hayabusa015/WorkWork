# SHULL-CHG-0158 — Physics U3 practice sets: key arithmetic, wording, precision and notation (items a–d)

| Field | Value |
|---|---|
| **Change ID** | SHULL-CHG-0158 |
| **Date** | 2026-12-06 |
| **Source** | Researcher, weekly sweep 2026-12-06 (`reports/2026-W49/researcher.md` N1, N11, N7, N10; rows 3, 6, 7, 15) |
| **Current Rule** | **(a) 3.6 Q5 key step** (`templates/worksheet/specs/phys_u03_s03.6_connected_objects.json` Q5 lines 410, 489–496; generator `make_phys_u03_s03.6_connected_objects.py:28-29`). Solution: "Cart: T = 2.00 × 3.68 = 7.35 N." Step row: "T = (2.00 kg)(3.68 m/s^{2})", value "7.35 N toward the pulley". Self-check: "[  3.68 m/s²  ·  7.35 N  ]". 2.00 × 3.68 = 7.36; the generator uses unrounded a = 3.675. **(b) 3.5 Q2** (`phys_u03_s03.5_friction.json` Q2): "Dev pushes a 35.0 kg recycling bin down the driveway at constant velocity with 110 N forward." Key uses F_N = mg = 343 N (level); the directions mention hills. **(c) 3.5 answers more precise than coefficients** (`phys_u03_s03.5_friction.json` Q1, Q3, Q4, Q6, Q7): coefficients are 2 s.f. (0.30, 0.40, 0.35, 0.14, 0.10, 0.70, 0.50) but answers are 3–4 s.f. (73.5 N, 147 N, 54.9 N, 54.0 N, 38.6 N, 8230 N, 6.86 m/s², 45.6 m, 63.8 m). This does not depend on g. **(d) f_k notation** printed two ways: "f_k ≈ μ_kF_N" (3.5 set line 35; notes `phys_u03_s03.1-s03.6_notes_student.json:38, 817`) vs "f_k = μ_kF_N" (3.6 set line 43; lab `P3.5 Lab …html:371`; deck `phys_u03_all.json:564`). |
| **Proposed Rule** | **(a)** In step and solution write "T = (2.00 kg)(3.675 m/s²) = 7.35 N (use the unrounded a)", or "T = m₁a = (2.00 kg)(11.76 N ÷ 3.20 kg) = 7.35 N"; add a key note "7.36 N from a = 3.68 is also correct." The filed student self-check stays, so no re-file. **(b)** Change to "across the flat driveway" at the next revision. **(c)** Contingent on SHULL-CHG-0092 and SHULL-CHG-0153 (Matt's answer on g). Then either print unsourced coefficients (Q1–Q5) to 3 figures (0.300, 0.400, 0.350, 0.250) or round the 3.5 answers to 2 s.f. (74 N; 2.0 × 10² N, 150 N, 1.9 m/s²; 55 N, 63 N; 54 N, 39 N, 0.74 m/s²; 8.2 × 10³ N, 6.9 m/s², 4.9 m/s², 46 m, 64 m). Do not add digits to OpenStax table values (Q6, Q7). **(d)** Matt picks which form the course uses ("≈" or "="); apply it at the next revision of each file only, no retrofit. All items route through the Overseer. |
| **Supersedes** | Nothing. |
| **Reason** | (a) A student following the printed step gets 7.36 N while the filed self-check says 7.35 N. (b) A careful student could bring in mg sin θ. (c) Answers claim more precision than the givens. (d) Two notations in one unit. |
| **Affected Agents** | Overseer, Builder, Auditor |
| **Affected Skills** | None |
| **Affected Courses** | Physics |
| **Risk** | low |
| **Recommendation** | Approve (a) and (b) together; (c) waits on the g answer; Matt picks (d). Only the key changes for (a). |
| **Decision** | Approved by the user in chat, 2026-12-07, answering the main session's sweep (questions 7-8). Approved: (a) and (b) as recommended; (c) print the unsourced coefficients to 3 figures; (d) write f_k = μ_k F_N (with '='), applied at each file's next revision. Verbatim: "Just do the suggestions. Let's right now take the suggestions and approve all suggestions." Recorded under SHULL-CHG-0034. |
| **Status** | **APPROVED** |
| **Implemented By** | aac9a4b (parts c and d only) |
| **Verified** | 2026-12-07, Secretary. Parts c and d recorded at `courses/physics/DECISIONS.md:397` (coefficients to 3 figures; f_k = μ_k F_N, each at a file's next revision). Validators and npm test passed on aac9a4b (main session). **Remains, so Status stays APPROVED:** parts a (3.6 Q5 key step) and b (3.5 Q2 wording), which are classroom deliverable edits through the Overseer, and the c and d changes themselves at each file's next revision. |

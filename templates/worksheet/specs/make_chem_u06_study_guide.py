#!/usr/bin/env python3
"""Chemistry Unit 6 study guide: 25 formulas to name, 25 names to write as formulas.

    python3 templates/worksheet/specs/make_chem_u06_study_guide.py

Writes chem_u06_study_guide.json beside this file. Matt, 2026-11-29: "I want 25 compounds the
students have to name, and 25 names the students have to write the formula for ... mix in acids,
molecular naming, and ionic with all variations of problem, variable ion, polyatomic ions etc."

Each side mixes the same counts, shuffled by hand so no two of a type sit together for long:
6 molecular, 4 acids, 5 fixed-charge ionic (incl. the Ag/Zn exceptions), 5 variable-charge metals,
5 with polyatomic ions. Every ion is in the reference packet (courses/chemistry/DECISIONS.md,
"Reference packet contents"). Study guides never duplicate test questions (DECISIONS, Assessment
shape), so the U6 test draws a different set.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))

# (formula, name, type) - type is for the key only: M molecular, A acid, I fixed ionic,
# V variable-charge metal, P polyatomic ion.
NAME_IT = [
    ("Na₂S", "sodium sulfide", "I"), ("SiCl₄", "silicon tetrachloride", "M"),
    ("HCl(aq)", "hydrochloric acid", "A"), ("CuCl", "copper(I) chloride", "V"),
    ("KMnO₄", "potassium permanganate", "P"), ("ClF₃", "chlorine trifluoride", "M"),
    ("Ca₃N₂", "calcium nitride", "I"), ("Fe(NO₃)₃", "iron(III) nitrate", "P"),
    ("HNO₃(aq)", "nitric acid", "A"), ("SnCl₂", "tin(II) chloride", "V"),
    ("SeO₂", "selenium dioxide", "M"), ("(NH₄)₂CO₃", "ammonium carbonate", "P"),
    ("AlBr₃", "aluminum bromide", "I"), ("NiCl₂", "nickel(II) chloride", "V"),
    ("HClO₂(aq)", "chlorous acid", "A"), ("S₂F₁₀", "disulfur decafluoride", "M"),
    ("Mg₃(PO₄)₂", "magnesium phosphate", "P"), ("ZnO", "zinc oxide", "I"),
    ("CoO", "cobalt(II) oxide", "V"), ("IF₇", "iodine heptafluoride", "M"),
    ("Al₂(SO₄)₃", "aluminum sulfate", "P"), ("AgCl", "silver chloride", "I"),
    ("H₃PO₄(aq)", "phosphoric acid", "A"), ("MnO₂", "manganese(IV) oxide", "V"),
    ("CO", "carbon monoxide", "M"),
]
WRITE_IT = [
    ("potassium sulfide", "K₂S", "I"), ("nitrogen trifluoride", "NF₃", "M"),
    ("hydrofluoric acid", "HF(aq)", "A"), ("iron(II) oxide", "FeO", "V"),
    ("calcium carbonate", "CaCO₃", "P"), ("dinitrogen tetroxide", "N₂O₄", "M"),
    ("magnesium iodide", "MgI₂", "I"), ("copper(II) bromide", "CuBr₂", "V"),
    ("sulfuric acid", "H₂SO₄(aq)", "A"), ("phosphorus pentabromide", "PBr₅", "M"),
    ("sodium phosphate", "Na₃PO₄", "P"), ("aluminum nitride", "AlN", "I"),
    ("lead(IV) chloride", "PbCl₄", "V"), ("nitrous acid", "HNO₂(aq)", "A"),
    ("sulfur dichloride", "SCl₂", "M"), ("ammonium sulfide", "(NH₄)₂S", "P"),
    ("barium fluoride", "BaF₂", "I"), ("tin(IV) oxide", "SnO₂", "V"),
    ("diboron trioxide", "B₂O₃", "M"), ("barium hydroxide", "Ba(OH)₂", "P"),
    ("silver sulfide", "Ag₂S", "I"), ("chromium(III) chloride", "CrCl₃", "V"),
    ("acetic acid", "HC₂H₃O₂(aq)", "A"), ("tetraphosphorus hexoxide", "P₄O₆", "M"),
    ("iron(III) sulfate", "Fe₂(SO₄)₃", "P"),
]

for side in (NAME_IT, WRITE_IT):
    assert len(side) == 25
    counts = {t: sum(1 for *_, x in side if x == t) for t in "MAIVP"}
    assert counts == {"M": 6, "A": 4, "I": 5, "V": 5, "P": 5}, counts


def numbers(side, t):
    return ", ".join(str(i) for i, (*_, x) in enumerate(side, 1) if x == t)


def table(label, headers, rows, page_break=None):
    b = {"kind": "table", "label": label, "headers": headers, "widths": [0.07, 0.36, 0.57],
         "rows": rows, "rowHeightIn": 0.29, "bodySize": 10.5, "boldFirst": False,
         "blankCols": [2], "points": len(rows)}
    if page_break:
        b["pageBreakBefore"] = True
    return b


TYPES = (("M", "molecular"), ("A", "acid"), ("I", "ionic, fixed charge"),
         ("V", "ionic, variable-charge metal"), ("P", "ionic, polyatomic ion"))
spec = {
    "course": "chemistry", "unit": 6, "sections": ["6.1", "6.2", "6.3", "6.4"],
    "docType": "Study_Guide", "docLabel": "STUDY GUIDE", "pagesPerSection": 2,
    "sectionsContent": [{
        "code": "6.1", "coversSections": ["6.1", "6.2", "6.3", "6.4"],
        "chip": "U06 / S6.1–S6.4",
        "title": "Unit 6 Study Guide: Chemical Nomenclature",
        "conceptLabel": "HOW TO USE THIS",
        "concept": {"summary": "Decide the type first: an acid is H plus an anion in water (aq); ionic is a "
                               "cation and an anion; molecular is two nonmetals. Then use that type's rule. "
                               "Use your reference packet for polyatomic ions and metals with more than one charge.",
                    "keyIdeas": []},
        "directions": "Part A: write the name of each compound. Part B, on the back: write the formula "
                      "for each name. Types are mixed on purpose.",
        "questions": [],
        "blocks": [
            table("PART A · NAME EACH COMPOUND", ["#", "Formula", "Name"],
                  [[str(i), f, n] for i, (f, n, _) in enumerate(NAME_IT, 1)]),
            table("PART B · WRITE EACH FORMULA", ["#", "Name", "Formula"],
                  [[str(i), n, f] for i, (n, f, _) in enumerate(WRITE_IT, 1)],
                  page_break="Part B · Write the Formula"),
        ],
        "keyNotes": ["Part A types · " + " · ".join(f"{t}: {numbers(NAME_IT, t)}" for t, _ in TYPES),
                     "Part B types · " + " · ".join(f"{t}: {numbers(WRITE_IT, t)}" for t, _ in TYPES),
                     "M molecular · A acid · I fixed-charge ionic · V variable-charge metal · P polyatomic ion."]
                    + ["Reductions to watch: A24 MnO₂ and B18 SnO₂ (criss-cross gives Mn₂O₄, Sn₂O₄).",
                       "Fixed-charge exceptions, no Roman numeral: A18 ZnO, A22 AgCl, B21 Ag₂S."],
    }],
}

with open(os.path.join(HERE, "chem_u06_study_guide.json"), "w") as f:
    json.dump(spec, f, indent=1, ensure_ascii=False)
    f.write("\n")
print("wrote chem_u06_study_guide.json")

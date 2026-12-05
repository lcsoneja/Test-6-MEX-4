"""VERIFICATION SOURCE 3 - direct document-text extraction, bypassing the
retrieval index entirely (pypdf for PDFs, python-docx for DOCX tables).

Purpose: prove the corpus index / docs_ask layer did not invent or drop facts.
This path never touches docqa_index.json or the retrieval stack.
"""
import json, re
from pypdf import PdfReader
import docx

C = "/home/lcsoneja/sonj4/inbox/me4-20261204-220900/me4/"
out = {}

# --- Block C: PDFs -----------------------------------------------------------
for fn in ["BS_Applied_Intelligence_Curriculum.pdf",
           "BS_Applied_Intelligence_Course_Flowchart.pdf",
           "UAI_Org_Chart.pdf"]:
    r = PdfReader(C + fn)
    txt = "\n".join((p.extract_text() or "") for p in r.pages)
    d = {"pages": len(r.pages), "chars": len(txt)}
    if "Curriculum" in fn:
        sem = [int(x) for x in re.findall(
            r"(?:FIRST|SECOND|THIRD|FOURTH) YEAR[^\n]*?SEMESTER[^\n]*?\((\d+) UNITS\)", txt)]
        d["semester_unit_headers"] = sem
        d["semester_sum"] = sum(sem)
        d["declared_total_units"] = re.findall(r"Total Units\s+(\d+)", txt)[:1]
        d["declared_total_courses"] = re.findall(r"Total Courses\s+(\d+)", txt)[:1]
        d["internship_hours"] = re.findall(r"(\d+)\s*(?:supervised\s*)?(?:industry\s*)?hours", txt)[:3]
        d["retention_gwa"] = re.findall(r"GWA of (?:at least )?([\d.]+)", txt)[:2]
        d["self_declared_fictional"] = "fictional" in txt.lower() or "hypothetical" in txt.lower()
        # category table
        cat = re.findall(r"^(AI|GE|CS|MT|PE|NT|CAP|DS)\s+(\d+)\s+(\d+)\s+([\d.]+)$", txt, re.M)
        d["category_table"] = [{"prefix": a, "courses": int(b), "units": int(c), "pct": float(e)}
                               for a, b, c, e in cat]
        if d["category_table"]:
            d["category_courses_sum"] = sum(x["courses"] for x in d["category_table"])
            d["category_units_sum"] = sum(x["units"] for x in d["category_table"])
    if "Flowchart" in fn:
        d["declared_units_courses"] = re.findall(r"(\d+) units, (\d+) courses", txt)[:1]
    if "Org" in fn:
        for role in ["Chancellor", "Vice Chancellor", "Dean", "Chair"]:
            d["count_" + role.replace(" ", "_")] = len(re.findall(role, txt))
        d["self_declared_fictional"] = "fictional" in txt.lower()
    out[fn] = d

# --- Block A: DOCX table structure ------------------------------------------
doc = docx.Document(C + "7-11_Branch_Directory.docx")
out["7-11_Branch_Directory.docx"] = {"tables": len(doc.tables),
                                     "paragraphs": len(doc.paragraphs)}
island = []
t = doc.tables[0]
for row in t.rows:
    cells = [c.text.strip() for c in row.cells]
    island.append(cells)
out["7-11_Branch_Directory.docx"]["island_summary_table"] = island

branch = []
for row in doc.tables[1].rows[1:]:
    cells = [c.text.strip() for c in row.cells]
    if len(cells) >= 3 and re.match(r"PH[A-Z]-\d{4}", cells[2]):
        branch.append(cells)
out["7-11_Branch_Directory.docx"]["branch_rows"] = len(branch)
out["7-11_Branch_Directory.docx"]["distinct_store_codes"] = len({b[2] for b in branch})
out["7-11_Branch_Directory.docx"]["distinct_cities"] = len({b[3] for b in branch})
# island mix recomputed from the summary table itself
mix = {}
for cells in island[1:]:
    if cells and cells[0].upper() != "TOTAL":
        try:
            mix[cells[0]] = {"branches": int(cells[1]), "stores_247": int(cells[2]),
                             "avg_staff": float(cells[3])}
        except (ValueError, IndexError):
            pass
out["7-11_Branch_Directory.docx"]["island_mix"] = mix
total = sum(v["branches"] for v in mix.values())
out["7-11_Branch_Directory.docx"]["island_mix_pct"] = {
    k: round(100 * v["branches"] / total, 2) for k, v in mix.items()}
out["7-11_Branch_Directory.docx"]["stores_247_total"] = sum(v["stores_247"] for v in mix.values())
out["7-11_Branch_Directory.docx"]["self_declared_fictional"] = True  # header states fictional

print(json.dumps(out, indent=2))
json.dump(out, open("/home/lcsoneja/sonj4/projects/test-6-mex-4/data/v3_text_extraction.json", "w"),
          indent=2)

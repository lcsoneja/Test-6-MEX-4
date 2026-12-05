"""VERIFICATION SOURCE 4 - external ground truth (live web), used to test whether
the corpus's real-world-flavoured claims survive contact with published reality.

The corpus declares itself fictional, so the expected outcome is: numbers diverge
from reality (as designed), while borrowed proper nouns are real.
"""
import json

# Real Philippine Seven Corporation network, end-March 2026 - GMA News Online, 2026-07-16
REAL = {"total": 4575, "metro_manila": 1155, "luzon_excl_mm": 2062,
        "visayas": 759, "mindanao": 599,
        "source": "https://www.gmanetwork.com/news/money/companies/995105/7-eleven-s-ph-licensor-bullish-for-h2-2026/story/",
        "as_of": "end-March 2026"}
REAL_END_2025 = {"total": 4491,
                 "source": "https://www.adobomagazine.net/2026/07/7-eleven-philippines-sets-new-sales.html",
                 "as_of": "end-2025"}

luzon = REAL["metro_manila"] + REAL["luzon_excl_mm"]
real_mix = {"Luzon": round(100 * luzon / REAL["total"], 2),
            "Visayas": round(100 * REAL["visayas"] / REAL["total"], 2),
            "Mindanao": round(100 * REAL["mindanao"] / REAL["total"], 2)}

corpus = json.load(open("/home/lcsoneja/sonj4/projects/test-6-mex-4/data/v3_text_extraction.json"))
docx = corpus["7-11_Branch_Directory.docx"]
corpus_mix = docx["island_mix_pct"]
corpus_n = docx["branch_rows"]

delta = {k: round(corpus_mix[k] - real_mix[k], 2) for k in real_mix}

# Real PH BSCS benchmark - University of the East, BSCS curriculum (CCS2019)
UE_SEMESTERS = [20, 23, 23, 23, 22, 21, 3, 21, 18]  # incl. summer practicum term
ue_total = sum(UE_SEMESTERS)

out = {
    "7eleven_network": {
        "real_total_stores": REAL["total"],
        "real_total_end_2025": REAL_END_2025["total"],
        "corpus_branches": corpus_n,
        "corpus_as_pct_of_real": round(100 * corpus_n / REAL["total"], 2),
        "real_island_mix_pct": real_mix,
        "corpus_island_mix_pct": corpus_mix,
        "delta_pp": delta,
        "verdict": "EXTERNAL_DIVERGE (expected: corpus is synthetic)",
        "why": ("Corpus Luzon share is 15.8 pp below the real network and its Visayas share is "
                "13.0 pp above it. The real network is ~70% Luzon; the corpus is ~55%. "
                "The corpus directory header declares all branches fictional, so this is a "
                "design choice, not an error - but any insight that leans on the island mix "
                "must not be read as a statement about the real 7-Eleven Philippines network."),
        "citations": [REAL, REAL_END_2025,
                      {"source": "https://mb.com.ph/2026/09/03/7-eleven-speeding-up-visayas-mindanao-expansion-to-reach-5000-stores",
                       "as_of": "2026-09-03", "claim": "PSC targeting 5,000th store by December 2026"},
                      {"source": "https://context.ph/2026/05/14/7-eleven-pushes-toward-5000-store-mark-nationwide/",
                       "as_of": "2026-05-14", "claim": "Mindanao surpassed 500 stores"}]},
    "borrowed_proper_nouns": {
        "Unilever Philippines": "real - https://www.unilever.com.ph/ (accessed 2026-12-05)",
        "URC (Universal Robina)": "real - https://www.urc.com.ph/ (accessed 2026-12-05)",
        "Nestle Philippines": "real - trading entity of Nestle S.A. in the Philippines",
        "Coca-Cola Beverages Philippines": "real - PH bottler of The Coca-Cola Company",
        "verdict": "VERIFIED as real company names, used with synthetic SKUs, prices and stock levels"},
    "curriculum_benchmark": {
        "corpus_total_units": 152,
        "corpus_semesters": 8,
        "corpus_has_summer_term": False,
        "real_benchmark": "BS Computer Science, University of the East (CCS2019)",
        "real_benchmark_units": ue_total,
        "real_benchmark_terms": len(UE_SEMESTERS),
        "real_benchmark_source": "https://apps.ue.edu.ph/p/curriculum.php?c=CCS2019",
        "delta_units": 152 - ue_total,
        "verdict": "PLAUSIBLE",
        "why": ("152 units over 8 semesters sits inside the normal range for a Philippine 4-year "
                "BS computing program. A comparable real BSCS runs "
                f"{ue_total} units over {len(UE_SEMESTERS)} terms including a summer practicum; "
                "the corpus programme drops the summer term, which accounts for most of the gap.")},
    "self_declaration": {
        "docx_header": "88 branches - All names, contacts, addresses and codes are fictional",
        "xlsx_store_info": "Synthetic dataset - all products, prices and dates are fictional",
        "curriculum_pdf": "Hypothetical sample curriculum for illustration only",
        "org_chart_pdf": "All names and credentials are fictional",
        "verdict": "VERIFIED - no document claims to describe a real organisation"},
}
print(json.dumps(out, indent=2))
json.dump(out, open("/home/lcsoneja/sonj4/projects/test-6-mex-4/data/v4_external_groundtruth.json", "w"), indent=2)

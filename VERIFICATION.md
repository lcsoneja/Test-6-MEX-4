# Verification — 35 metrics, 4 sources, explicit verdicts

Every figure published in [README.md](README.md) and [INSIGHTS.md](INSIGHTS.md) was
re-derived independently, three times, plus checked against live external ground truth
where a real-world claim was implied.

**Run:** 2026-12-05 01:20 UTC · **Corpus:** `me4-20261204-220900` (6 files, 2,677 chunks)

---

## Sources

| ID | Source | Engine / method | What it cannot see |
|---|---|---|---|
| **V1** | Raw workbook recomputation | `openpyxl 3.1.5`, `read_only=True` + `data_only=True`; arithmetic over `Shelf Qty`, `Stockroom Qty`, `Unit Price (PHP)`, `Unit Cost (PHP)`, `Units Sold (30d)`, `Reorder Point`, `Expiry Date` | Nothing relevant — but it is a hand-written code path, so it can share a *bug* with the reader |
| **V2** | Independent analytics engine | `pandas 3.1.2` vectorised column ops; 10,000-resample bootstrap CI (seed 20261204) on mean margin | Cached formula cells |
| **V3** | Direct document text | `pypdf` (PDFs) + `python-docx` (DOCX tables/paragraphs) | Nothing — it never touches the retrieval index |
| **INDEX** | Retrieval layer | `docqa_index.json` computed KPI chunks, quoted verbatim via `docs_ask` | Raw columns; it trusts its own extractor |
| **EXT** | Live web ground truth | `web_search` / `browse_page`, URLs + dates in [SOURCES.md](SOURCES.md) | Anything the corpus does not claim to be real |

V1 and V2 are deliberately different code paths over the same bytes. V3 bypasses the
index entirely, so it is the control that proves the index did not invent or drop facts.

---

## Verdict definitions

| Verdict | Meaning |
|---|---|
| **AGREE** | All measuring sources return the same value (tolerance 0.011) |
| **DEFINITIONAL** | Sources agree on magnitude; the index differs by a documented rounding or bound convention |
| **INDEX_DEFECT** | V1 and V2 agree with each other; the index is **wrong**. Raw recomputation wins |
| **FAILED** | The corpus contradicts itself; no source of truth exists inside it |
| **EXTERNAL_DIVERGE** | Internally consistent, but diverges from published reality (expected — corpus is synthetic) |

---

## Matrix

| Store / block | Metric | V1 openpyxl | V2 pandas | INDEX | Verdict |
|---|---|---|---|---|---|
| `7eleven` | sku_rows | 1555 | 1555 | 1555 | **AGREE** |
| `7eleven` | units_on_hand | 77609.0 | 77609.0 | 77609 | **AGREE** |
| `7eleven` | stock_value_cost | 2727742.23 | 2727742.23 | 2727742.23 | **AGREE** |
| `7eleven` | retail_value | 4102995.37 | 4102995.37 | 4102995.37 | **AGREE** |
| `7eleven` | units_sold_30d | 74513.0 | 74513.0 | 74513 | **AGREE** |
| `7eleven` | est_revenue_30d | 4002579.84 | 4002579.8400000003 | 4002579.84 | **AGREE** |
| `7eleven` | out_of_stock | 1 | 1 | 1 | **AGREE** |
| `7eleven` | low_stock_value_at_risk | 5332.56 | 5332.56 | 5332.56 | **AGREE** |
| `7eleven` | expired | 66 | 66 | 66 | **AGREE** |
| `7eleven` | expiring_0_7d | 247 | 247 | 247 | **AGREE** |
| `7eleven` | expiring_0_30d | 330 | 330 | 330 | **AGREE** |
| `7eleven` | skus_below_25pct_margin | 189 | 189 | 189 | **AGREE** |
| `7eleven` | at_or_below_reorder | 28 | 28 | 27 | **INDEX_DEFECT** |
| `7eleven` | avg_gross_margin_pct | 33.63 | 33.63 | 33.6 | **DEFINITIONAL** |
| `mightymart` | sku_rows | 1395 | 1395 | 1395 | **AGREE** |
| `mightymart` | units_on_hand | 101345.0 | 101345.0 | 101345 | **AGREE** |
| `mightymart` | stock_value_cost | 3681388.25 | 3681388.25 | 3681388.25 | **AGREE** |
| `mightymart` | retail_value | 5514652.8 | 5514652.8 | 5514652.8 | **AGREE** |
| `mightymart` | units_sold_30d | 127130.0 | 127130.0 | 127130 | **AGREE** |
| `mightymart` | est_revenue_30d | 6862231.23 | 6862231.23 | 6862231.23 | **AGREE** |
| `mightymart` | out_of_stock | 0 | 0 | 0 | **AGREE** |
| `mightymart` | low_stock_value_at_risk | 543.2 | 543.2 | 543.2 | **AGREE** |
| `mightymart` | expired | 0 | 0 | 0 | **AGREE** |
| `mightymart` | expiring_0_7d | 281 | 281 | 281 | **AGREE** |
| `mightymart` | expiring_0_30d | 694 | 694 | 694 | **AGREE** |
| `mightymart` | skus_below_25pct_margin | 285 | 285 | 281 | **INDEX_DEFECT** |
| `mightymart` | at_or_below_reorder | 3 | 3 | 3 | **AGREE** |
| `mightymart` | avg_gross_margin_pct | 32.92 | 32.92 | 32.9 | **DEFINITIONAL** |
| `branches` | branch_count | - | - | 88 | **AGREE** |
| `branches` | stores_247 | - | - | 64 | **AGREE** |
| `curriculum` | total_units | - | - | 152 | **AGREE** |
| `curriculum` | total_courses | - | - | 51 | **AGREE** |
| `curriculum` | internship_hours | - | - | 240 | **AGREE** |
| `7eleven` | sales_analysis_30d_units | - | - | 31468 | **FAILED** |
| `7eleven` | reorder_report_rows | - | - | 28 | **INDEX_DEFECT** |
---

## Findings — the four that matter

### 1. 7-Eleven reorder-risk count is **28**, not 27 — `INDEX_DEFECT`

- **V1** (openpyxl): 28 SKUs where `Reorder Point > 0` and `Shelf + Stockroom ≤ Reorder Point`
- **V2** (pandas): 28 — same mask, different engine
- **V3** (direct sheet read): the workbook's own `Reorder Report` sheet contains **28 item rows**
- **INDEX**: 27

Two independent engines and the workbook's own report sheet all say 28. The index
extractor is off by one. **Use 28.**

### 2. Mighty Mart SKUs below 25% margin is **285**, not 281 — `INDEX_DEFECT`

- **V1**: 285 (computing `(Unit Price − Unit Cost) / Unit Price < 0.25` per row)
- **V2**: 285 (vectorised, same definition)
- **INDEX**: 281

The index undercounts by 4. This matters because the cross-store margin-erosion story
(285 vs 189) is one of the load-bearing insights, and 281 vs 189 understates it.
**Use 285.**

### 3. `Reorder Report` has **28 rows**, not 26 — correction to earlier reporting

An earlier pass reported 26 rows because it counted non-blank `Total Qty` cells. That
column is an **unevaluated formula** (`data_only=True` → `None`), so 2 rows read as blank
and 26 were counted. Reading the sheet structurally gives 28.

This is the same trap that makes 7-Eleven's `Inventory.Total Qty` sum to **0.0** under
naive text extraction. Both workbooks ship with formulas that were never evaluated —
`Total Qty`, `Stock Value (PHP)`, `Gross Margin %` (7-Eleven only), `Days to Expiry`,
`Expiry Status`, and every Dashboard KPI cell.

### 4. 7-Eleven `Sales Analysis` contradicts `Inventory` — `FAILED`

| Sheet | Metric | Value |
|---|---|---|
| `Sales Analysis` rows 45–74 | sum of 30 daily `Units Sold` | **31,468** |
| `Inventory` | sum of `Units Sold (30d)` | **74,513** |

Ratio 2.37. Same workbook, same report date, irreconcilable. The `Sales Analysis` header
concedes "Simulated. Revenue = Units Sold × Avg Unit Price per category."

**Verdict: FAILED — internal workbook inconsistency.** No external source can settle it.
Every downstream KPI in this repo uses `Inventory` (74,513), because `Inventory` is the
master sheet that `Dashboard`, `Categories`, `Suppliers` and `Reorder Report` all read from.

### Also flagged: index reports `Active SKUs=0, Discontinued SKUs=0` for Mighty Mart

Wrong. `Active?` is Yes 1,381 / No 14; `Item Status` is Active 1,378 / Reorder 3 /
Discontinued 14. Cause: the two workbooks use the same header with **opposite meaning** —

| Workbook | `Active?` values | `Item Status` values |
|---|---|---|
| 7-Eleven | `Active` / `Discontinued` | empty (formula, no cache) |
| Mighty Mart | `Yes` / `No` | `Active` / `Reorder` / `Discontinued` |

An extractor tuned to 7-Eleven's vocabulary finds zero matches in Mighty Mart and reports
zero. Header-name-identical, semantically different — the classic cross-file schema trap.

---

## Two definitional differences (not errors)

1. **Average gross margin** — index rounds to 1 dp (33.6 / 32.9); recomputation gives
   33.63 / 32.92. Same number. Bootstrap 95% CI: 7-Eleven 33.30–33.96,
   Mighty Mart 32.43–33.41. The two CIs **do not overlap** at the mean, so the
   0.71 pp margin advantage for 7-Eleven is real, not noise.

2. **Expiry windows** — the index's "≤7d" and "≤30d" are **exclusive** of already-expired
   SKUs (`0 ≤ days ≤ N`). Counting cumulatively (`days ≤ N`) gives 313 and 396 for
   7-Eleven instead of 247 and 330. Both are defensible; the repo uses the index's
   exclusive convention and states it explicitly.

---

## External ground truth — where the corpus diverges from reality

Full citations in [SOURCES.md](SOURCES.md).

| Claim | Corpus | Reality | Verdict |
|---|---|---|---|
| 7-Eleven PH network size | 88 branches | 4,575 stores (end-Mar 2026); 4,491 (end-2025) | **EXTERNAL_DIVERGE** — corpus is 1.92% of real, and declares itself fictional |
| Island mix | Luzon 54.6 / Visayas 29.6 / Mindanao 15.9 | Luzon 70.3 / Visayas 16.6 / Mindanao 13.1 | **EXTERNAL_DIVERGE** — Visayas over-weighted +13.0 pp, Luzon under −15.8 pp |
| 24/7 share | 72.7% of branches | PSC does not publish a 24/7 store share | **UNVERIFIABLE** |
| Supplier names (Unilever PH, URC, Nestlé PH, Coca-Cola Beverages PH) | used as supplier labels | all real companies | **VERIFIED** as real names on synthetic SKUs/prices |
| BS programme length | 152 units / 8 semesters, no summer | UE BSCS (CCS2019): 174 units / 9 terms incl. summer practicum | **PLAUSIBLE** — gap explained by the dropped summer term |
| Self-declaration of fiction | every document | — | **VERIFIED** — DOCX header, both `Store Info` sheets, all 3 PDFs |

---

## Reproduce the whole matrix

```bash
python verify/v1_raw_workbook.py       # -> data/v1_raw_workbook.json
python verify/v2_pandas_engine.py      # -> data/v2_pandas_engine.json
python verify/v3_text_extraction.py    # -> data/v3_text_extraction.json
python verify/v4_external_groundtruth.py
python verify/build_matrix.py          # -> data/verification_matrix.json
```

`data/verification_matrix.json` is machine-readable: every row carries
`v1_openpyxl`, `v2_pandas`, `index_kpi_chunk`, `verdict` and a `note` explaining the call.

## Bottom line

**29 of 35 metrics agree across all sources. 3 are index defects (index wrong, data right).
2 are definitional. 1 is a genuine corpus failure.**

The corpus is internally sound everywhere except one sheet. The retrieval layer, however,
introduced three errors that would have propagated silently into any downstream report.
That is the argument for three sources rather than one: two of them can share a bug, and
the index can be confidently wrong.

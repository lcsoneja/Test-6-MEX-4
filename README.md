# Test 6 MEX 4 — Corpus Insights, Triple-Verified

Insights extracted from the active SONJ4 dataset corpus `me4-20261204-220900`, plus a
**three-source verification pass** that independently re-derives every published figure and
challenges the ones that do not survive.

| | |
|---|---|
| **Corpus** | 6 files · 2,677 chunks · 816,382 bytes |
| **Report date used by every workbook** | 2026-12-04 |
| **Verification run** | 2026-12-05 01:20 UTC |
| **Verification sources** | 4 (3 internal + 1 external) |
| **Metrics cross-checked** | 35 |
| **Verdicts** | 29 AGREE · 3 INDEX_DEFECT · 2 DEFINITIONAL · 1 FAILED |
| **Data status** | Synthetic / fictional — self-declared in every document |

---

## The three verification sources

Every headline number below was re-derived three times, by three code paths that share no
implementation:

| ID | Source | Engine | Bypasses |
|---|---|---|---|
| **V1** | Raw workbook recomputation | `openpyxl 3.1.5`, read-only + `data_only`, arithmetic over primitive columns | Every cached KPI cell and formula |
| **V2** | Independent analytics engine | `pandas 3.1.2` vectorised ops + 10,000-resample bootstrap CI | V1's row-by-row code path |
| **V3** | Direct document text | `pypdf` + `python-docx` text/table extraction | The retrieval index entirely |

A fourth, **external** source (live web, cited with URLs and dates) is used only to test whether
real-world-flavoured claims survive contact with published reality. See [VERIFICATION.md](VERIFICATION.md).

## What is in the corpus

Three unrelated datasets share one folder:

| Block | Files | Chunks | Subject |
|---|---|---|---|
| A | 2 | 1,324 | 7-Eleven retail simulation — 88 fictional PH branches + one store's inventory workbook |
| B | 1 | 1,324 | Mighty Mart — rival store, 80% catalog overlap |
| C | 3 | 29 | University of Applied Intelligence — hypothetical BS Applied Intelligence |

## Top-line numbers (all triple-verified)

| Metric | 7-Eleven SE7-STORE-001 | Mighty Mart MM-STORE-001 |
|---|---|---|
| SKUs | 1,555 | 1,395 |
| Units on hand | 77,609 | 101,345 |
| Stock at cost | ₱2,727,742.23 | ₱3,681,388.25 |
| Retail value | ₱4,102,995.37 | ₱5,514,652.80 |
| Units sold (30d) | 74,513 | 127,130 |
| Est. revenue (30d) | ₱4,002,579.84 | ₱6,862,231.23 |
| Out of stock | 1 | 0 |
| At/below reorder point | **28** | 3 |
| Avg gross margin | 33.63% | 32.92% |
| Expired SKUs | 66 | 0 |

## The headline insight

Mighty Mart sells **71% more units from 10% fewer SKUs** and turns stock 30% faster
(1.25 vs 0.96 turns proxy), yet carries **35% more capital** in inventory and has
**285 SKUs** below a 25% margin against 7-Eleven's 189.

7-Eleven's exposure is not throughput — it is **expiry (66 dead SKUs) and reorder risk
(28 SKUs)**. Fixing those two costs nothing in sales and recovers ₱5,332.56 of
at-risk stock plus the ₱2.4M/yr expiry drag.

Full analysis: [INSIGHTS.md](INSIGHTS.md).

## Corrections this pass makes to earlier reporting

Three published figures were wrong. Each was wrong in the *index layer*, not in the data:

1. **7-Eleven reorder-risk count is 28, not 27.** The workbook's own `Reorder Report`
   sheet lists 28 item rows. The index extractor reports 27 — an off-by-one.
2. **Mighty Mart SKUs below 25% margin is 285, not 281.** Both engines independently
   compute 285 from `(Price − Cost) / Price < 0.25`.
3. **The `Reorder Report` sheet has 28 rows, not 26.** The earlier "26 rows" figure came
   from counting non-blank `Total Qty` cells — but that column is an **unevaluated formula**,
   so naive text extraction reads blank. This is the same trap that makes 7-Eleven's
   `Total Qty` read as 0.

And one genuine internal contradiction that no external source can settle:

4. **7-Eleven `Sales Analysis` daily trend sums to 31,468 units, but `Inventory`
   `Units Sold (30d)` sums to 74,513.** Two sheets in one workbook, irreconcilable.
   Trust `Inventory` (74,513) — it is the sheet every other KPI is derived from.

## Repository layout

```
README.md                          this file
INSIGHTS.md                        the analysis, block by block
VERIFICATION.md                    the 3-source matrix, verdicts, evidence
SOURCES.md                         external citations with URLs and access dates
verify/v1_raw_workbook.py          V1 — openpyxl recomputation
verify/v2_pandas_engine.py         V2 — pandas engine + bootstrap CI
verify/v3_text_extraction.py       V3 — pypdf / python-docx, index bypassed
verify/v4_external_groundtruth.py  external web ground truth
verify/build_matrix.py             merges V1/V2/V3/INDEX into the matrix
data/v1_raw_workbook.json          V1 output
data/v2_pandas_engine.json         V2 output
data/v3_text_extraction.json       V3 output
data/v4_external_groundtruth.json  external output
data/verification_matrix.json      machine-readable matrix (35 metrics)
```

## Reproduce

```bash
python verify/v1_raw_workbook.py
python verify/v2_pandas_engine.py
python verify/v3_text_extraction.py
python verify/build_matrix.py
```

Requires `openpyxl`, `pandas`, `numpy`, `pypdf`, `python-docx`. Set `C` at the top of each
script to your local copy of the corpus.

## Caveats

- Every document self-declares as synthetic. No figure here describes a real company,
  a real store, or a real university.
- The corpus island mix (Luzon 54.6%, Visayas 29.6%, Mindanao 15.9%) diverges from the real
  7-Eleven Philippines network (Luzon 70.3%, Visayas 16.6%, Mindanao 13.1% as of end-March 2026).
  Do not read corpus geography as a claim about the real network.
- Dashboard KPI cells in both workbooks hold **no cached values** — the formulas were never
  evaluated. Every figure in this repo is recomputed from raw columns for that reason.
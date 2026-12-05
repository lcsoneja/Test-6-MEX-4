# Insights — Corpus `me4-20261204-220900`

All figures below are recomputed from primitive columns and cross-checked by three
independent sources (see [VERIFICATION.md](VERIFICATION.md)). Where a figure is contested,
the verdict is stated inline.

---

## Block A — 7-Eleven retail simulation

### A.1 The branch network (`7-11_Branch_Directory.docx`)

88 fictional branches, verified from the DOCX table structure (V3): **88 branch rows,
88 distinct store codes, 47 distinct cities.**

| Island | Branches | 24/7 stores | Avg staff | Share |
|---|---|---|---|---|
| Luzon | 48 | 35 | 12.4 | 54.55% |
| Visayas | 26 | 16 | 12.4 | 29.55% |
| Mindanao | 14 | 13 | 12.5 | 15.91% |
| **Total** | **88** | **64** | **12.4** | 100% |

**Insight:** 72.7% of branches run 24/7, but the rate is uneven — Luzon 72.9%,
Visayas 61.5%, Mindanao 92.9%. Mindanao runs the leanest staff per branch (12.5) yet
the highest 24/7 rate: a deliberate low-labour, always-open model.

**External check — DIVERGES.** The real Philippine Seven network (4,575 stores,
end-March 2026) is 70.3% Luzon / 16.6% Visayas / 13.1% Mindanao. The corpus is
54.6 / 29.6 / 15.9 — Visayas is over-weighted by 13.0 pp and Luzon under-weighted by
15.8 pp. This is by design (the directory declares all branches fictional), but it means
**no corpus insight about island mix generalises to the real network.**

Store formats and classes, from the directory's own tallies: Standard 120 sqm ×49,
Compact 85 sqm ×22, Flagship 220 sqm ×13, Kiosk 45 sqm ×4; performance class
B ×35, A ×24, C ×17. Three DCs serve the network: Mandaue/Cebu 36 branches,
Davao City 30, Santa Rosa/Laguna 22.

### A.2 The modelled store (`7-11_Store_Inventory_v2_no_circular_refs.xlsx`)

**SE7-STORE-001 — 7-Eleven San Juan Corner [PHB-5524]**, branch 007: the largest Luzon
branch, 220 sqm flagship, 18 staff, 4 POS lanes, opened 2022-08-23, performance class C.

| KPI | Value | Verdict |
|---|---|---|
| SKUs | 1,555 (1,510 active, 45 discontinued) | AGREE |
| Units on hand | 77,609 | AGREE |
| Stock value at cost | ₱2,727,742.23 | AGREE |
| Retail value | ₱4,102,995.37 | AGREE |
| Units sold (30d) | 74,513 | AGREE |
| Est. revenue (30d) | ₱4,002,579.84 | AGREE |
| Out of stock | 1 | AGREE |
| At/below reorder point | **28** | INDEX_DEFECT — index says 27 |
| Low-stock value at risk | ₱5,332.56 | AGREE |
| Avg gross margin | 33.63% (95% CI 33.30–33.96) | DEFINITIONAL — index rounds to 33.6 |
| SKUs below 25% margin | 189 | AGREE |
| Expired / ≤7d / ≤30d | 66 / 247 / 330 | AGREE (exclusive window) |

Category structure (all AGREE):

| Category | SKUs | 30d units |
|---|---|---|
| Beverages | 295 | 14,908 |
| Snacks | 230 | 11,786 |
| Groceries | 145 | 7,566 |
| Ready-to-Eat | 140 | 7,668 |
| Bakery | 130 | 6,796 |

Top suppliers by stock value: SUP-013 Unilever Philippines ₱338,460.44 ·
SUP-004 URC ₱250,178.33 · SUP-005 Nestlé Philippines ₱230,933.81.

Deliveries: 180 POs — 120 received (₱278,154.60), 40 in transit (₱123,296.04),
20 pending (₱41,870.76). Verified from the `Deliveries` status column.

### A.3 The one real failure in the corpus

`Sales Analysis` holds a 30-row daily trend that sums to **31,468 units**.
`Inventory` `Units Sold (30d)` sums to **74,513 units**. Both live in the same workbook.
The ratio is 2.37 — not a rounding artefact.

**Verdict: FAILED (internal workbook inconsistency).** Trust 74,513: it is the column
every other KPI derives from, and the daily trend is explicitly labelled
"Simulated. Revenue = Units Sold × Avg Unit Price per category."

### A.4 The retrieval traps

Two columns are **formulas with no cached values**. Any text-based extraction reads them
as blank or zero:

| Column | Sheet | Effect |
|---|---|---|
| `Total Qty` (= Shelf + Stockroom) | 7-Eleven `Inventory` | naive sum = **0** |
| `Total Qty` | `Reorder Report` | rows look empty → **28 rows get undercounted as 26** |
| `Stock Value (PHP)` | both `Inventory` sheets | blank |
| `Gross Margin %` | 7-Eleven `Inventory` | blank (Mighty Mart has cached values — asymmetry) |
| every Dashboard KPI cell | both workbooks | blank |

Every number in this repo is therefore recomputed from `Shelf Qty`, `Stockroom Qty`,
`Unit Price (PHP)`, `Unit Cost (PHP)`, `Units Sold (30d)`, `Reorder Point`, `Expiry Date`.

---

## Block B — Mighty Mart (competitor)

**MM-STORE-001**, 456 Katipunan Ave, Quezon City, 06:00–24:00, rival of SE7-STORE-001.

| KPI | Value | Verdict |
|---|---|---|
| SKUs | 1,395 (`Active?` Yes 1,381 / No 14; `Item Status` Active 1,378 / Reorder 3 / Discontinued 14) | AGREE |
| Units on hand | 101,345 | AGREE |
| Stock value at cost | ₱3,681,388.25 | AGREE |
| Retail value | ₱5,514,652.80 | AGREE |
| Units sold (30d) | 127,130 | AGREE |
| Est. revenue (30d) | ₱6,862,231.23 | AGREE |
| Out of stock | 0 | AGREE |
| At/below reorder point | 3 | AGREE |
| Low-stock value at risk | ₱543.20 | AGREE |
| Avg gross margin | 32.92% (95% CI 32.43–33.41) | DEFINITIONAL — index rounds to 32.9 |
| SKUs below 25% margin | **285** | INDEX_DEFECT — index says 281 |
| Expired / ≤7d / ≤30d | 0 / 281 / 694 | AGREE |

**Index defect to note:** the index's computed KPI chunk reports
`Active SKUs=0, Discontinued SKUs=0` for this workbook. That is wrong: `Active?` is
Yes 1,381 / No 14. The extractor looked at the wrong column — this workbook puts the
status in `Active?` while 7-Eleven puts it in `Active?` too but with different value
vocabulary (`Active`/`Discontinued` vs `Yes`/`No`), and 7-Eleven's `Item Status` column
is empty while Mighty Mart's is populated. Same header, opposite meaning.

### Catalog overlap (recomputed)

1,116 shared SKUs / 279 exclusives = **80.0% overlap** — matching the workbook's own
Dashboard banner. The 279 exclusives carry ₱739,363.57 of cost and 25,878 of 127,130
units sold (**20.36%** of volume from 20.0% of the catalog): exclusives pull their weight
almost exactly proportionally. There is no exclusivity premium here.

---

## Cross-store comparison — the actual insight

| Metric | 7-Eleven | Mighty Mart | Ratio |
|---|---|---|---|
| SKUs | 1,555 | 1,395 | 0.90 |
| Units on hand | 77,609 | 101,345 | 1.31 |
| Stock at cost | ₱2,727,742.23 | ₱3,681,388.25 | 1.35 |
| Units sold 30d | 74,513 | 127,130 | **1.71** |
| Est. revenue 30d | ₱4,002,579.84 | ₱6,862,231.23 | **1.71** |
| Turns proxy (30d units / on-hand) | 0.96 | 1.25 | +30% |
| Avg margin | 33.63% | 32.92% | −0.71 pp |
| Reorder-risk SKUs | 28 | 3 | 9.3× |
| Expired SKUs | 66 | 0 | ∞ |

**Read it this way.** Mighty Mart wins on throughput — 71% more units from 10% fewer
SKUs, 30% faster turns. It pays for that with 35% more capital tied up and 96 more
SKUs below a 25% margin (285 vs 189). 7-Eleven's margins are slightly better and its
capital is leaner, but it is bleeding on the operational side: 66 already-expired SKUs
and 28 at reorder point against Mighty Mart's zero and three.

The asymmetry is not "who is better." It is that **the two stores are optimising
different things**. 7-Eleven is holding margin and variety and letting freshness rot;
Mighty Mart is pushing volume and letting margin erode. A 7-Eleven turnaround that
chases Mighty Mart's volume would inherit its margin problem. The cheaper move is
to fix expiry and reorder first — that recovers ₱5,332.56 of at-risk stock immediately
and removes the 66 dead SKUs without touching price.

---

## Block C — University of Applied Intelligence (fictional, AY 2027–2028)

**BS Applied Intelligence (BSAI)**, College of Computing and Intelligent Systems.

| Metric | Value | Verdict |
|---|---|---|
| Total units | 152 | AGREE — sum of 8 semester headers = 152 |
| Total courses | 51 | AGREE — stated in curriculum PDF and flowchart PDF |
| Semesters | 8, no summer term | AGREE |
| Internship | AI 405, ≥240 supervised hours | AGREE |
| Retention | semester GWA ≥ 2.25 in AI/CS/MT | AGREE |

| Category | Courses | Units | % |
|---|---|---|---|
| Applied Intelligence core (AI) | 23 | 72 | 47.4 |
| General Education (GE) | 9 | 27 | 17.8 |
| Computing & Systems (CS) | 6 | 18 | 11.8 |
| Mathematics (MT) | 4 | 12 | 7.9 |
| Physical Education (PE) | 4 | 8 | 5.3 |
| National Service Training (NT) | 2 | 6 | 3.9 |
| Capstone (CAP) | 2 | 6 | 3.9 |
| Data Science (DS) | 1 | 3 | 2.0 |
| **Total** | **51** | **152** | **100.0** |

Semester load: 20 / 20 / 20 / 20 / 21 / 18 / 18 / 15 = **152** — self-consistent.

**External check — PLAUSIBLE.** A real Philippine BSCS (University of the East, CCS2019)
runs **174 units over 9 terms** including a summer practicum. The corpus programme drops
the summer term; 152 units over 8 terms sits inside the normal range. The 47.4% major-core
share is on the heavy side for a PH BS programme but defensible for a specialised degree.

**Org chart** (1 page, 2,378 chars): Chancellor → 4 Vice Chancellors → 4 Deans →
12 department chairs, each with degrees and reporting lines. All names fictional.

---

## Corpus-level finding

Every one of the six documents self-declares as synthetic — the DOCX header, both
`Store Info` sheets, and all three PDFs. There is **no PII and no real organisational
data** anywhere in the corpus. Real proper nouns (Unilever Philippines, URC, Nestlé
Philippines, Coca-Cola Beverages Philippines) appear only as supplier labels attached to
fabricated SKUs, prices and stock levels.

That makes the corpus safe to publish and safe to reason over — but it also means every
number here is a *training artefact*, not market intelligence. The value of this pass is
not the numbers; it is knowing which of them can be trusted and why.
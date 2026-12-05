# Sources

External ground truth used to challenge the corpus's real-world-flavoured claims.
All URLs accessed **2026-12-05** unless noted.

---

## 1. 7-Eleven Philippines network size and geography

**Primary — island-level store counts (the load-bearing citation):**
> PSC had 4,575 stores as of end-March 2026: 1,155 in Metro Manila; 2,062 in Luzon
> (excluding Metro Manila); 759 in Visayas; and 599 in Mindanao.

— GMA News Online, *7-Eleven's PH licensor bullish for H2 2026*, 2026-07-16
<https://www.gmanetwork.com/news/money/companies/995105/7-eleven-s-ph-licensor-bullish-for-h2-2026/story/>

Derived: Luzon (incl. Metro Manila) = 1,155 + 2,062 = **3,217 = 70.32%**;
Visayas **16.59%**; Mindanao **13.09%**.

**Corroborating — year-end count:**
> PSC continued expanding its footprint across the country, ending 2025 with 4,491
> 7-Eleven stores, up from 4,130 stores a year earlier. The addition of 423 new branches…

— Adobo Magazine, *7-Eleven Philippines Sets New Sales Record as Store Network…*, 2026-07-16
<https://www.adobomagazine.net/2026/07/7-eleven-philippines-sets-new-sales.html>

**Corroborating — forward guidance and regional milestones:**
> PSC … will reach its 5,000th store milestone in December as it looks to deepen its
> presence in the Visayas and Mindanao.

— Manila Bulletin, *7-Eleven speeding up Visayas, Mindanao expansion to reach 5,000 stores*, 2026-09-03
<https://mb.com.ph/2026/09/03/7-eleven-speeding-up-visayas-mindanao-expansion-to-reach-5000-stores>

> The company also achieved a major milestone in Mindanao after surpassing 500 stores
> in the region, just a decade after beginning operations there.

— Context.ph, *7-Eleven Pushes Toward 5,000-Store Mark Nationwide*, 2026-05-14
<https://context.ph/2026/05/14/7-eleven-pushes-toward-5000-store-mark-nationwide/>

**Used for:** the `EXTERNAL_DIVERGE` verdict on the corpus island mix
(Luzon 54.6% vs real 70.3%; Visayas 29.6% vs real 16.6%).
See `data/v4_external_groundtruth.json`.

---

## 2. Supplier names borrowed by the corpus

The corpus attaches these real company names to fabricated SKUs, prices and stock levels.

| Name | Source | Note |
|---|---|---|
| Unilever Philippines | <https://www.unilever.com.ph/> | real PH subsidiary |
| URC (Universal Robina Corporation) | <https://www.urc.com.ph/> | "one of the largest branded consumer food and beverage product companies in the Philippines" |
| Nestlé Philippines | — | real PH trading entity of Nestlé S.A. |
| Coca-Cola Beverages Philippines | — | real PH bottler of The Coca-Cola Company |

Corroboration for URC's market presence:
> Universal Robina Corporation (URC) continues to offer some of the Philippines'
> favorite food and beverages, with five of its flagship brands among the country's
> top performers in the 2025 Brand Footprint Report.

— J.G. Summit, *Five URC Brands Among Filipinos' Top Picks*, 2025-09-22
<https://www.jgsummit.com.ph/impact/five-urc-brands-among-filipinos-top-picks-according-to-study-20250922>

**Used for:** `VERIFIED as real company names` — the names are real, the inventory
attached to them is not.

---

## 3. Philippine BS programme length benchmark

**Primary — a real, comparable curriculum:**
> BS Computer Science, University of the East (CCS2019). Semester totals:
> 20, 23, 23, 23, 22, 21, 3 (summer practicum), 21, 18 units.
> **Total 174 units over 9 terms.**

<https://apps.ue.edu.ph/p/curriculum.php?c=CCS2019>

**Used for:** the `PLAUSIBLE` verdict on the corpus's 152 units / 8 semesters / no summer
term. The 22-unit gap is explained almost entirely by the dropped summer practicum term.

**Note on CHED primary sources:** CHED's own Policies, Standards and Guidelines documents
(CMO series) are the authoritative reference for programme unit minimums, but the CMO
PDFs are distributed as **scanned images without a text layer** — `2015-CMO-NO25.pdf`
(2.9 MB, 57 pages) yields 56 extractable characters. They therefore could not be used to
mechanically verify a unit minimum. The University of the East curriculum is used instead
as a concrete, text-extractable real-world benchmark, and the claim is stated as
*plausible*, not *compliant*.

Relevant CHED issuances located (for anyone verifying further):
- CMO No. 25, s. 2015 — PSG for BSCS, BSIS, BSIT
  <https://cms-cdn.e.gov.ph/CHED/pdf/2015-CMO-NO25.pdf>
- CMO No. 13, s. 2024 — PSG for BS Physics / BS Applied Physics
  <https://legacy.ched.gov.ph/2024-ched-memorandum-orders/>
- CMO No. 16, s. 2025 — PSG for BS Manufacturing Engineering, effective AY 2026-2027
  <https://ched.e.gov.ph/2025-ched-memorandum-orders>

---

## 4. Corpus-internal sources (primary evidence for every number)

| File | Role |
|---|---|
| `7-11_Branch_Directory.docx` | 88 fictional PH branches; 2 tables (island summary + branch roster); 1,262 paragraphs |
| `7-11_Store_Inventory_v2_no_circular_refs.xlsx` | 10 sheets; `Inventory` = 1,555 SKUs × 35 columns |
| `Mighty_Mart_Inventory.xlsx` | 5 sheets; `Inventory` = 1,395 SKUs × 34 columns |
| `BS_Applied_Intelligence_Curriculum.pdf` | 7 pages, 11,207 chars |
| `BS_Applied_Intelligence_Course_Flowchart.pdf` | 2 pages, 5,284 chars |
| `UAI_Org_Chart.pdf` | 1 page, 2,378 chars |
| `docqa_index.json` | retrieval index — 2,677 chunks; source of the `INDEX` column |

Corpus path: `/home/lcsoneja/sonj4/inbox/me4-20261204-220900/me4/`
Index: `/home/lcsoneja/sonj4/inbox/me4-20261204-220900/docqa_index.json`

---

## Citation rules used in this repo

1. Every external claim carries a URL and a date.
2. Where a source is a secondary aggregator, the primary figure is quoted verbatim so a
   reader can check it without trusting the summary.
3. Where no reliable external source exists (e.g. 7-Eleven's real 24/7 store share), the
   claim is marked **UNVERIFIABLE** rather than estimated.
4. Nothing in this repo treats a synthetic corpus figure as a real-world fact.
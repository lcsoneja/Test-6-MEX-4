"""VERIFICATION SOURCE 1 — raw-workbook recomputation.
Independent path: openpyxl read-only + data_only, arithmetic re-derived from
primitive columns only (Shelf Qty, Stockroom Qty, Unit Price, Unit Cost,
Units Sold (30d), Reorder Point, Expiry Date). No cached KPI cells trusted.
"""
import json, datetime, zipfile, re
import openpyxl

C = "/home/lcsoneja/sonj4/inbox/me4-20261204-220900/me4/"
TODAY = datetime.date(2026, 12, 4)
out = {}

def num(v):
    return float(v) if isinstance(v, (int, float)) else 0.0

def rows(fn, sheet):
    wb = openpyxl.load_workbook(C + fn, data_only=True, read_only=True)
    it = wb[sheet].iter_rows(values_only=True)
    hdr = [str(h).strip() if h else "" for h in next(it)]
    return [dict(zip(hdr, r)) for r in it if any(v is not None for v in r)]

def as_date(v):
    if isinstance(v, datetime.datetime): return v.date()
    if isinstance(v, datetime.date): return v
    if isinstance(v, str):
        try: return datetime.date.fromisoformat(v.strip()[:10])
        except Exception: return None
    return None

for label, fn in [("7eleven", "7-11_Store_Inventory_v2_no_circular_refs.xlsx"),
                  ("mightymart", "Mighty_Mart_Inventory.xlsx")]:
    inv = rows(fn, "Inventory")
    d = {"sku_rows": len(inv), "rows": len(inv)}
    onhand = lambda r: num(r.get("Shelf Qty")) + num(r.get("Stockroom Qty"))
    d["units_on_hand"] = round(sum(onhand(r) for r in inv), 2)
    d["stock_value_cost"] = round(sum(onhand(r) * num(r.get("Unit Cost (PHP)")) for r in inv), 2)
    d["retail_value"] = round(sum(onhand(r) * num(r.get("Unit Price (PHP)")) for r in inv), 2)
    d["units_sold_30d"] = round(sum(num(r.get("Units Sold (30d)")) for r in inv), 2)
    d["est_revenue_30d"] = round(sum(num(r.get("Units Sold (30d)")) * num(r.get("Unit Price (PHP)")) for r in inv), 2)

    # margin re-derived from price/cost (cached Gross Margin % is a formula -> None in 7-Eleven)
    margins = []
    for r in inv:
        p, c = num(r.get("Unit Price (PHP)")), num(r.get("Unit Cost (PHP)"))
        if p > 0: margins.append((p - c) / p)
    d["avg_gross_margin_pct"] = round(100 * sum(margins) / len(margins), 2) if margins else None
    d["skus_below_25pct_margin"] = sum(1 for m in margins if m < 0.25)
    cached = [r.get("Gross Margin %") for r in inv if r.get("Gross Margin %") is not None]
    d["cached_margin_cells_present"] = len(cached)

    d["out_of_stock"] = sum(1 for r in inv if onhand(r) == 0)
    d["at_or_below_reorder"] = sum(1 for r in inv if num(r.get("Reorder Point")) > 0
                                    and onhand(r) <= num(r.get("Reorder Point")))
    d["low_stock_value_at_risk"] = round(sum(onhand(r) * num(r.get("Unit Cost (PHP)")) for r in inv
                                             if num(r.get("Reorder Point")) > 0
                                             and onhand(r) <= num(r.get("Reorder Point"))), 2)

    dates = [as_date(r.get("Expiry Date")) for r in inv]
    dates = [x for x in dates if x]
    d["expiry_rows_parsed"] = len(dates)
    d["expired"] = sum(1 for x in dates if (x - TODAY).days < 0)
    # cumulative (includes already-expired) ...
    d["expiring_7d_cumulative"] = sum(1 for x in dates if (x - TODAY).days <= 7)
    d["expiring_30d_cumulative"] = sum(1 for x in dates if (x - TODAY).days <= 30)
    # ... and the index's exclusive window (0 <= days <= N)
    d["expiring_0_7d"] = sum(1 for x in dates if 0 <= (x - TODAY).days <= 7)
    d["expiring_0_30d"] = sum(1 for x in dates if 0 <= (x - TODAY).days <= 30)

    # NOTE: 7-Eleven "Active?" column holds status strings ("Active"/"Discontinued");
    # "Item Status" column is a formula with no cached value. Mighty Mart is the reverse.
    act = {}
    for r in inv:
        v = str(r.get("Active?") or "").strip()
        if v and v.lower() != "none": act[v] = act.get(v, 0) + 1
    d["active_col_counts"] = act
    st = {}
    for r in inv:
        k = str(r.get("Item Status") or "").strip()
        if k and k.lower() != "none": st[k] = st.get(k, 0) + 1
    d["item_status_counts"] = st
    out[label] = d

# Sales Analysis daily trend (7-Eleven) — tests the 31,468 vs 74,513 inconsistency
wb = openpyxl.load_workbook(C + "7-11_Store_Inventory_v2_no_circular_refs.xlsx",
                            data_only=True, read_only=True)
sa = list(wb["Sales Analysis"].iter_rows(values_only=True))
daily = [(r[0], r[1]) for r in sa
         if r and isinstance(r[0], str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", r[0])
         and isinstance(r[1], (int, float))]
out["7eleven_sales_analysis_days"] = len(daily)
out["7eleven_sales_analysis_daily_sum"] = sum(r[1] for r in daily)

# Deliveries sheet
dv = rows("7-11_Store_Inventory_v2_no_circular_refs.xlsx", "Deliveries")
st = {}
for r in dv:
    k = str(r.get("Status") or "").strip()
    if k: st[k] = st.get(k, 0) + 1
out["7eleven_deliveries_status"] = st
out["7eleven_deliveries_rows"] = len(dv)

# DOCX independent pass
xml = zipfile.ZipFile(C + "7-11_Branch_Directory.docx").read("word/document.xml").decode("utf8", "ignore")
paras = [re.sub(r"<[^>]+>", "", p) for p in re.findall(r"<w:p[ >].*?</w:p>", xml, re.S)]
paras = [p.strip() for p in paras if p.strip()]
out["docx"] = {"paragraphs": len(paras), "chars": sum(len(p) for p in paras)}
out["docx"]["distinct_branch_codes"] = len(set(re.findall(r"\bPH[A-Z]-\d{4}\b", xml)))
out["docx"]["paragraphs_24_7"] = sum(1 for p in paras if "24/7" in p)
for word in ["Luzon", "Visayas", "Mindanao", "Flagship", "Compact", "Kiosk", "Standard"]:
    out["docx"]["count_" + word] = sum(1 for p in paras if word in p)

print(json.dumps(out, indent=2))
json.dump(out, open("/home/lcsoneja/sonj4/projects/test-6-mex-4/data/v1_raw_workbook.json", "w"), indent=2)

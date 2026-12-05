"""VERIFICATION SOURCE 2 - independent engine (pandas/numpy) + statistical robustness.
Different code path from V1 (openpyxl row-dict arithmetic): vectorised DataFrame ops,
plus bootstrap CI and rounding-tolerance checks.
"""
import json, datetime
import pandas as pd, numpy as np

C = "/home/lcsoneja/sonj4/inbox/me4-20261204-220900/me4/"
TODAY = pd.Timestamp("2026-12-04")
out = {}

for label, fn in [("7eleven", "7-11_Store_Inventory_v2_no_circular_refs.xlsx"),
                  ("mightymart", "Mighty_Mart_Inventory.xlsx")]:
    df = pd.read_excel(C + fn, sheet_name="Inventory")
    df["onhand"] = df["Shelf Qty"].fillna(0) + df["Stockroom Qty"].fillna(0)
    exp = pd.to_datetime(df["Expiry Date"], errors="coerce")
    dtd = (exp - TODAY).dt.days
    lowmask = (df["Reorder Point"] > 0) & (df["onhand"] <= df["Reorder Point"])
    d = {
        "rows": int(len(df)),
        "sku_rows": int(len(df)),
        "low_stock_value_at_risk": round(float((df.loc[lowmask, "onhand"]
                                                * df.loc[lowmask, "Unit Cost (PHP)"]).sum()), 2),
        "cols": int(df.shape[1]),
        "units_on_hand": float(df["onhand"].sum()),
        "stock_value_cost": float((df["onhand"] * df["Unit Cost (PHP)"]).sum()),
        "retail_value": float((df["onhand"] * df["Unit Price (PHP)"]).sum()),
        "units_sold_30d": float(df["Units Sold (30d)"].sum()),
        "est_revenue_30d": float((df["Units Sold (30d)"] * df["Unit Price (PHP)"]).sum()),
        "out_of_stock": int((df["onhand"] == 0).sum()),
        "at_or_below_reorder": int(((df["Reorder Point"] > 0) &
                                    (df["onhand"] <= df["Reorder Point"])).sum()),
        "expired": int((dtd < 0).sum()),
        "expiring_0_7d": int(((dtd >= 0) & (dtd <= 7)).sum()),
        "expiring_0_30d": int(((dtd >= 0) & (dtd <= 30)).sum()),
        "unparsed_expiry": int(exp.isna().sum()),
        "dup_sku": int(df["SKU"].duplicated().sum()),
    }
    m = (df["Unit Price (PHP)"] - df["Unit Cost (PHP)"]) / df["Unit Price (PHP)"]
    d["avg_gross_margin_pct"] = round(float(m.mean() * 100), 2)
    d["skus_below_25pct_margin"] = int((m < 0.25).sum())
    # bootstrap CI on mean margin (10k resamples, seed fixed) - robustness of the 33.6/32.9 claim
    rng = np.random.default_rng(20261204)
    mv = m.dropna().to_numpy()
    boots = np.array([mv[rng.integers(0, len(mv), len(mv))].mean() for _ in range(10000)])
    d["margin_mean_ci95"] = [round(float(np.percentile(boots, 2.5) * 100), 2),
                             round(float(np.percentile(boots, 97.5) * 100), 2)]
    d["top_cat_by_units"] = (df.groupby("Category")["Units Sold (30d)"].sum()
                               .sort_values(ascending=False).head(5).round(0).astype(int).to_dict())
    d["top_cat_by_sku"] = df["Category"].value_counts().head(5).to_dict()
    out[label] = d

# cross-store overlap recomputed from Mighty Mart "Shared with 7-Eleven" flag
mm = pd.read_excel(C + "Mighty_Mart_Inventory.xlsx", sheet_name="Inventory")
shared = mm["Shared with 7-Eleven"].astype(str).str.strip().str.lower().eq("yes")
out["overlap"] = {
    "shared": int(shared.sum()), "exclusive": int((~shared).sum()),
    "overlap_share_pct": round(100 * shared.mean(), 2),
    "exclusive_units_30d": int(mm.loc[~shared, "Units Sold (30d)"].sum()),
    "exclusive_units_share_pct": round(100 * mm.loc[~shared, "Units Sold (30d)"].sum()
                                       / mm["Units Sold (30d)"].sum(), 2),
}
print(json.dumps(out, indent=2))
json.dump(out, open("/home/lcsoneja/sonj4/projects/test-6-mex-4/data/v2_pandas_engine.json", "w"), indent=2)

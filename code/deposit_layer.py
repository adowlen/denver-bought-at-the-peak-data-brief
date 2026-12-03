"""Deposit the derived purchase-cohort layer into the locality stack
warehouse, per the stack build rule (locality-stack-strategy.md).

Layer: stack/denver/layers/denver_purchase_cohorts_2026_12.parquet
One row per Denver home parcel: most recent priced market purchase
(date, price), ZIP (the rents brief geography), neighborhood, the
ZHVI-ZIP index value ratio from purchase month to October 2026, and
the under-water flag. Provenance JSON sits beside it with definitions
and join rates.
"""
import json
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
LAYERS = os.path.join(HERE, "..", "..", "stack", "denver", "layers")
NAME = "denver_purchase_cohorts_2026_12"


def main():
    P = pd.read_csv(os.path.join(DATA, "parcel_purchases.csv"),
                    parse_dates=["last_sale_date"],
                    dtype={"zip_final": str, "schednum": str})
    zhvi = pd.read_csv(os.path.join(DATA, "zhvi_zip_allhomes_raw.csv"),
                       dtype={"RegionName": str}, low_memory=False)
    date_cols = [c for c in zhvi.columns if c[0].isdigit()]
    dzips = sorted(P.zip_final.dropna().unique())
    z = zhvi[(zhvi.State == "CO") & (zhvi.RegionName.isin(dzips))]
    zmap = {d["RegionName"]: {c[:7]: d[c] for c in date_cols}
            for d in z.to_dict("records")}

    def ratio(row):
        if pd.isna(row.last_sale_date) or not row.zip_final:
            return np.nan
        s = zmap.get(row.zip_final)
        if s is None:
            return np.nan
        a = s.get(row.last_sale_date.strftime("%Y-%m"))
        b = s.get("2026-10")
        if not a or not b or pd.isna(a) or pd.isna(b):
            return np.nan
        return b / a

    P["value_ratio_oct2026"] = P.apply(ratio, axis=1)
    P["underwater_index"] = P.value_ratio_oct2026 < 1.0
    out = P[["schednum", "PROP_CLASS", "UNITS", "NBHD_1_CN", "zip_final",
             "last_sale_date", "last_sale_price", "last_sale_year",
             "n_market_sales", "value_ratio_oct2026", "underwater_index"]].rename(
        columns={"NBHD_1_CN": "neighborhood", "zip_final": "zip"})
    path = os.path.join(LAYERS, NAME + ".parquet")
    out.to_parquet(path, index=False)

    prov = {
        "layer": NAME,
        "created": "2026-12-02",
        "created_by": "denver-bought-at-the-peak-brief-2026-12-02 (code/deposit_layer.py)",
        "rows": int(len(out)),
        "definition": "One row per Denver home parcel (characteristics PROP_CLASS in SINGLE FAMILY RESIDENCE, CONDOMINIUMS, ALL OTHERS RESIDENTIAL; UNITS >= 1). last_sale_* is the parcel's most recent priced market sale in the assessor sales layer (is_market_sale, price known, 2015 to 2026). value_ratio_oct2026 is ZHVI ZIP (all homes, smoothed, seasonally adjusted) for October 2026 divided by ZHVI for the purchase month; underwater_index is value_ratio_oct2026 < 1.",
        "join_rates": {
            "zip_assignment": float(P.zip_final.notna().mean()),
            "purchasers_with_ratio": int(out.value_ratio_oct2026.notna().sum()),
            "purchasers_total": int((P.n_market_sales > 0).sum()),
        },
        "sources": [
            "stack/denver/layers/sales_clean.parquet (snapshot 2026-12-01)",
            "stack/denver/layers/characteristics_clean.parquet (snapshot 2026-12-01)",
            "Zillow ZHVI ZIP all homes SA (package data/zhvi_zip_allhomes_raw.csv)",
            "ZIP geography: denver-rents-by-neighborhood-brief-2026-12-02 data/parcel_zip_assignments.csv",
        ],
    }
    with open(os.path.join(LAYERS, NAME + ".provenance.json"), "w") as f:
        json.dump(prov, f, indent=1)
    print("deposited", path, len(out), "rows")


if __name__ == "__main__":
    main()

"""Extract the warehouse layers this brief uses, into package data files.

Sources (locality stack warehouse, snapshot 2026-12-01):
- layers/characteristics_clean.parquet (owner population: residential home parcels)
- layers/sales_clean.parquet (purchase record: market sales 2015 to 2026)
- layers/parcels_clean.parquet (built-in control: the assessor's own last-sale fields)
- denver-rents-by-neighborhood package data/parcel_zip_assignments.csv
  (the same geographic ZIP assignment the rents brief published: ZCTA
  point-in-polygon primary, assessor situs ZIP fallback; reused so the
  two briefs share one geography)

Outputs:
- data/parcel_purchases.csv: one row per home parcel with its most recent
  market sale (if any), its purchase cohort fields, and the control fields.
- data/repeat_sales.csv: parcels bought at market in 2021-2022 and resold
  at market in 2024-2026 (realized peak-buyer outcomes).
- data/extract_log.json: row counts and join rates at every step.
"""
import hashlib
import json
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
STACK = os.path.join(
    HERE, "..", "..", "stack", "denver", "layers"
)
RENTS_PKG = os.path.join(HERE, "..", "..", "denver-rents-by-neighborhood-brief-2026-12-02", "data")

HOME_CLASSES = ["SINGLE FAMILY RESIDENCE", "CONDOMINIUMS", "ALL OTHERS RESIDENTIAL"]


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    log = {"warehouse_snapshot": "2026-12-01", "steps": {}}

    char_path = os.path.join(STACK, "characteristics_clean.parquet")
    sales_path = os.path.join(STACK, "sales_clean.parquet")
    parcels_path = os.path.join(STACK, "parcels_clean.parquet")
    for p in (char_path, sales_path, parcels_path):
        log.setdefault("layer_sha256", {})[os.path.basename(p)] = sha(p)

    char = pd.read_parquet(char_path)
    log["steps"]["characteristics_rows"] = int(len(char))
    assert char.schednum.is_unique, "characteristics schednum not unique"

    homes = char[
        char.PROP_CLASS.isin(HOME_CLASSES) & (char.UNITS >= 1)
    ][["schednum", "PROP_CLASS", "D_CLASS_CN", "UNITS", "NBHD_1_CN", "year_built"]].copy()
    log["steps"]["home_parcels"] = int(len(homes))
    log["steps"]["home_parcels_by_class"] = {
        k: int(v) for k, v in homes.PROP_CLASS.value_counts().items()
    }

    zipa = pd.read_csv(
        os.path.join(RENTS_PKG, "parcel_zip_assignments.csv"), dtype=str
    )[["schednum", "zip_final"]]
    homes = homes.merge(zipa, on="schednum", how="left")
    log["steps"]["homes_with_zip"] = int(homes.zip_final.notna().sum())
    log["steps"]["homes_zip_join_rate"] = float(homes.zip_final.notna().mean())

    sales = pd.read_parquet(sales_path)
    log["steps"]["sales_rows"] = int(len(sales))
    mkt = sales[
        sales.is_market_sale & sales.price_known & sales.sale_date_valid
        & (sales.SALE_PRICE > 0)
    ].copy()
    log["steps"]["market_sales_priced"] = int(len(mkt))
    mkt = mkt.sort_values(["schednum", "sale_date"])
    last = mkt.groupby("schednum").tail(1)[
        ["schednum", "sale_date", "SALE_PRICE", "SALE_YEAR"]
    ].rename(columns={
        "sale_date": "last_sale_date", "SALE_PRICE": "last_sale_price",
        "SALE_YEAR": "last_sale_year",
    })
    counts = mkt.groupby("schednum").size().rename("n_market_sales")
    homes = homes.merge(last, on="schednum", how="left").merge(
        counts, on="schednum", how="left"
    )
    homes["n_market_sales"] = homes.n_market_sales.fillna(0).astype(int)
    log["steps"]["homes_with_market_sale_2015plus"] = int(
        (homes.n_market_sales > 0).sum()
    )

    # Built-in control: the parcels layer's own last-sale fields.
    par = pd.read_parquet(parcels_path)[["schednum", "SALE_YEAR", "SALE_PRICE"]]
    par = par.rename(columns={
        "SALE_YEAR": "parcels_sale_year", "SALE_PRICE": "parcels_sale_price",
    })
    homes = homes.merge(par, on="schednum", how="left")
    both = homes[homes.last_sale_year.notna() & homes.parcels_sale_year.notna()]
    agree = (both.last_sale_year == both.parcels_sale_year).mean()
    log["steps"]["control_parcels_both_sources"] = int(len(both))
    log["steps"]["control_last_sale_year_agreement"] = float(agree)

    homes.to_csv(os.path.join(DATA, "parcel_purchases.csv"), index=False)

    # Repeat sales: bought at market in 2021-2022, resold at market in 2024-2026.
    m = mkt[mkt.schednum.isin(set(homes.schednum))].copy()
    buys = m[(m.sale_date >= "2021-01-01") & (m.sale_date <= "2022-12-31")]
    sells = m[(m.sale_date >= "2024-01-01") & (m.sale_date <= "2026-12-31")]
    pairs = []
    sells_by = {k: g for k, g in sells.groupby("schednum")}
    for sched, g in buys.groupby("schednum"):
        if sched not in sells_by:
            continue
        b = g.sort_values("sale_date").iloc[-1]  # latest peak-window purchase
        s = sells_by[sched].sort_values("sale_date")
        s = s[s.sale_date > b.sale_date]
        if len(s) == 0:
            continue
        s = s.iloc[0]  # first resale after the purchase
        pairs.append({
            "schednum": sched,
            "buy_date": b.sale_date, "buy_price": b.SALE_PRICE,
            "sell_date": s.sale_date, "sell_price": s.SALE_PRICE,
        })
    rep = pd.DataFrame(pairs)
    if len(rep):
        rep["change_pct"] = (rep.sell_price / rep.buy_price - 1.0) * 100.0
        rep["hold_months"] = (
            (rep.sell_date - rep.buy_date).dt.days / 30.4375
        ).round(1)
    rep.to_csv(os.path.join(DATA, "repeat_sales.csv"), index=False)
    log["steps"]["repeat_sale_pairs"] = int(len(rep))

    with open(os.path.join(DATA, "extract_log.json"), "w") as f:
        json.dump(log, f, indent=1)
    print(json.dumps(log["steps"], indent=1))


if __name__ == "__main__":
    main()

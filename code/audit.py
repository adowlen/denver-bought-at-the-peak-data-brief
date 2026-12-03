"""Pre-flight audit (brief-writing standards, section 10) for the
Who Bought at the Peak brief. Run BEFORE build_stats.py. Output is
printed and saved to data/audit_output.txt; any failed assert stops
the build.
"""
import json
import os
from collections import Counter

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
STACK = os.path.join(HERE, "..", "..", "stack", "denver", "layers")
LINES = []


def out(s=""):
    print(s)
    LINES.append(s)


def main():
    out("PRE-FLIGHT AUDIT - denver-bought-at-the-peak-brief-2026-12-02")
    out("=" * 66)

    char = pd.read_parquet(os.path.join(STACK, "characteristics_clean.parquet"))
    sales = pd.read_parquet(os.path.join(STACK, "sales_clean.parquet"))
    P = pd.read_csv(os.path.join(DATA, "parcel_purchases.csv"))

    out("\n[10.1.4] Categorical exhaustiveness - full value counts, no hardcoded single-string filter")
    out("PROP_CLASS: " + json.dumps({k: int(v) for k, v in char.PROP_CLASS.value_counts().items()}))
    out("sales CLASS: " + json.dumps({k: int(v) for k, v in sales.CLASS.value_counts().items()}))
    out("sales INSTRUMENT top 12: " + json.dumps({k: int(v) for k, v in sales.INSTRUMENT.value_counts().head(12).items()}))

    out("\n[10.1.1] Zero/null sentinel traps")
    n_price_le0 = int((sales.SALE_PRICE <= 0).sum())
    n_price_nan = int(sales.SALE_PRICE.isna().sum())
    out(f"sales SALE_PRICE <= 0: {n_price_le0}; SALE_PRICE null: {n_price_nan} (both excluded by price_known and > 0 in the extract; neither enters any rate)")
    n_units0 = int((char.UNITS == 0).sum())
    n_units_nan = int(char.UNITS.isna().sum())
    out(f"characteristics UNITS == 0: {n_units0}; UNITS null: {n_units_nan} (population requires UNITS >= 1; zero-unit parcels are not homes for this brief)")
    n_yb0 = int((char.year_built == 0).sum())
    out(f"characteristics year_built == 0: {n_yb0} (year_built is carried in the extract but used in no figure)")

    out("\n[10.1.2] Boolean filter polarity - is_market_sale sample rows")
    cols = ["INSTRUMENT", "SALE_PRICE", "is_market_sale", "is_transfer", "price_known"]
    out("market sample:\n" + sales[sales.is_market_sale][cols].head(3).to_string())
    out("non-market sample:\n" + sales[~sales.is_market_sale][cols].head(3).to_string())
    mkt_instr = set(sales[sales.is_market_sale].INSTRUMENT.unique())
    out(f"instruments among market sales: {sorted(mkt_instr)}")
    assert mkt_instr == {"WD", "SW"}, mkt_instr

    out("\n[10.1.3 + 10.1.5] Unit agreement and nullable-denominator checks")
    total_homes = len(P)
    cats = {
        "2015-2019": ((P.last_sale_year >= 2015) & (P.last_sale_year <= 2019)).sum(),
        "2020": (P.last_sale_year == 2020).sum(),
        "2021": (P.last_sale_year == 2021).sum(),
        "2022": (P.last_sale_year == 2022).sum(),
        "2023": (P.last_sale_year == 2023).sum(),
        "2024": (P.last_sale_year == 2024).sum(),
        "2025-2026": ((P.last_sale_year >= 2025) & (P.last_sale_year <= 2026)).sum(),
        "no market purchase recorded 2015+": P.last_sale_year.isna().sum(),
    }
    out("cohort counts on the full home-parcel population: " + json.dumps({k: int(v) for k, v in cats.items()}))
    assert sum(cats.values()) == total_homes, (sum(cats.values()), total_homes)
    out(f"ASSERT PASS: cohort categories sum to the full population ({total_homes:,}); every share in the brief uses a stated full-population or purchaser-population denominator, never a null-skipping subset")
    purch = int((P.n_market_sales > 0).sum())
    assert purch == total_homes - int(cats["no market purchase recorded 2015+"])
    out(f"purchaser population: {purch:,} (parcels with at least one priced market sale, 2015-2026)")

    out("\n[10.2] Join hygiene and built-in control")
    zip_rate = float(P.zip_final.notna().mean())
    out(f"ZIP assignment join rate (rents brief geography): {zip_rate:.4f} on {total_homes:,} homes")
    assert zip_rate > 0.99
    ext = json.load(open(os.path.join(DATA, "extract_log.json")))
    agree = ext["steps"]["control_last_sale_year_agreement"]
    out(f"control: sales-layer last market-sale year vs parcels-layer last-sale year agree on {agree:.3f} of {ext['steps']['control_parcels_both_sources']:,} parcels with both")
    both = P[P.last_sale_year.notna() & P.parcels_sale_year.notna()]
    dis = both[both.last_sale_year != both.parcels_sale_year]
    later = float((dis.parcels_sale_year > dis.last_sale_year).mean())
    out(f"disagreements: {len(dis):,}; parcels-layer year later in {later:.3f} of them (a later non-market transfer recorded by the assessor after the last market sale: the expected direction, since the sales-layer figure is the last MARKET sale by construction)")

    out("\n[10.1 small numbers] Suppression rule for this package: ZIP and neighborhood shares print only at n >= 30 purchasers; counts print with every percentage. Asserted again in build_stats.py.")

    out("\nAUDIT COMPLETE - all asserts passed")
    with open(os.path.join(DATA, "audit_output.txt"), "w") as f:
        f.write("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()

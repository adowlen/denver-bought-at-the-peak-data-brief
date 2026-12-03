"""Build every figure the Who Bought at the Peak brief prints.

Inputs (package data/): parcel_purchases.csv, repeat_sales.csv,
zhvi_zip_allhomes_raw.csv, zhvi_county_allhomes_raw.csv,
census_county_popest2024_raw.csv, cde_enrollment_state.json,
extract_log.json; the warehouse sales layer (neighborhood price
windows and seasonality); the parent rents brief's archived ZORI metro
pull (price-to-rent line).

Outputs: stats.json, cohort_table.csv, analogue_by_zip.csv,
analogue_by_neighborhood.csv, county_table.csv,
neighborhood_price_windows.csv.
"""
import json
import math
import os

import numpy as np
import pandas as pd


def spearman(x, y):
    """Spearman rank correlation with a normal-approximation p-value.

    Implemented directly (no scipy in this environment: the system
    scipy build is binary-incompatible with the venv numpy). Ranks use
    average ranks for ties; p from the t approximation with n-2 df via
    the incomplete beta function in numpy-independent form: for the
    small n used here (8 counties) the printed p is indicative only and
    the brief leans on the ranking itself.
    """
    x = pd.Series(x, dtype=float)
    y = pd.Series(y, dtype=float)
    rx, ry = x.rank(), y.rank()
    rho = float(np.corrcoef(rx, ry)[0, 1])
    n = len(x)
    if n < 4 or abs(rho) >= 1:
        return rho, float("nan")
    t = rho * np.sqrt((n - 2) / (1 - rho ** 2))
    # two-sided p from Student t with n-2 df, via the regularized
    # incomplete beta function (continued fraction, Numerical Recipes).
    def betacf(a, b, xx):
        qab, qap, qam = a + b, a + 1.0, a - 1.0
        c, d = 1.0, 1.0 - qab * xx / qap
        d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
        h = d
        for m in range(1, 200):
            m2 = 2 * m
            aa = m * (b - m) * xx / ((qam + m2) * (a + m2))
            d = 1.0 + aa * d
            d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
            c = 1.0 + aa / c
            c = c if abs(c) > 1e-300 else 1e-300
            h *= d * c
            aa = -(a + m) * (qab + m) * xx / ((a + m2) * (qap + m2))
            d = 1.0 + aa * d
            d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
            c = 1.0 + aa / c
            c = c if abs(c) > 1e-300 else 1e-300
            delta = d * c
            h *= delta
            if abs(delta - 1.0) < 3e-7:
                break
        return h

    def betai(a, b, xx):
        if xx <= 0:
            return 0.0
        if xx >= 1:
            return 1.0
        lbeta = (math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
                 + a * np.log(xx) + b * np.log(1.0 - xx))
        bt = np.exp(lbeta)
        if xx < (a + 1.0) / (a + b + 2.0):
            return bt * betacf(a, b, xx) / a
        return 1.0 - bt * betacf(b, a, 1.0 - xx) / b

    df = n - 2
    xx = df / (df + t * t)
    p = float(betai(df / 2.0, 0.5, xx))
    return rho, p

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
STACK = os.path.join(HERE, "..", "..", "stack", "denver", "layers")
PARENT_DATA = os.path.join(HERE, "..", "..", "denver-rents-brief-2026-12-02", "data")

LATEST = "2026-10-31"
PARCL = {  # as published in the Dec 2, 2026 post's PARCL map; cited, not verified.
    # Only the seven counties the post's map labels with values. Mesa and
    # Larimer carry no PARCL figure in the post and are comparison
    # counties only.
    "Denver": 21.5, "Arapahoe": 19.2, "El Paso": 18.4, "Douglas": 15.8,
    "Pueblo": 13.6, "Weld": 12.3, "Boulder": 10.7,
}
COUNTIES = ["Denver", "Arapahoe", "Douglas", "El Paso", "Pueblo",
            "Boulder", "Weld", "Mesa", "Larimer"]


def pct(x):
    return round(float(x) * 100, 1)


def cohort_of(year):
    if pd.isna(year):
        return "no market purchase recorded 2015+"
    y = int(year)
    if y <= 2019:
        return "2015-2019"
    if y >= 2025:
        return "2025-2026"
    return str(y)


def main():
    S = {}

    # ---------- Denver owner cohorts ----------
    P = pd.read_csv(os.path.join(DATA, "parcel_purchases.csv"),
                    parse_dates=["last_sale_date"],
                    dtype={"zip_final": str, "schednum": str})
    total_homes = len(P)
    purch = P[P.n_market_sales > 0].copy()
    purch["cohort"] = purch.last_sale_year.map(cohort_of)
    P["cohort"] = P.last_sale_year.map(cohort_of)

    cohort_rows = []
    order = ["2015-2019", "2020", "2021", "2022", "2023", "2024", "2025-2026",
             "no market purchase recorded 2015+"]
    for c in order:
        n = int((P.cohort == c).sum())
        cohort_rows.append({
            "cohort": c, "parcels": n,
            "share_of_homes_pct": pct(n / total_homes),
            "share_of_purchasers_pct": (
                pct(n / len(purch)) if c != "no market purchase recorded 2015+" else None
            ),
        })
    S["homes_total"] = int(total_homes)
    S["purchasers_total"] = int(len(purch))
    S["cohort_table"] = cohort_rows
    n_2020_2022 = int(((purch.last_sale_year >= 2020) & (purch.last_sale_year <= 2022)).sum())
    n_2021_2022 = int(((purch.last_sale_year >= 2021) & (purch.last_sale_year <= 2022)).sum())
    S["cohort_2020_2022"] = {"parcels": n_2020_2022,
                             "share_of_purchasers_pct": pct(n_2020_2022 / len(purch)),
                             "share_of_homes_pct": pct(n_2020_2022 / total_homes)}
    S["cohort_2021_2022"] = {"parcels": n_2021_2022,
                             "share_of_purchasers_pct": pct(n_2021_2022 / len(purch)),
                             "share_of_homes_pct": pct(n_2021_2022 / total_homes)}
    nopurch = P[P.n_market_sales == 0]
    dated_pre2015 = int(((nopurch.parcels_sale_year < 2015) | nopurch.parcels_sale_year.isna()).sum())
    S["no_purchase_group"] = {
        "parcels": int(len(nopurch)),
        "share_dated_before_2015_or_undated_by_assessor_pct": pct(dated_pre2015 / len(nopurch)),
    }

    # ---------- Underwater analogue (estimate) ----------
    zhvi = pd.read_csv(os.path.join(DATA, "zhvi_zip_allhomes_raw.csv"),
                       dtype={"RegionName": str}, low_memory=False)
    date_cols = [c for c in zhvi.columns if c[0].isdigit()]
    assert date_cols[-1] == LATEST, date_cols[-1]
    dzips = sorted(P.zip_final.dropna().unique())
    z = zhvi[(zhvi.State == "CO") & (zhvi.RegionName.isin(dzips))].copy()
    assert len(z) == len(dzips), (len(z), len(dzips))
    zmap = {}
    for d in z.to_dict("records"):
        zmap[d["RegionName"]] = {c[:7]: d[c] for c in date_cols}
    purch["buy_month"] = purch.last_sale_date.dt.strftime("%Y-%m")
    ratios, missing = [], 0
    for r in purch.itertuples():
        series = zmap.get(r.zip_final)
        if series is None:
            ratios.append(np.nan); missing += 1; continue
        v_buy, v_now = series.get(r.buy_month), series.get(LATEST[:7])
        if not v_buy or not v_now or pd.isna(v_buy) or pd.isna(v_now):
            ratios.append(np.nan); missing += 1; continue
        ratios.append(v_now / v_buy)
    purch["value_ratio"] = ratios
    S["analogue_missing_zhvi"] = int(missing)
    valid = purch[purch.value_ratio.notna()].copy()
    S["analogue_population"] = int(len(valid))
    valid["underwater"] = valid.value_ratio < 1.0

    def share(df):
        if len(df) == 0:
            return {"n": 0, "underwater_n": 0, "underwater_share_pct": None,
                    "median_ratio": None, "share_under_5pct": None,
                    "share_under_10pct": None}
        return {"n": int(len(df)), "underwater_n": int(df.underwater.sum()),
                "underwater_share_pct": pct(df.underwater.mean()),
                "median_ratio": round(float(df.value_ratio.median()), 3),
                "share_under_5pct": pct((df.value_ratio < 0.95).mean()),
                "share_under_10pct": pct((df.value_ratio < 0.90).mean())}

    S["analogue_all_purchasers"] = share(valid)
    S["analogue_by_cohort"] = {}
    for label, lo, hi in [("2015-2019", 2015, 2019), ("2020", 2020, 2020),
                          ("2021", 2021, 2021), ("2022", 2022, 2022),
                          ("2023", 2023, 2023), ("2024", 2024, 2024),
                          ("2025-2026", 2025, 2026)]:
        S["analogue_by_cohort"][label] = share(
            valid[(valid.last_sale_year >= lo) & (valid.last_sale_year <= hi)])
    S["analogue_2020_2022"] = share(valid[(valid.last_sale_year >= 2020) & (valid.last_sale_year <= 2022)])
    S["analogue_2021_2022"] = share(valid[(valid.last_sale_year >= 2021) & (valid.last_sale_year <= 2022)])
    S["analogue_2023_plus"] = share(valid[valid.last_sale_year >= 2023])
    S["analogue_control_pre2020"] = share(valid[valid.last_sale_year <= 2019])
    S["analogue_est_underwater_owners"] = int(valid.underwater.sum())

    zip_rows = []
    for zipcode, g in valid.groupby("zip_final"):
        if len(g) >= 30:
            s = share(g)
            zip_rows.append({"zip": zipcode, **s,
                             "median_ratio": round(float(g.value_ratio.median()), 3)})
    zip_rows.sort(key=lambda r: -r["underwater_share_pct"])
    pd.DataFrame(zip_rows).to_csv(os.path.join(DATA, "analogue_by_zip.csv"), index=False)
    S["analogue_zip_top5"] = zip_rows[:5]
    S["analogue_zip_bottom5"] = zip_rows[-5:]

    nb_rows = []
    for nb, g in valid.groupby("NBHD_1_CN"):
        if len(g) >= 30:
            s = share(g)
            nb_rows.append({"neighborhood": nb, **s})
    nb_rows.sort(key=lambda r: -r["underwater_share_pct"])
    pd.DataFrame(nb_rows).to_csv(os.path.join(DATA, "analogue_by_neighborhood.csv"), index=False)
    S["analogue_neighborhood_top5"] = nb_rows[:5]
    S["analogue_neighborhood_bottom5"] = nb_rows[-5:]

    # ---------- Repeat sales (realized outcomes for peak buyers who resold) ----------
    R = pd.read_csv(os.path.join(DATA, "repeat_sales.csv"), parse_dates=["buy_date", "sell_date"])
    S["repeat_sales"] = {
        "pairs": int(len(R)),
        "median_change_pct": round(float(R.change_pct.median()), 1),
        "share_below_purchase_pct": pct((R.change_pct < 0).mean()),
        "median_hold_months": round(float(R.hold_months.median()), 1),
        "buy_2021": {"n": int((R.buy_date.dt.year == 2021).sum()),
                     "median_change_pct": round(float(R[R.buy_date.dt.year == 2021].change_pct.median()), 1),
                     "share_below_purchase_pct": pct((R[R.buy_date.dt.year == 2021].change_pct < 0).mean())},
        "buy_2022": {"n": int((R.buy_date.dt.year == 2022).sum()),
                     "median_change_pct": round(float(R[R.buy_date.dt.year == 2022].change_pct.median()), 1),
                     "share_below_purchase_pct": pct((R[R.buy_date.dt.year == 2022].change_pct < 0).mean())},
    }

    # ---------- County ZHVI: run-up, peak, peak-to-latest ----------
    cz = pd.read_csv(os.path.join(DATA, "zhvi_county_allhomes_raw.csv"), low_memory=False)
    cdates = [c for c in cz.columns if c[0].isdigit()]
    county_rows = []
    for county in COUNTIES:
        row = cz[(cz.State == "CO") & (cz.RegionName == f"{county} County")]
        assert len(row) == 1, county
        row = row.iloc[0]
        series = pd.Series({c: row[c] for c in cdates})
        series.index = pd.to_datetime(series.index)
        window = series[(series.index >= "2020-01-01") & (series.index <= LATEST)]
        peak_month = window.idxmax()
        v2020 = float(series[pd.Timestamp("2020-01-31")])
        vpeak = float(window.max())
        vnow = float(series[pd.Timestamp(LATEST)])
        county_rows.append({
            "county": county,
            "zhvi_jan_2020": round(v2020),
            "peak_month": peak_month.strftime("%Y-%m"),
            "zhvi_peak": round(vpeak),
            "zhvi_latest": round(vnow),
            "runup_jan2020_to_peak_pct": pct(vpeak / v2020 - 1),
            "peak_to_latest_pct": pct(vnow / vpeak - 1),
            "parcl_listing_share_pct": PARCL.get(county),
        })
    cdf = pd.DataFrame(county_rows)
    cdf.to_csv(os.path.join(DATA, "county_table.csv"), index=False)
    S["county_table"] = county_rows
    both = cdf[cdf.parcl_listing_share_pct.notna()]
    rho_fall, p_fall = spearman(both.parcl_listing_share_pct, -both.peak_to_latest_pct)
    rho_run, p_run = spearman(both.parcl_listing_share_pct, both.runup_jan2020_to_peak_pct)
    S["ranking_tests"] = {
        "counties_with_parcl": int(len(both)),
        "spearman_parcl_vs_peak_decline": {"rho": round(float(rho_fall), 2), "p": round(float(p_fall), 3)},
        "spearman_parcl_vs_runup": {"rho": round(float(rho_run), 2), "p": round(float(p_run), 3)},
    }

    # ---------- Census population ----------
    cen = pd.read_csv(os.path.join(DATA, "census_county_popest2024_raw.csv"), encoding="latin1")
    cen = cen[(cen.STNAME == "Colorado") & (cen.COUNTY != 0)]
    pop_rows = []
    for county in COUNTIES:
        r = cen[cen.CTYNAME == f"{county} County"]
        assert len(r) == 1, county
        r = r.iloc[0]
        pop_rows.append({
            "county": county,
            "pop_base_2020": int(r.ESTIMATESBASE2020),
            "pop_2024": int(r.POPESTIMATE2024),
            "growth_pct": pct(r.POPESTIMATE2024 / r.ESTIMATESBASE2020 - 1),
        })
    state = cen[cen.CTYNAME == "Colorado"].iloc[0] if (cen.CTYNAME == "Colorado").any() else None
    co_total_base = int(cen.ESTIMATESBASE2020.sum())
    co_total_2024 = int(cen.POPESTIMATE2024.sum())
    S["population"] = {"counties": pop_rows,
                        "colorado_growth_pct": pct(co_total_2024 / co_total_base - 1),
                        "colorado_base_2020": co_total_base, "colorado_2024": co_total_2024}
    for pr in pop_rows:
        for cr in S["county_table"]:
            if cr["county"] == pr["county"]:
                cr["pop_growth_2020_2024_pct"] = pr["growth_pct"]
    rho_pop, p_pop = spearman(
        [c["parcl_listing_share_pct"] for c in S["county_table"] if c.get("parcl_listing_share_pct")],
        [c["pop_growth_2020_2024_pct"] for c in S["county_table"] if c.get("parcl_listing_share_pct")],
    )
    S["ranking_tests"]["spearman_parcl_vs_pop_growth"] = {"rho": round(float(rho_pop), 2), "p": round(float(p_pop), 3)}

    # ---------- Enrollment (CDE state level; district level not retrievable) ----------
    S["enrollment"] = json.load(open(os.path.join(DATA, "cde_enrollment_state.json")))
    m = S["enrollment"]["state_pk12_membership"]
    S["enrollment"]["change_fall2022_to_fall2025_pct"] = pct(m["fall_2025"] / m["fall_2022"] - 1)

    # ---------- Price to rent (Denver) ----------
    zhvi_den = cz[(cz.State == "CO") & (cz.RegionName == "Denver County")].iloc[0]
    zori = pd.read_csv(os.path.join(PARENT_DATA, "zori_allhomes_raw.csv"), low_memory=False)
    metro = zori[(zori.RegionType == "msa") & (zori.RegionName == "Denver, CO")].iloc[0]
    def price_rent(month):
        value = float(zhvi_den[month])
        rent = float(metro[month])
        return {"zhvi": round(value), "zori_monthly": round(rent, 2),
                "price_to_annual_rent": round(value / (rent * 12), 1),
                "gross_yield_pct": round(100 * rent * 12 / value, 2)}
    S["price_to_rent"] = {"oct_2019": price_rent("2019-10-31"), "oct_2026": price_rent("2026-10-31"),
                          "note": "ZHVI Denver County over ZORI Denver metro all-homes; two modeled indexes, Denver area only"}

    # ---------- Neighborhood median price windows + seasonality (sales layer) ----------
    sales = pd.read_parquet(os.path.join(STACK, "sales_clean.parquet"))
    home_ids = set(P.schednum)
    hs = sales[sales.is_market_sale & sales.price_known & sales.sale_date_valid
               & (sales.SALE_PRICE > 0) & sales.schednum.isin(home_ids)].copy()
    peak = hs[(hs.sale_date >= "2021-01-01") & (hs.sale_date <= "2022-12-31")]
    recent = hs[(hs.sale_date >= "2025-01-01") & (hs.sale_date <= "2026-11-29")]
    rows = []
    for nb in sorted(set(peak.NBHD_1_CN) & set(recent.NBHD_1_CN)):
        a, b = peak[peak.NBHD_1_CN == nb], recent[recent.NBHD_1_CN == nb]
        if len(a) >= 30 and len(b) >= 30:
            rows.append({"neighborhood": nb, "n_peak_window": int(len(a)),
                         "median_price_2021_2022": int(a.SALE_PRICE.median()),
                         "n_recent": int(len(b)), "median_price_2025_2026": int(b.SALE_PRICE.median()),
                         "change_pct": pct(b.SALE_PRICE.median() / a.SALE_PRICE.median() - 1)})
    ndf = pd.DataFrame(rows).sort_values("change_pct")
    ndf.to_csv(os.path.join(DATA, "neighborhood_price_windows.csv"), index=False)
    S["neighborhood_price_windows"] = {
        "neighborhoods_reported": int(len(ndf)),
        "median_change_pct": round(float(ndf.change_pct.median()), 1),
        "steepest_declines": ndf.head(3).to_dict("records"),
        "largest_gains": ndf.tail(3).to_dict("records"),
        "citywide_median_2021_2022": int(peak.SALE_PRICE.median()),
        "citywide_median_2025_2026": int(recent.SALE_PRICE.median()),
        "citywide_change_pct": pct(recent.SALE_PRICE.median() / peak.SALE_PRICE.median() - 1),
    }

    seas_years = [2017, 2018, 2019, 2023, 2024, 2025]
    seas = hs[hs.sale_date.dt.year.isin(seas_years)].copy()
    year_med = seas.groupby(seas.sale_date.dt.year).SALE_PRICE.median()
    seas["rel"] = seas.SALE_PRICE / seas.sale_date.dt.year.map(year_med)
    by_month = seas.groupby(seas.sale_date.dt.month).rel.median()
    counts = seas.groupby(seas.sale_date.dt.month).size()
    nov_dec = seas[seas.sale_date.dt.month.isin([11, 12])]
    jun_jul = seas[seas.sale_date.dt.month.isin([6, 7])]
    S["seasonality_sales"] = {
        "years_pooled": seas_years,
        "median_price_index_by_month": {str(int(k)): round(float(v), 3) for k, v in by_month.items()},
        "nov_dec_index": round(float(nov_dec.rel.median()), 3),
        "jun_jul_index": round(float(jun_jul.rel.median()), 3),
        "sales_in_nov_dec_share_pct": pct(counts[[11, 12]].sum() / counts.sum()),
        "basis": "Denver home market sales, price relative to the same year's median; the two-month indices are pooled medians over both months' sales; transaction prices, not asking prices",
    }
    pd.DataFrame({
        "month": [int(k) for k in by_month.index],
        "sales": [int(counts[k]) for k in by_month.index],
        "median_price_index": [round(float(v), 4) for v in by_month.values],
    }).to_csv(os.path.join(DATA, "seasonality_monthly.csv"), index=False)

    assert sum(r["parcels"] for r in cohort_rows) == total_homes, (
        sum(r["parcels"] for r in cohort_rows), total_homes)
    with open(os.path.join(DATA, "..", "stats.json"), "w") as f:
        json.dump(S, f, indent=1)
    pd.DataFrame(cohort_rows).to_csv(os.path.join(DATA, "cohort_table.csv"), index=False)
    print(json.dumps({k: S[k] for k in ["cohort_2020_2022", "cohort_2021_2022",
                                        "analogue_all_purchasers", "analogue_2020_2022",
                                        "analogue_2021_2022", "analogue_control_pre2020",
                                        "ranking_tests"]}, indent=1))
    print("stats.json written")


if __name__ == "__main__":
    main()

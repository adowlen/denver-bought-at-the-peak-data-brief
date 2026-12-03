"""Independent recomputation of the headline figures, standard library
only, written separately from build_stats.py. Run from the package root:
python3 code/verify_independent.py. Prints PASS/FAIL per figure and
exits nonzero on any failure.
"""
import csv
import json
import math
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(HERE, "..")
DATA = os.path.join(PKG, "data")
STATS = json.load(open(os.path.join(PKG, "stats.json")))
FAIL = []


def check(name, got, want, tol):
    if isinstance(got, str) or isinstance(want, str):
        ok = got == want
    else:
        ok = got is not None and want is not None and abs(got - want) <= tol
    print(("PASS" if ok else "FAIL"), name, "got", got, "want", want)
    if not ok:
        FAIL.append(name)


def pct(x):
    return round(x * 100, 1)


# ---- cohorts and analogue from the extract CSV + raw ZHVI ZIP ----
zhvi = {}
with open(os.path.join(DATA, "zhvi_zip_allhomes_raw.csv"), newline="") as f:
    rd = csv.DictReader(f)
    datecols = [c for c in rd.fieldnames if c[0].isdigit()]
    for row in rd:
        if row["State"] == "CO":
            zhvi[row["RegionName"]] = {c[:7]: row[c] for c in datecols}

n_homes = 0
n_purch = 0
cohort_counts = {}
uw = {"all": [0, 0], "2021_2022": [0, 0], "2020_2022": [0, 0],
      "pre2020": [0, 0], "y2022": [0, 0], "2023plus": [0, 0]}
with open(os.path.join(DATA, "parcel_purchases.csv"), newline="") as f:
    for row in csv.DictReader(f):
        n_homes += 1
        if int(row["n_market_sales"]) == 0:
            cohort_counts["none"] = cohort_counts.get("none", 0) + 1
            continue
        n_purch += 1
        year = int(float(row["last_sale_year"]))
        series = zhvi.get(row["zip_final"])
        if series is None:
            continue
        buy = series.get(row["last_sale_date"][:7])
        now = series.get("2026-10")
        if not buy or not now:
            continue
        ratio = float(now) / float(buy)
        under = ratio < 1.0
        def bump(key):
            uw[key][1] += 1
            uw[key][0] += 1 if under else 0
        bump("all")
        if 2021 <= year <= 2022:
            bump("2021_2022")
        if 2020 <= year <= 2022:
            bump("2020_2022")
        if year <= 2019:
            bump("pre2020")
        if year == 2022:
            bump("y2022")
        if year >= 2023:
            bump("2023plus")

check("homes_total", n_homes, STATS["homes_total"], 0)
check("purchasers_total", n_purch, STATS["purchasers_total"], 0)

# ---- every cohort_table row, recomputed from the extract ----
year_counts = {}
none_count = 0
with open(os.path.join(DATA, "parcel_purchases.csv"), newline="") as f:
    for row in csv.DictReader(f):
        if int(row["n_market_sales"]) == 0:
            none_count += 1
        else:
            y = int(float(row["last_sale_year"]))
            year_counts[y] = year_counts.get(y, 0) + 1

def range_count(lo, hi):
    return sum(v for y, v in year_counts.items() if lo <= y <= hi)

RANGES = {"2015-2019": (2015, 2019), "2020": (2020, 2020), "2021": (2021, 2021),
          "2022": (2022, 2022), "2023": (2023, 2023), "2024": (2024, 2024),
          "2025-2026": (2025, 2026)}
for entry in STATS["cohort_table"]:
    label = entry["cohort"]
    if label == "no market purchase recorded 2015+":
        check("cohort row none parcels", none_count, entry["parcels"], 0)
        continue
    lo, hi = RANGES[label]
    n = range_count(lo, hi)
    check(f"cohort row {label} parcels", n, entry["parcels"], 0)
    check(f"cohort row {label} share of purchasers",
          pct(n / n_purch), entry["share_of_purchasers_pct"], 0.11)
    check(f"cohort row {label} share of homes",
          pct(n / n_homes), entry["share_of_homes_pct"], 0.11)
check("cohort_2020_2022 share of purchasers",
      pct(uw["2020_2022"][1] and STATS["cohort_2020_2022"]["parcels"] / n_purch),
      STATS["cohort_2020_2022"]["share_of_purchasers_pct"], 0.11)
check("analogue all purchasers", pct(uw["all"][0] / uw["all"][1]),
      STATS["analogue_all_purchasers"]["underwater_share_pct"], 0.11)
check("analogue 2021-2022", pct(uw["2021_2022"][0] / uw["2021_2022"][1]),
      STATS["analogue_2021_2022"]["underwater_share_pct"], 0.11)
check("analogue 2022", pct(uw["y2022"][0] / uw["y2022"][1]),
      STATS["analogue_by_cohort"]["2022"]["underwater_share_pct"], 0.11)
check("analogue control pre-2020", pct(uw["pre2020"][0] / uw["pre2020"][1]),
      STATS["analogue_control_pre2020"]["underwater_share_pct"], 0.11)
check("analogue 2023+", pct(uw["2023plus"][0] / uw["2023plus"][1]),
      STATS["analogue_2023_plus"]["underwater_share_pct"], 0.11)

# ---- county ZHVI from the raw county file ----
with open(os.path.join(DATA, "zhvi_county_allhomes_raw.csv"), newline="") as f:
    rd = csv.DictReader(f)
    datecols = [c for c in rd.fieldnames if c[0].isdigit()]
    counties = {}
    for row in rd:
        if row["State"] == "CO":
            counties[row["RegionName"]] = row
for entry in STATS["county_table"]:
    row = counties[entry["county"] + " County"]
    window = [(c, float(row[c])) for c in datecols
              if "2020-01-31" <= c <= "2026-10-31" and row[c] not in ("", None)]
    peak_c, peak_v = max(window, key=lambda t: t[1])
    v2020 = float(row["2020-01-31"])
    vnow = float(row["2026-10-31"])
    check(f"{entry['county']} run-up", pct(peak_v / v2020 - 1), entry["runup_jan2020_to_peak_pct"], 0.11)
    check(f"{entry['county']} peak-to-latest", pct(vnow / peak_v - 1), entry["peak_to_latest_pct"], 0.11)
    check(f"{entry['county']} peak month", peak_c[:7], entry["peak_month"], 0)

# ---- Spearman on the seven PARCL counties, recomputed from the CSV table ----
def ranks(vals):
    order = sorted(range(len(vals)), key=lambda i: vals[i])
    r = [0.0] * len(vals)
    i = 0
    while i < len(vals):
        j = i
        while j + 1 < len(vals) and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r

tab = [e for e in STATS["county_table"] if e["parcl_listing_share_pct"]]
rx = ranks([e["parcl_listing_share_pct"] for e in tab])
ry = ranks([-e["peak_to_latest_pct"] for e in tab])
mx, my = statistics.mean(rx), statistics.mean(ry)
rho = (sum((a - mx) * (b - my) for a, b in zip(rx, ry))
       / math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)))
check("spearman parcl vs decline", round(rho, 2),
      STATS["ranking_tests"]["spearman_parcl_vs_peak_decline"]["rho"], 0.011)

# ---- census growth ----
with open(os.path.join(DATA, "census_county_popest2024_raw.csv"), newline="", encoding="latin1") as f:
    cen = {(r["STNAME"], r["CTYNAME"]): r for r in csv.DictReader(f)}
for entry in STATS["population"]["counties"]:
    r = cen[("Colorado", entry["county"] + " County")]
    check(f"{entry['county']} pop growth",
          pct(int(r["POPESTIMATE2024"]) / int(r["ESTIMATESBASE2020"]) - 1),
          entry["growth_pct"], 0.11)

# ---- repeat sales ----
changes = []
with open(os.path.join(DATA, "repeat_sales.csv"), newline="") as f:
    for row in csv.DictReader(f):
        changes.append(float(row["change_pct"]))
check("repeat pairs", len(changes), STATS["repeat_sales"]["pairs"], 0)
check("repeat median change", round(statistics.median(changes), 1),
      STATS["repeat_sales"]["median_change_pct"], 0.11)
check("repeat share below", pct(sum(1 for c in changes if c < 0) / len(changes)),
      STATS["repeat_sales"]["share_below_purchase_pct"], 0.11)

print("\nRESULT:", "ALL PASS" if not FAIL else f"FAILURES: {FAIL}")
sys.exit(1 if FAIL else 0)

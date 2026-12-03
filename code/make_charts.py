"""Charts for the Who Bought at the Peak brief (2026-12-02).

Every value plotted comes from stats.json or the CSVs build_stats.py
wrote from it. Charts:
1. charts/cohort_underwater.png: share of purchasers under water on the
   ZIP index, by purchase cohort, with the pre-2020 control cohort.
2. charts/county_scatter.png: PARCL listing share against the ZHVI
   peak-to-latest fall for the seven counties the post labels.
3. charts/zip_ranked.png: Denver ZIPs ranked by the owner analogue.
"""
import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(HERE, "..")
STEEL = "#38618c"
AMBER = "#e8a33d"
GREY = "#6b7280"


def main():
    stats = json.load(open(os.path.join(PKG, "stats.json")))

    # 1. Cohort bars
    labels = ["2015-2019", "2020", "2021", "2022", "2023", "2024", "2025-2026"]
    vals = [stats["analogue_by_cohort"][c]["underwater_share_pct"] for c in labels]
    ns = [stats["analogue_by_cohort"][c]["n"] for c in labels]
    colors = [GREY if c in ("2015-2019", "2020") else STEEL for c in labels]
    fig, ax = plt.subplots(figsize=(9, 5.2))
    bars = ax.bar(labels, vals, color=colors, zorder=3)
    for b, v, n in zip(bars, vals, ns):
        ax.annotate(f"{v:.1f}%", (b.get_x() + b.get_width() / 2, v + 2),
                    ha="center", fontsize=10, color="#111827")
        ax.annotate(f"n={n:,}", (b.get_x() + b.get_width() / 2, 4),
                    ha="center", fontsize=8.5, color="white")
    ax.set_ylim(0, 108)
    ax.set_ylabel("Purchasers under water on the ZIP index (%)")
    ax.set_title("Under water by purchase year, Denver home purchasers\n"
                 "Grey bars bought before the 2020-2022 run-up (control cohorts)",
                 fontsize=11)
    ax.grid(axis="y", color="#e5e7eb", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(PKG, "charts", "cohort_underwater.png"), dpi=160)
    plt.close(fig)

    # 2. County scatter
    tab = pd.DataFrame(stats["county_table"])
    tab = tab[tab.parcl_listing_share_pct.notna()].copy()
    tab["fall"] = -tab.peak_to_latest_pct
    fig, ax = plt.subplots(figsize=(9, 5.6))
    ax.scatter(tab.fall, tab.parcl_listing_share_pct, s=56, color=STEEL, zorder=3)
    for r in tab.itertuples():
        ax.annotate(r.county, (r.fall, r.parcl_listing_share_pct),
                    textcoords="offset points", xytext=(7, 6), fontsize=10, color="#111827")
    rho = stats["ranking_tests"]["spearman_parcl_vs_peak_decline"]["rho"]
    ax.annotate(f"Spearman rho = {rho:.2f} (7 counties)",
                xy=(0.03, 0.94), xycoords="axes fraction", fontsize=10, color=GREY)
    ax.set_xlabel("ZHVI fall from peak to October 2026 (%)")
    ax.set_ylabel("Listings asking below purchase price (%, PARCL)")
    ax.set_title("Counties that fell furthest from peak post the highest\n"
                 "shares of listings asking below purchase price", fontsize=11)
    ax.grid(color="#e5e7eb", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(PKG, "charts", "county_scatter.png"), dpi=160)
    plt.close(fig)

    # 3. ZIP ranked bars
    z = pd.read_csv(os.path.join(PKG, "data", "analogue_by_zip.csv"), dtype={"zip": str})
    z = z.sort_values("underwater_share_pct")
    fig, ax = plt.subplots(figsize=(9, max(5.2, 0.34 * len(z))))
    ax.barh(z.zip, z.underwater_share_pct, color=STEEL, zorder=3)
    for i, r in enumerate(z.itertuples()):
        ax.annotate(f"{r.underwater_share_pct:.1f}%  (n={r.n:,})",
                    (r.underwater_share_pct + 1.2, i), va="center", fontsize=8.5, color="#111827")
    ax.set_xlim(0, 100)
    ax.set_xlabel("Purchasers under water on the ZIP index (%)")
    ax.set_title("Owner analogue by Denver ZIP code (purchasers since 2015)", fontsize=11)
    ax.grid(axis="x", color="#e5e7eb", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(PKG, "charts", "zip_ranked.png"), dpi=160)
    plt.close(fig)
    print("charts written")


if __name__ == "__main__":
    main()

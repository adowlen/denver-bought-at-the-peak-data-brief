"""Pull public source files for the Who Bought at the Peak brief (2026-12-02).

Downloads, into ../data/:
- Zillow ZHVI, ZIP level, all homes (sfr + condo), smoothed, seasonally adjusted
- Zillow ZHVI, county level, all homes, smoothed, seasonally adjusted
- CDE pupil membership trend by LEA (pulled by pull_cde.py; the seasonality note uses the Denver sales record itself)
- US Census Bureau county population estimates, 2024 vintage (all counties; filtered later)
Writes data/pull_log.json with hashes and provenance.
"""
import hashlib
import io
import json
import os
import zipfile
from datetime import datetime, timezone

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
os.makedirs(DATA, exist_ok=True)

FILES = [
    (
        "zhvi_zip_allhomes_raw.csv",
        "https://files.zillowstatic.com/research/public_csvs/zhvi/Zip_zhvi_uc_sfrcondo_tier_0.33_0.67_sm_sa_month.csv",
        "plain csv (the .zip form of this file returns 403/404 as of 2026-12-02)",
    ),
    (
        "zhvi_county_allhomes_raw.csv",
        "https://files.zillowstatic.com/research/public_csvs/zhvi/County_zhvi_uc_sfrcondo_tier_0.33_0.67_sm_sa_month.csv",
        "plain csv (the .zip form of this file returns 403/404 as of 2026-12-02)",
    ),
    (
        "census_county_popest2024_raw.csv",
        "https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/counties/totals/co-est2024-alldata.csv",
        "plain csv, all US counties",
    ),
]


def fetch(url):
    r = requests.get(url, timeout=300, headers={"User-Agent": "MachineReadable/1.0"})
    r.raise_for_status()
    return r.content


def main():
    log = {
        "package": "denver-bought-at-the-peak-brief-2026-12-02",
        "pulled_at_utc": datetime.now(timezone.utc).isoformat(),
        "files": [],
    }
    for out_name, url, note in FILES:
        raw = fetch(url)
        member = None
        if url.endswith(".zip"):
            zf = zipfile.ZipFile(io.BytesIO(raw))
            names = [n for n in zf.namelist() if n.endswith(".csv")]
            assert len(names) == 1, names
            member = names[0]
            raw = zf.read(member)
        path = os.path.join(DATA, out_name)
        with open(path, "wb") as f:
            f.write(raw)
        entry = {
            "path": f"data/{out_name}",
            "url": url,
            "bytes": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "note": note,
        }
        if member:
            entry["zip_member"] = member
        log["files"].append(entry)
        print(out_name, len(raw), entry["sha256"][:12])
    with open(os.path.join(DATA, "pull_log.json"), "w") as f:
        json.dump(log, f, indent=1)
    print("pull_log.json written")


if __name__ == "__main__":
    main()

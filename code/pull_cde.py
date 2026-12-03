"""Record the CDE pupil membership figures used by this brief.

The Colorado Department of Education's LEA-level XLSX downloads
(cde.state.co.us/cdereval/pupilcurrent) block scripted access from this
machine (403 / connection reset on every route tried 2026-12-02: direct
requests, curl with browser headers, the ed.cde.state.co.us host). The
district-level enrollment test therefore could not be run in this build
and is recorded as a data gap in the brief and reviewer notes.

What IS used, read directly from CDE's own published pages on
2026-12-02 and recorded verbatim here:
- CDE Pupil Membership Statistics page: statewide PK-12 membership,
  fall 2022 (882,933), fall 2023 (881,464), fall 2024 (881,065),
  fall 2025 (870,793).
- CDE news release, January 13, 2026 (fall 2025 October count):
  total 870,793, down 1.2 percent from fall 2024; CDE attributes the
  trend to a declining school-aged population and, citing the Colorado
  State Demography Office, a declining number of births statewide
  across the last two decades; CDE states Colorado's trends mirror
  national declines in PK-12 enrollment.

This script writes those figures to data/cde_enrollment_state.json so
the build consumes a recorded file, not a memory.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

RECORD = {
    "source": "Colorado Department of Education, Pupil Membership Statistics page and January 13, 2026 enrollment news release (fall 2025 October count), read 2026-12-02",
    "state_pk12_membership": {
        "fall_2022": 882933,
        "fall_2023": 881464,
        "fall_2024": 881065,
        "fall_2025": 870793,
    },
    "fall_2025_change_pct_vs_2024": -1.2,
    "cde_stated_drivers": [
        "declining school-aged population (CDE, Jan 13 2026 release)",
        "declining number of births statewide across the last two decades (Colorado State Demography Office, cited by CDE)",
        "Colorado trends mirror national declines in PK-12 enrollment (CDE)",
    ],
    "district_level_status": "NOT RETRIEVED: CDE LEA-level XLSX downloads block scripted access from this machine (403 / connection reset, 2026-12-02). District-level enrollment test not run; recorded as a data gap.",
}

if __name__ == "__main__":
    path = os.path.join(DATA, "cde_enrollment_state.json")
    with open(path, "w") as f:
        json.dump(RECORD, f, indent=1)
    print("wrote", path)

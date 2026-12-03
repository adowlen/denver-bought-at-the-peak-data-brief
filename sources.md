# Sources

Every dataset used, with the access route and the retrieval date. All
pulls were made on December 2, 2026 (Denver).

## City and County of Denver assessor records (locality stack warehouse)

- Route: the Machine Readable locality stack warehouse, refreshed
  December 1, 2026 (stack/denver/layers/), which republishes the
  Assessor's Office open data layers: sales (315,999 records),
  characteristics (213,030 records), parcels (240,578 records).
- Use: purchase cohorts (most recent priced market sale per home
  parcel), the built-in control (the parcels layer's own last-sale
  fields), repeat sales, neighborhood median price windows, and the
  seasonality shape. Layer SHA-256 hashes are recorded in
  data/extract_log.json.
- Geography: ZIP codes from the geographic assignment deposited with
  the Denver rents by neighborhood brief (Census 2020 ZCTA polygons,
  assessor situs ZIP fallback), reused unchanged; join rate 99.84
  percent of home parcels.

## Zillow ZHVI (typical home values)

- Route: Zillow Research public CSV downloads (files.zillowstatic.com),
  all homes (single family and condo), smoothed, seasonally adjusted.
  The seasonally adjusted files are the only ZHVI variant Zillow
  publishes at ZIP and county grain in its public CSV directory; no
  non-adjusted file exists at either grain (checked December 2, 2026).
- Files: Zip_zhvi_uc_sfrcondo_tier_0.33_0.67_sm_sa_month.csv
  (124,869,546 bytes, sha256 prefix 128c60be22bf) and
  County_zhvi_uc_sfrcondo_tier_0.33_0.67_sm_sa_month.csv
  (13,601,878 bytes, sha256 prefix 4e548afbc01d), monthly through
  October 31, 2026. Full hashes in data/pull_log.json.
- Use: the owner analogue (ZIP level), county run-ups, peaks, and
  peak-to-latest falls, and the price side of the price-to-rent line.

## Zillow ZORI (typical rents)

- Route: archived pull from the Denver rents brief package of the same
  day (denver-rents-brief-2026-12-02/data/zori_allhomes_raw.csv), all
  homes, smoothed, Denver metro series, through October 2026.
- Use: the rent side of the Denver price-to-rent line only.

## US Census Bureau county population estimates

- Route: CO-EST2024 alldata CSV from the Census Bureau's population
  estimates program (1,769,182 bytes, sha256 prefix abcc8720d669).
- Use: April 2020 estimates base against July 1, 2024 estimates for
  the nine counties in the county table and the Colorado total.

## Colorado Department of Education pupil membership

- Route: the department's Pupil Membership Statistics page and its
  January 13, 2026 news release (fall 2025 October count), read
  December 2, 2026; figures recorded verbatim in
  data/cde_enrollment_state.json by code/pull_cde.py.
- State PK-12 membership: fall 2022, 882,933; fall 2023, 881,464;
  fall 2024, 881,065; fall 2025, 870,793.
- Not retrieved: the department's LEA-level data files (the
  district-level enrollment test). The department's download routes
  refuse scripted access from this machine (403 responses and reset
  connections on every route tried on December 2, 2026). Recorded as
  a data gap in the brief and reviewer-notes.md.

## The posts under discussion

- Jason Lewris, post of December 2, 2026, sharing PARCL HQ's county
  map and figures (Denver 21.5 percent, Arapahoe 19.2, El Paso 18.4,
  Douglas 15.8, Pueblo 13.6, Weld 12.3, Boulder 10.7, Colorado 12.7,
  34,727 active listings, 52.1 percent with price cuts).
  https://x.com/jasonlewris/status/2128156998596530351
  PARCL's listing-level data is not public; the figures are cited as
  published, not verified. The map image's legend (1.1 percent low,
  15.8 percent high) is inconsistent with the county values printed on
  it, as noted in the capture; the brief uses the printed county
  values and the post's text.
- Matt Jones (@MattJonesAI), reply of December 2, 2026 (the
  demand-side account the brief checks).
  https://x.com/MattJonesAI/status/2128190007701856520

# Who Bought at the Peak: The Purchase Calendar Behind Denver's Underwater Listings

**Machine Readable · Denver, Colorado · December 2, 2026**

**One in five Denver listings is asking less than the seller paid for the home, the highest share among Colorado's large counties in a widely shared PARCL map. The assessor's sales record shows the calendar arithmetic behind it: a third of Denver owners who bought since 2015 bought in the three peak years, typical values have fallen since the 2022 peak and fell again through 2025 and 2026, and on a ZIP-level value index two in three of the 2021 and 2022 buyers paid more than their homes' typical value today.**

---

## The claim being checked

On December 2, 2026, a post by Jason Lewris shared a PARCL HQ map of Colorado counties: the share of active listings whose asking price sits below what the seller paid. The map puts Denver County at 21.5 percent, Arapahoe at 19.2 percent, El Paso at 18.4 percent, Douglas at 15.8 percent, Pueblo at 13.6 percent, Weld at 12.3 percent, and Boulder at 10.7 percent, with Colorado at 12.7 percent overall against an implied national rate near 7 percent. The post counts 34,727 active listings statewide, 52.1 percent of them with a price cut. PARCL's listing-level data is not public, so those figures are cited here as published, not verified.

The most-shared reply, by Matt Jones, attributes the pattern to demand: too little in-migration, rising taxes, a harder environment for landlords, and a cost of living that keeps younger families out, with school closures following falling enrollment. This brief tests a mechanical alternative first. A seller can only ask below the purchase price if the purchase price was high. The share PARCL measures should therefore be large wherever many current owners bought near the price peak and prices have since fallen, whatever demand is doing now. Denver's public records can measure both halves of that: who bought when, from the assessor's sales record, and how far typical values have moved, from Zillow's ZHVI index, its modeled estimate of a typical home's value. Throughout this brief, under water means only that a purchase price exceeds the current index estimate of the home's value; these records contain nothing about mortgage balances.

## Finding 1: A third of Denver's recent buyers bought in the three peak years

The City and County of Denver assessor's sales record, refreshed December 1, 2026, holds 315,999 sales back to 2015. Joined to the assessor's characteristics file, it covers 204,914 residential home parcels (single family homes and condominiums, plus 18 parcels in the assessor's all-others-residential class). Of those homes, 111,609 (54.5 percent) have a recorded market purchase between 2015 and 2026. The remaining 93,305 (45.5 percent) record no market purchase in that window; the assessor's own last-sale field dates 72.5 percent of them before 2015 or leaves them undated, so they are mostly long-held homes that cannot be peak purchases. The assessor field dates 7,899 of them to 2020 to 2022, but those records are non-market transfers with no market purchase price in the sales layer, so they cannot enter a below-purchase-price comparison either.

Among the 111,609 purchasers, the calendar is concentrated:

| Most recent market purchase | Homes | Share of purchasers |
|---|---|---|
| 2015 to 2019 | 38,244 | 34.3% |
| 2020 | 11,387 | 10.2% |
| 2021 | 13,648 | 12.2% |
| 2022 | 10,969 | 9.8% |
| 2023 | 8,698 | 7.8% |
| 2024 | 9,867 | 8.8% |
| 2025 to 2026 | 18,796 | 16.8% |

The 2020 to 2022 window holds 36,004 purchasers, 32.3 percent of everyone who bought in the twelve years the record covers, and 17.6 percent of all Denver homes. The two peak years alone, 2021 and 2022, hold 24,617 purchasers (22.1 percent). Any measure of sellers pricing below their purchase price starts from this pool.

## Finding 2: On the ZIP index, two in three 2021 and 2022 buyers are under water

To estimate how many of those owners paid more than their homes are typically worth today, each purchase is repriced with the ZHVI index for the home's ZIP code: estimated current value equals the purchase price multiplied by the index change between the purchase month and October 2026, the latest month Zillow publishes. An owner counts as under water when that ratio falls below 1, meaning the index estimate of the home's current value sits below what the owner paid. The term describes the price comparison only; it says nothing about any owner's mortgage balance, which these records do not contain. This is an index-based estimate among owners, not a listing share and not an appraisal: it assumes each home tracked its ZIP's typical value, and it is labeled an analogue wherever it is compared with PARCL's figure.

Among 111,237 purchasers with an index value at both dates, 47,706 (42.9 percent) are under water on that basis, equal to 23.3 percent of all Denver homes. The split by purchase year is the mechanical story in one table:

| Purchase year | Purchasers | Under water | Median value ratio | Under by 5% or more |
|---|---|---|---|---|
| 2015 to 2019 | 38,206 | 2.2% | 1.345 | 0.0% |
| 2020 | 11,371 | 4.6% | 1.168 | 0.3% |
| 2021 | 13,638 | 40.8% | 1.016 | 14.4% |
| 2022 | 10,960 | 97.1% | 0.901 | 84.1% |
| 2023 | 8,691 | 96.3% | 0.929 | 74.3% |
| 2024 | 9,840 | 95.1% | 0.932 | 72.0% |
| 2025 to 2026 | 18,531 | 66.9% | 0.990 | 11.9% |

The pre-2020 cohorts are the control: owners who bought before the run-up are under water 2.2 percent of the time, and effectively none of them by 5 percent or more, so the method does not manufacture underwater owners where the calendar says there should be few. The 2021 and 2022 cohorts together are under water 65.9 percent of the time (16,202 of 24,598 owners), though the two years differ sharply: 40.8 percent for 2021, when buyers entered at prices spread across the run-up, against 97.1 percent for 2022. The 2022 buyers are also the deepest: a median value ratio of 0.901, with 49.5 percent under by 10 percent or more.

The pattern extends past the peak years because the slide did not stop in 2023. Denver County ZHVI peaked in June 2022 at $597,850, moved sideways through 2023 and 2024, then fell through 2025 and into mid-2026, reaching $522,396 in June 2026, its lowest level since mid-2021, and stood at $524,678 in October 2026. Buyers of 2023 and 2024 bought into that slide and are about 95 percent under water on the index, though shallower than the 2022 cohort (median ratios near 0.93). Buyers of 2025 and 2026 are under water two times in three, but only 11.9 percent of them by 5 percent or more; most are within a few points of what they paid.

Geography inside Denver follows housing type more than neighborhood wealth. The highest under water shares are downtown and condo-dense: 83.2 percent of purchasers in 80203 (n = 3,130) and 76.7 percent in 80202 (n = 3,036), and at neighborhood level North Capitol Hill (81.8 percent, n = 439), the Commons (81.7 percent, n = 1,029), and Capitol Hill South (78.1 percent, n = 1,584). The lowest shares sit in the south-central single family ZIP codes: 6.7 percent in 80209 (n = 4,958), 27.1 percent in 80206 (n = 4,585), and 31.0 percent in 80210 (n = 6,620), where pre-2020 purchases dominate and the ZIP index fell least from its own peak (80209 down 4.6 percent from peak to October 2026, 80206 down 7.8 percent, 80210 down 7.6 percent, against falls of 20.0 percent in 80203 and 17.3 percent in 80202). The assessor's transaction medians tell a consistent story with a mix caveat: across 128 neighborhoods with at least 30 sales in both windows, the median sale price of 2025 and 2026 sits a median 2.5 percent below the 2021 and 2022 median, and the citywide median moved from $540,000 in the peak window to $525,000 in the recent window. Neighborhood medians mix changes in what sold with changes in value, so the brief leans on the index for levels and uses the medians only as a cross-check.

## Finding 3: PARCL's 21.5 percent sits inside the pool the calendar creates

PARCL's Denver figure is a share of listings: 21.5 percent of the homes currently for sale in the county are asking below what their sellers paid. The owner analogue is a share of owners, and the two are not the same measure; this brief does not present one as an estimate of the other. What the analogue establishes is the size of the pool the listings are drawn from. On the index, 47,706 Denver owners (42.9 percent of purchasers since 2015, and 23.3 percent of all Denver homes) paid more than their homes' typical value today, including 16,202 of the 2021 and 2022 buyers (65.9 percent of that cohort). Most owners are not selling in any given month, and a seller in that position can still ask at or above the purchase price; the post's own statewide figure, 52.1 percent of listings carrying a price cut, describes that adjustment in progress. Because listings are a selected subset of owners, neither figure bounds the other. On the one common population basis available, all Denver homes, the pool is 23.3 percent against PARCL's 21.5 percent of listings: the two are consistent in size, which is what the purchase calendar predicts, and the listing figure needs no additional force to arise from it.

The realized record is mixed in a way the selection predicts. Among 4,648 Denver homes bought at market prices in 2021 or 2022 and resold at market prices in 2024 to 2026, the median resale change is +4.5 percent, opposite in sign to the index median for the full cohort (0.963), while 37.0 percent resold below their purchase price, after a median hold of 41 months. Buyers of 2022 who resold sit at the hard end: a median change of 0.0 percent, with 49.8 percent below purchase. Owners resell when a price works, so this group is selected toward better outcomes than the full cohort the index describes; the brief reports both figures rather than splitting the difference.

## Finding 4: The county ranking tracks the fall from peak, not the run-up

If the purchase calendar drives the map, counties whose values fell furthest from their peak should post the highest PARCL shares. County ZHVI gives the run-up and the fall for the seven counties the post labels, plus two comparison counties it does not:

| County | ZHVI Jan 2020 | Peak | Run-up | Fall to Oct 2026 | PARCL share | Population growth 2020 to 2024 |
|---|---|---|---|---|---|---|
| Denver | $439,761 | Jun 2022 | +35.9% | -12.2% | 21.5% | +1.9% |
| Arapahoe | $393,464 | Jul 2022 | +40.6% | -10.0% | 19.2% | +1.8% |
| El Paso | $335,888 | Jul 2022 | +43.0% | -8.2% | 18.4% | +2.9% |
| Douglas | $521,125 | Jun 2022 | +44.8% | -8.4% | 15.8% | +10.1% |
| Pueblo | $197,799 | Jul 2022 | +52.3% | -7.6% | 13.6% | +1.0% |
| Weld | $380,186 | Jul 2022 | +37.9% | -7.7% | 12.3% | +12.4% |
| Boulder | $550,137 | Jun 2022 | +41.0% | -9.1% | 10.7% | -0.2% |
| Larimer | $414,236 | Jul 2022 | +36.0% | -3.8% | not in post | +4.3% |
| Mesa | $275,065 | Jun 2026 | +55.3% | -0.4% | not in post | +3.6% |

The ranking comparison is consistent with the calendar story and not decisive on its own. Across the seven labeled counties, the rank correlation between the PARCL share and the size of the fall from peak is +0.57 (Spearman rank correlation, where +1 would mean the two orderings match exactly; with only seven counties, an ordering gap this size would arise by chance about 18 percent of the time, so read it as a pattern that fits the calendar story, not a confirmed relationship). Denver and Arapahoe, the two deepest falls, hold the two highest shares, and Pueblo and Weld, the two shallowest falls, sit near the bottom. The same correlation against the size of the 2020 to 2022 run-up is -0.32: how high prices climbed does not order the map, how far they have come down does, which is what a purchase-price comparison should respond to. Boulder is the exception among the labeled counties, a 9.1 percent fall with the lowest labeled share (10.7 percent). This brief has purchase-cohort data only for Denver, so it cannot test whether Boulder's owners bought earlier or hold different housing stock; the exception stands unexplained by the data here, and it is reported rather than smoothed over. Mesa County is the timing control: the largest run-up in the set (+55.3 percent) but a peak that arrived in June 2026, so its values sit 0.4 percent below peak and there has been no time for a below-purchase listing pattern to form. Seven counties cannot carry a fitted claim, and none is made; the county pattern is supporting evidence for the Denver record in Findings 1 to 3, not a substitute for it.

## Finding 5: The demand forces, checked one by one

**In-migration and population.** Census county population estimates (2024 vintage) show no relationship between growth and the PARCL ranking (rank correlation +0.14, n = 7). The two fastest-growing counties in the set, Weld (+12.4 percent from April 2020 to July 2024) and Douglas (+10.1 percent), post mid-table shares of 12.3 and 15.8 percent. Slow-growing Boulder (-0.2 percent) posts the lowest labeled share. Whatever separates Denver's 21.5 percent from Boulder's 10.7 percent, the population growth rates of the last four years do not.

**Enrollment and families.** This is the one force the brief could not test at the level the claim needs. The district-level test planned here, fall 2019 against the latest fall for the anchor districts of the counties in Finding 4, could not be run: the Colorado Department of Education's district data files were not retrievable from this desk on December 2, 2026 (the download routes refuse scripted access), and no district figure is printed without the file behind it. What can be checked is the state pattern the claim would have to ride on. The department's published state totals show PK-12 membership of 882,933 in fall 2022, 881,464 in fall 2023, 881,065 in fall 2024, and 870,793 in fall 2025, a decline of 1.4 percent over the three years. In its January 2026 release, the department attributes the trend to a declining school-aged population and, citing the State Demography Office, a declining number of births statewide across two decades, and notes that Colorado's enrollment trends mirror national declines. The state totals establish a statewide decline, and its size (about 1 percent a year at its fastest, in fall 2025) is small next to the listing pattern it is asked to explain. State totals cannot show whether the decline is concentrated in the Denver-area districts or spread evenly across the state, and the district-level test that could answer that question was not run; the enrollment claim is therefore neither confirmed nor refuted as an explanation for the corridor pattern, and the gap is named rather than filled.

**Landlord economics.** The one price-to-rent line this series can compute, from the Denver rents brief published the same day, is flat. Denver County ZHVI divided by twelve months of metro ZORI rent gives a price-to-rent ratio of 23.4 in October 2019 and 23.2 in October 2026 (gross yields of 4.28 and 4.31 percent). Rents rose about as much as values across the full window, so the return per dollar of property value at metro-average rent is about where it stood in 2019. Costs that sit outside that ratio (property taxes, insurance, maintenance, and the regulatory costs Jones points to) are not in either index, and this brief does not measure them; the claim is neither confirmed nor refuted here, only bounded: it cannot work through the price-to-rent ratio, because the ratio did not move.

**Taxes.** No clean public series isolates the tax burden Jones describes at county level over this window, so the brief states that in one line and does not force a proxy.

## Finding 6: A December snapshot catches the soft season

PARCL's map is a snapshot of asking prices on December 2, and December is not a neutral month. In Denver's own sales record, pooling 2017 to 2019 and 2023 to 2025, the median transaction price in November and December runs at 1.010 times the year's median against 1.033 in June and July, a seasonal gap of about 2 points, and November and December together account for 15.8 percent of the year's sales. Those are transaction prices, not asking prices, and the adjustment sellers make between the two is exactly what a listing snapshot measures; the seasonal note bounds the snapshot rather than correcting it. A map drawn in June would likely show a smaller pattern. Whether it would show the same county ordering was not tested: this brief computes seasonality for Denver transaction prices only, not for asking prices by county.

## What this does not show

PARCL's listing-level data is not public. This brief cannot verify the 21.5 percent, reproduce PARCL's county assignment, or observe asking prices directly; it tests whether public records can produce a pattern of that size and ordering, and they can. The owner analogue is an estimate built on a modeled index: ZHVI tracks a ZIP code's typical value, and individual homes sell above and below it for condition, renovation, and negotiation reasons the index cannot see, so no individual Denver home is pronounced under water here. The analogue's level also depends on the index's own path; the repeat-sales record in Finding 3, which uses recorded prices only, shows a smaller share below purchase (37.0 percent) and a positive median change, so it supports the existence of a large below-purchase group but not the index's depth. Enrollment is checked at state level only, for the retrieval reason stated in Finding 5. Nothing here measures why any individual seller listed, and the brief makes no claim about where Denver prices go next.

## Methods

**Population and purchase.** Home parcels are characteristics rows with PROP_CLASS in SINGLE FAMILY RESIDENCE, CONDOMINIUMS, or ALL OTHERS RESIDENTIAL and UNITS of at least 1 (204,914 of 213,030 characteristics rows). A purchase is the most recent sales-layer row for the parcel flagged is_market_sale with a known positive price (203,791 such sales among 315,999 rows). A market sale, as flagged by the warehouse build, is a sales-layer row recorded with a warranty deed or special warranty deed instrument (WD or SW) and a known positive price; priced rows with other instruments are treated as transfers, and are mostly nominal (median $10), though 1,923 carry prices at market levels (GW, AF and CS instruments) and are excluded by this rule. ZIP codes use the geographic assignment published with the Denver rents by neighborhood brief (Census 2020 ZCTA polygons; the assessor situs ZIP as fallback), joined at 99.84 percent of homes. As a control, the assessor's own last-sale year in the parcels layer agrees with the sales layer's last market-sale year on 87.3 percent of the 111,462 parcels carrying both; in 80.2 percent of disagreements the parcels-layer year is later, the expected direction when a non-market transfer follows the last market sale.

**Analogue.** Estimated current value equals purchase price times ZHVI (ZIP level, all homes, smoothed, seasonally adjusted) for October 2026 divided by ZHVI for the purchase month. The analogue covers 111,237 of 111,609 purchasers (372 lack an index value at one of the two dates). The 372 are concentrated at the recent end: 265 bought in 2025 or 2026, including all 226 November 2026 purchasers, whose purchase month has no published ZHVI value; counting those 265 as all under water or as none moves the 2025 to 2026 cohort share only between 66.0 and 67.4 percent. Shares print with their counts; ZIP and neighborhood shares print only at 30 or more purchasers.

**Price to rent.** Denver County ZHVI divided by twelve times Denver metro ZORI (all homes, smoothed), October 2019 and October 2026. The two series cover different geographies (county values, metro rents), so the ratio is an area-level comparison, not a Denver-only yield.

**County values and population.** County ZHVI is the all-homes smoothed seasonally adjusted series; the peak is the maximum monthly value from January 2020 to October 2026. Population is the Census Bureau's county estimates, 2024 vintage, April 2020 estimates base against the July 1, 2024 estimate. Rank correlations are Spearman coefficients computed on the seven counties the post labels.

**Enrollment.** State totals are the Colorado Department of Education's published PK-12 membership figures, fall 2022 to fall 2025, read from the department's pupil membership page and its January 13, 2026 news release. District-level files could not be retrieved (see Finding 5).

**Seasonality.** Denver home market sales in 2017 to 2019 and 2023 to 2025, each sale's price divided by its year's median price, then the median ratio by calendar month. The boom years and the partial 2026 are excluded so the seasonal shape is read off ordinary years.

## Data and reproducibility

This package carries the full audit trail: code/pull_data.py, code/pull_cde.py, code/extract_warehouse.py, code/audit.py, code/build_stats.py, code/make_charts.py, and code/verify_independent.py (a standard-library recomputation of the headline figures, independent of the build code); the raw pulls and extracts under data/ (parcel_purchases.csv, repeat_sales.csv, cohort_table.csv, analogue_by_zip.csv, analogue_by_neighborhood.csv, county_table.csv, neighborhood_price_windows.csv, extract_log.json, audit_output.txt, pull_log.json, cde_enrollment_state.json); charts under charts/; and stats.json with every printed figure. The derived purchase-cohort table is deposited back into the locality stack warehouse as denver_purchase_cohorts_2026_12 with its provenance and join rates, per the stack build rule.

## Sources

- City and County of Denver, Assessor's Office, via the Machine Readable locality stack warehouse, snapshot of December 1, 2026: sales layer (315,999 records), characteristics layer (213,030 records), parcels layer (240,578 records). https://www.denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Department-of-Finance/Our-Administration/Assessor
- Zillow Research, ZHVI all homes (single family and condo), smoothed, seasonally adjusted, ZIP and county files, through October 31, 2026. https://www.zillow.com/research/data/
- Zillow Research, ZORI all homes, smoothed, Denver metro, through October 2026 (archived pull from the Denver rents brief, December 2, 2026).
- US Census Bureau, County Population Totals 2020 to 2024 (CO-EST2024-alldata), April 2020 estimates base and July 1, 2024 estimates. https://www.census.gov/programs-surveys/popest/data/data-sets.html
- Colorado Department of Education, Pupil Membership Statistics (statewide PK-12 membership, fall 2022 to fall 2025) and news release of January 13, 2026. https://www.cde.state.co.us/cdereval/pupilcurrent
- PARCL HQ figures and county map, as published in a post by Jason Lewris, December 2, 2026 (cited, not verified; listing-level data is not public). https://x.com/jasonlewris/status/2128156998596530351
- Reply by Matt Jones (@MattJonesAI), December 2, 2026 (the demand-side account this brief checks). https://x.com/MattJonesAI/status/2128190007701856520

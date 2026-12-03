# Reviewer notes - Who Bought at the Peak brief, 2026-12-02

## Thesis (recorded BEFORE the analysis, story gate section 13.1)

On December 2, 2026, a post by Jason Lewris on X, citing PARCL HQ listing data, reported that about one in five active listings in Denver County (21.5 percent) asks less than the seller paid, with Arapahoe at 19.2 percent, El Paso at 18.4 percent, Douglas at 15.8 percent and Pueblo at 13.6 percent, against a Colorado figure of 12.7 percent and a US rate about 5.6 points lower. A widely liked reply by Matt Jones (@MattJonesAI) attributed the pattern to weak in-migration demand, rising taxes, a worsening environment for landlords, and a cost of living that keeps younger families out, citing school closures from falling enrollment. This brief tests a mechanical explanation first: a listing can only ask below the purchase price if the seller bought high, so the map may be mostly a map of when and where people bought. The intended point a reader should be able to repeat: how much of the Front Range pattern the purchase calendar explains on public data, and which of the named forces the public numbers support, contradict, or cannot reach. The brief reports measured associations and labels every estimate an estimate. It assigns no cause beyond what the arithmetic shows.

Working expectations recorded in advance, so surprises are identifiable later: (a) Denver's owner stock will show a large 2020-2022 purchase cohort, and an index-based estimate of owners whose purchase price exceeds current typical value will land in the same range as PARCL's listing figure but below it, because listings over-represent recent buyers; (b) across the corridor counties, the PARCL ranking will track the 2020-2022 run-up and the peak-to-now fall in Zillow's county value index more closely than it tracks population growth or enrollment change; (c) enrollment declines will be real in several corridor districts but will also appear in comparison places with low PARCL shares, which would weaken the enrollment explanation as a corridor-specific story; (d) population growth 2020 to latest will be slower in Pueblo and El Paso than on the Front Range but not negative in the corridor counties, which would bound the weak-demand claim rather than confirm it.

## Series and definition decisions (recorded before results)

- Prompt figures: PARCL figures are reported as published in the December 2, 2026 post (Denver 21.5, Arapahoe 19.2, El Paso 18.4, Douglas 15.8, Pueblo 13.6, Weld 12.3, Boulder 10.7 percent; Colorado 12.7; 34,727 active listings; 52.1 percent with price cuts). Mesa: no value in the post as captured (an early build draft carried 3.2 from an unverified reading; removed before publication, see Surprises item 3). PARCL's listing-level data is not public; these figures are cited, not verified, and the brief says so wherever they appear.
- Owner population: residential home parcels on the Denver assessor roll (warehouse characteristics layer, snapshot 2026-12-01): PROP_CLASS in SINGLE FAMILY RESIDENCE, CONDOMINIUMS, ALL OTHERS RESIDENTIAL, with UNITS of 1 or more. One row per parcel (schednum is unique in the layer, checked).
- Purchase record: warehouse sales layer (snapshot 2026-12-01, sales recorded 2015 to 2026). A parcel's purchase is its most recent market sale (is_market_sale and price_known as flagged by the warehouse build, valid sale date). Owners whose parcels show no market sale in the layer are long-tenure or non-market-transfer owners for this file's window; the parcels layer's own last-sale year (which reaches back before 2015) is used as the built-in control and to date that group.
- Peak window: purchases from January 2020 through December 2022, with the 2021-2022 sub-window reported separately. The county index work will show where each county's value peak actually falls; if a county's peak falls outside 2022 the brief says so rather than forcing the window.
- Underwater analogue (estimate, labeled as such in every use): for each parcel with a recorded market purchase, estimated current value equals the purchase price scaled by the change in Zillow ZHVI (ZIP level, all homes, smoothed) between the purchase month and the latest ZHVI month (October 2026). A parcel counts as purchase price above current typical value when that ratio is below 1. This assumes each home tracked its ZIP index exactly; it is an index-based estimate of the PARCL concept among owners, not a measurement of any individual home, and not a listing share. Both the all-owner share and the share among owners who bought in 2020-2022 are reported, and the selection gap between owners and listings is stated, not smoothed over.
- Repeat-sales evidence: parcels with a market purchase in 2021-2022 and a later market sale in 2024-2026 give realized price changes for peak buyers who resold. This population is selected (only sellers appear) and the brief says so.
- County values: Zillow ZHVI at county level (all homes, smoothed, seasonally adjusted) for Denver, Arapahoe, Douglas, El Paso, Pueblo, Boulder, Weld, Mesa and Larimer. Run-up measured from January 2020 to the county's peak month; peak-to-latest through the latest published month. Rankings compared with the PARCL ranking on the seven counties where the post's map reports a value (Larimer and Mesa have no PARCL value in the post and are carried for the run-up table only).
- Enrollment: Colorado Department of Education fall pupil membership by school district, fall 2019 against the latest published fall, for the anchor districts of the corridor counties (Denver Public Schools; Cherry Creek 5, Aurora 28J and Littleton 6 for Arapahoe; Douglas County RE-1; Academy 20, Colorado Springs 11 and School District 49 for El Paso; Pueblo 60 for Pueblo) and the state total. Districts are not counties; the brief names them as district figures and does not restate them as county figures.
- Population: US Census Bureau county population estimates (2024 vintage file), April 2020 estimates base against July 2024 estimate, for the nine counties above.
- Landlord economics: Denver price-to-rent from ZHVI (Denver County) over ZORI (Denver metro, all homes, the parent rents brief's series), computed for October 2019 and October 2026, labeled Denver-only and a ratio of two modeled indexes. This is the only landlord-economics measure in the package; Jones's regulatory claims about landlording have no public series in this package and the brief does not grade them.
- Taxes: no clean public series isolates Jones's tax claim at county level in this package; the brief states that in one line rather than forcing a proxy.
- Seasonality: PARCL's figure is a December 2 snapshot of asking prices. As built, the note uses Denver assessor transaction prices (each sale's price relative to its year's median, pooling 2017 to 2019 and 2023 to 2025), not the ZHVI non-seasonally-adjusted series originally planned here (no such ZHVI file exists at county grain in Zillow's public directory, checked during the build); the change was made during the build and is recorded here after the fact, per the adversarial review.

## Layering admission test (section 3)

- Assessor sales layer: the only source that dates each current owner's purchase; without it there is no cohort picture. Claim it carries: the share of Denver owners who bought in each window.
- ZHVI ZIP: the only public typical-value series at ZIP grain; without it the underwater analogue cannot be computed by place.
- ZHVI county: the only series that puts the corridor counties on one basis; without it the cross-county ranking test cannot run.
- CDE enrollment: the only public series that tests the school-enrollment claim as stated.
- Census population estimates: the only public series that tests the demand claim at county grain.
- ZORI metro (reused from the parent brief's archived pull): carries the price-to-rent line only; if the ratio cannot be computed cleanly it is cut and the cut recorded.

## Exception flags (section 11.3)

- The brief responds to named individuals' public posts (Lewris; Jones). It names them as the source of the claims being checked, in the same way the parent brief named the mayor's post. No agency or official is named.
- First use of ZHVI in this series (ZIP and county grains), first use of CDE enrollment, first use of Census county population estimates. Flagged per section 11.3.
- Surprising-result risk is high by construction: the brief tests a mechanical explanation against a popular narrative one, and either result will be contested. The adversarial pass is briefed accordingly.
- The underwater analogue is an estimate built on an index assumption. It is the figure most likely to be misquoted as a measurement; the brief labels it in the headline paragraph, the methods, and the chart captions.

## Claims most likely to be challenged

- The analogue's level against PARCL's 21.5 percent. Defenses: the method is printed in full, the owner-vs-listing selection gap is stated in the same paragraph, and both the all-owner and recent-cohort shares are printed so a reader can see the range rather than a single dressed-up number.
- The 2015 start of the sales layer. Owners who bought before 2015 cannot be peak buyers, so the censoring works against the cohort story rather than for it; the parcels layer control dates that group and the brief reports its size.
- ZHVI as typical value. ZHVI is a modeled index of typical home value, not an appraisal of any parcel; the brief says so and never prints a parcel-level value.
- District enrollment as a county story. Districts cross county lines (Aurora sits in Arapahoe and Adams; District 49 in El Paso) and counties hold many districts; the brief reports anchor districts by name and the state total, and does not fabricate county enrollment.
- Correlation on seven counties. The ranking comparison is printed with its count and described as a ranking comparison, not a fitted relationship.

## Surprises (completed after analysis, 2026-12-02)

1. The owner analogue came in ABOVE the PARCL listing share, not below
   it (recorded expectation (a) was wrong on direction). 42.9 percent of
   Denver purchasers since 2015 are under water on the ZIP index,
   against PARCL's 21.5 percent of Denver listings asking below
   purchase. The two figures measure different populations (all owners
   vs current sellers) and different prices (an index estimate vs an
   asking price), and the gap between them is itself a finding: the
   pool of owners who could list below what they paid is roughly twice
   the share of listings that actually do.
2. The underwater pattern is not confined to the 2021-2022 cohort.
   Denver ZHVI slid through 2025 and into 2026 (county series: 559,421
   in January 2025 to 524,678 in October 2026, the lowest since early
   2021), so the 2023 and 2024 cohorts are also about 95 percent under
   water on the index, though shallower (median ratios 0.93) than the
   2022 cohort (0.90, with 49.5 percent under by 10 percent or more).
   The brief's framing widened accordingly: the purchase calendar sets
   the depth, and a four-year slide keeps adding cohorts.
3. The county ranking test weakened when Mesa County was removed from
   the PARCL table. An early draft of the build carried a Mesa PARCL
   value (3.2) that does not appear in the post as captured; it was
   removed before any figure was published, and the ranking test runs
   on the seven counties the post labels (Spearman rho 0.57, p 0.18:
   direction consistent with the cohort story, not decisive at n = 7).
   Boulder is the corridor exception: a 9.1 percent peak-to-latest fall
   with the lowest corridor PARCL share (10.7).
4. Population growth does not track the PARCL ranking at all
   (rho 0.14): the two fastest-growing counties in the set, Weld
   (+12.4 percent) and Douglas (+10.1 percent), post mid-table PARCL
   shares, and slow-growth Boulder posts the lowest corridor share.
5. Denver's price-to-rent ratio is essentially unchanged across the
   whole window (23.4 in October 2019, 23.2 in October 2026): whatever
   is squeezing Denver landlords, it is not visible in the price-to-rent
   ratio. Costs outside the ratio (taxes, insurance, maintenance) are
   not measured here.
6. Repeat sales cut against the index for 2022 buyers in an instructive
   way: 2022 buyers who resold in 2024-2026 realized a median change of
   0.0 percent with 49.8 percent below purchase, while the index puts
   97.1 percent of all 2022 buyers under water. Resellers are a
   selected group (owners sell when the price works), and the brief
   reports both figures with the selection stated.

## Incomplete checks

- District-level enrollment: CDE's LEA-level downloads block scripted
  access from this machine (403 / connection reset on every route tried
  2026-12-02). The enrollment section runs on CDE's published state
  totals (fall 2022 to fall 2025) and CDE's own stated drivers, and the
  brief names the district test as not run.

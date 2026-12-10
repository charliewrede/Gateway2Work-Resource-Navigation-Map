# Gateway2Work Colorado GIS Layers: Sources and Methods


**Every source link, layer by layer:** [SOURCE_LINKS.md](SOURCE_LINKS.md) (generated from the data by `scripts/make_source_links.py`).

Statewide GeoJSON layers for the 25 categories in TSRG's *Colorado Workforce Development Ecosystem: Proposed statewide GIS categories* (Gateway2Work). Built 2026-11-13.

**Totals:** 23 layers built (22 framework layers + project-added L26), **1,332 mapped locations**. L21 was removed on 2026-12-01 (covered by L1, L25, L10 and L2). L12 was retired on 2026-11-30 and its 3 sites moved into L14. L17 was removed on 2026-12-01, to be rebuilt.

> **The framework's own caveat applies:** *"This is a proposed classification framework, not a verified statewide inventory. Organization participation, service areas, and current program status should be confirmed before GIS publication."* Every record carries its source so it can be checked.

## How to answer "where did this point come from?"
1. **Click the point on the map.** Every feature has `source`, `source_url`, `retrieved` (date collected), and `geocode` (how its location was found). Many also have `verified` (the cross-check performed) and `status_note` (anything still to confirm).
2. **Open that layer's write-up** in `Data/sources/` (table below). It covers which statewide datasets were searched, what was used and why, every correction made, and the open questions.
3. **Re-run the build:** `python3 scripts/run_all.py` rebuilds every layer from its sources. Original downloads are kept in `Data/raw/`, and every geocoder answer is cached in `scripts/cache/geocode_cache.json`, so results are reproducible.

## Layers
| # | Category | File (`Data/…`) | Points | Statewide dataset? | Primary source | Write-up |
|---|---|---|---|---|---|---|
| 1 | Recovery-Friendly Employers | Recovery_Friendly_Employers.geojson | 151 | **Yes** | CO Recovery Friendly Workplace Initiative participant list (published sheet) | [01](sources/01_Recovery_Friendly_Employers.md) |
| 2 | Workforce Centers | Workforce_Centers.geojson | 44 | **Yes** (official CDLE list, copied by project staff 2026-11-24) | CDLE Workforce Centers contact list | [02](sources/02_Workforce_Centers.md) |
| 3 | Workforce Development Providers | Workforce_Development_Training_Providers.geojson | 95 | **Yes** | US DOL TrainingProviderResults.gov, Colorado WIOA ETPL (2024); cleaned and spot-checked 2026-12-09 (homepage websites, current college names, 1 closed site removed, 4 flagged) | [03](sources/03_Workforce_Development_Providers.md) |
| 4 | Substance Use Treatment & Mental Health | Substance_Use_and_Mental_Health_Treatment.geojson | 350 | **Yes** | SAMHSA FindTreatment.gov export API | [04](sources/04_Treatment_and_Mental_Health.md) |
| 5 | Community Corrections | Community_Corrections.geojson | 25 | **Yes** (official DCJ OCC list, copied by project staff 2026-11-24) | DCJ OCC Community Corrections Boards, Program & Specialized Programs page | [05](sources/05_Community_Corrections.md) |
| 6 | Jails | Jails.geojson | 54 | **Yes** (authoritative base, records 2016–19) | HIFLD Prison_Points (FEMA, 2022) + DCJ HB19-1297 county jail list + closure news | [06](sources/06_Jails.md) |
| 7 | Prisons | Prisons.geojson | 28 | **Yes** (authoritative base, records 2016–19) | HIFLD Prison_Points (FEMA, 2022), updated with CDOC list (Mar 2025), BOP feed, CoreCivic | [07](sources/07_Prisons.md) |
| 8 | IPS Agencies | IPS_Agencies.geojson | 11 | **Yes** (official BHA provider list, copied by project staff 2026-11-29) | BHA Individual Placement and Support page; addresses from provider sites and SAMHSA | [08](sources/08_IPS.md) |
| 9 | DVR Offices | DVR_Offices.geojson | 27 | **Yes** (official DVR field office list, copied by project staff 2026-11-29) | DVR Contact Us page, cross-checked with two other DVR office lists | [09](sources/09_DVR.md) |
| 10 | Reentry & Transitional Services | Reentry_and_Transitional_Services.geojson | 17 | Roster | WAGEES Community Partners (LCCL, CDOC intermediary) only | [10](sources/10_Reentry.md) |
| 11 | Probation & Parole Offices | Probation_and_Parole_Offices.geojson | 70 | Roster | Colorado Judicial Branch (64 county pages); CDOC Parole Offices page (copied by project staff 2026-11-30) | [11](sources/11_Probation_and_Parole.md) |
| 12 | Halfway Houses & Transitional Housing | *retired 2026-11-30* | — | — | Its 3 sites (BOP RRC, Bridge House Ready to Work ×2) moved to L14. State halfway houses are in L5 | [12](sources/12_Halfway_Houses.md) |
| 13 | Recovery Community Organizations | Recovery_Community_Organizations.geojson | 4 | No | Organization sites; CAPRSS; ARCO | [13](sources/13_Recovery_Community_Organizations.md) |
| 14 | Recovery Residences & Transitional Housing | Recovery_Residences.geojson | 24 (19 certified operators' offices + 5 transitional housing sites) | **Yes** (official ORH-C certified operator list, copied by project staff 2026-12-01) | ORH-C Certified Recovery Residence List (100 operators); offices from each operator's website, **no individual homes mapped**; full list in `Recovery_Residence_Operators.csv`; BOP RRC feed; WAGEES (Bridge House); 2-1-1 Colorado (RecoveryWorks, Providence Network) | [14](sources/14_Recovery_Residences.md) |
| 15 | Homelessness & Housing Services | Homelessness_and_Housing_Services.geojson | 93 | Directory (2-1-1 Colorado search results, copied by project staff 2026-12-01) | 2-1-1 Colorado (263 listings; DV, confidential and non-housing listings excluded); 4 regional anchors from provider websites | [15](sources/15_Homelessness.md) |
| 16 | Community Colleges & Technical Schools | Community_Colleges_and_Technical_Schools.geojson | 52 | **Yes** | NCES IPEDS 2024 directory | [16](sources/16_Community_Colleges_and_Technical_Schools.md) |
| 17 | Apprenticeship Programs | *removed 2026-12-01, to be rebuilt* | — | — | Was a copy of Layer 3's 9 apprenticeship providers (still on L3). Rebuild from CDLE State Apprenticeship Agency or apprenticeship.gov | [17](sources/17_Apprenticeship.md) |
| 18 | Adult Education & GED | Adult_Education_and_GED_Programs.geojson | 36 | **Yes** | CDE Adult Education Initiatives "Find a Program" map | [18](sources/18_Adult_Education.md) |
| 19 | Human Services Departments | Human_Services_Departments.geojson | 79 offices (64 counties + 2 tribes) | **Yes** (official CDHS county list, copied by project staff 2026-12-01) | CDHS "Contact your county human services department" | [19](sources/19_Human_Services.md) |
| 20 | Community & Faith-Based Orgs | Community_and_Faith_Based_Organizations.geojson | 13 | No | Role-based selection from verified L10/L15 records | [20](sources/20_Community_and_Faith_Based.md) |
| 21 | Staffing & Second-Chance Employers | *removed 2026-12-01* | — | No official list | Covered by L25 (social enterprises), L1 (recovery-friendly employers), L10 (WAGEES) and L2 (workforce centers) | [21](sources/21_Staffing_and_Second_Chance_REMOVED.md) |
| 22 | Legal Aid & Record Sealing | Legal_Aid_and_Record_Sealing.geojson | 12 | No | Colorado Legal Services office list | [22](sources/22_Legal_Aid.md) |
| 23 | Community Mental Health & Disability Employment | Community_Mental_Health_Providers.geojson | 17 | Roster | CBHC provider-by-county list + provider sites | [23](sources/23_Community_Mental_Health.md) |
| 24 | Veterans Services (all VA facilities) | Veterans_Employment_and_Reentry.geojson | 41 | **Yes** (VA's own pages, read 2026-12-01) | va.gov health care location lists (Eastern CO, Western CO, Cheyenne, New Mexico), Vet Center pages, Denver benefits office, cem.va.gov national cemeteries | [24](sources/24_Veterans.md) |
| 25 | Social Enterprises & Transitional Employment | Social_Enterprises_and_Transitional_Employment.geojson | 66 | Partial (Goodwill: **Yes**, own map) | All 59 Goodwill of Colorado locations (Goodwill's own map); ReHire Colorado partners (CDHS page, copied 2026-12-02): Catholic Charities Pueblo, CEO Denver & Colorado Springs; Bayaud, Women's Bean Project, Mile High WorkShop, Bridge House | [25](sources/25_Social_Enterprises.md) |
| 26 | Nonprofit Workforce Development Programs (added 2026-12-09) | Nonprofit_Workforce_Development_Programs.geojson | 23 | No (no statewide list) | 18 nonprofits (CrossPurpose, CWEE, Mi Casa, Work Options, refugee employment agencies, conservation corps, etc.); details from each organization's own website | [26](sources/26_Nonprofit_Workforce.md) |

## How locations were found (`geocode` property)
| Method | Count | Meaning |
|---|---|---|
| Source coordinates | 531 | Supplied by the dataset itself (SAMHSA, IPEDS, VA, BOP, Goodwill) or HIFLD facility-footprint centroids (prisons and jails, each checked against a Census geocode) |
| `census-rooftop` | 738 | U.S. Census Bureau geocoder, exact address match |
| `census-nonexact` | 2 | Census geocoder, best of several candidates |
| `osm-nominatim` | 39 | OpenStreetMap, matched the house number (used only when Census failed) |
| approximate | 20 | `osm-street-approx` (on the right street, no house number) and town or ZIP centers for places with no physical location |
| `manual` | 2 | Hand-set and explained in the write-up |

**Quality rules for OpenStreetMap results** (added after a spot-check found errors): city lookups must return a town, not the county of the same name; a match whose ZIP *and* city both disagree with the source is rejected; matches without a house number are labeled approximate.

## Popup fields added to every layer (`scripts/postprocess_county_and_accuracy.py`)
- **County:** assigned to every point from official **U.S. Census TIGERweb county boundaries** (point-in-polygon), replacing the mixed-source county values some layers had. Checked against the 235 earlier values: 4 differed, all explained (Aurora and Denver-mailing-address sites that are actually in Adams County; Gilpin probation's office is in Lakewood). Recovery-residence city summaries keep the Oxford House county.
- **Location Accuracy:** shown **only** on points whose location or address is uncertain (83 points): city/town/ZIP centers, street-level matches, hand-placed points, addresses from old, third-party or conflicting sources, workforce centers still at their 2022 address, and project-staff decisions (e.g., Absolute Caulking "verified by project staff"). Points without this field have a confirmed street address.

## Corrections made to source data (all documented in the write-ups)
- CBHC lists **Diversus and Solvista with swapped service areas**, so the providers' own clinic lists were used (L23).
- The RFW participant sheet's **County column is wrong** in places and wasn't used. One row had the unit number in the City column, and another listed Denver for a Golden ZIP (L1).
- CDE's adult education map has **two street typos** ("Caminio", "Illif") (L18).
- The Judicial Branch has a "Las Amimas" typo (L11). The WAGEES page has a "80150" ZIP typo for La Junta (L10).
- The ETPL file marks **out-of-state providers as Colorado**; they were excluded (L3).
- HIFLD Prison_Points (FEMA, item updated 2022-10-28) is the authoritative base for jails and prisons (L6/L7). Its Colorado records were validated 2019-12-20, so later changes come from newer official sources and are recorded on each point: 4 county jails closed, 1 opened, 3 prisons closed, 2 counties never operated jails.
- The 2017 community corrections list had **12+ changed or closed programs** (L5).

## Sources that couldn't be read automatically
Many colorado.gov sites (CDOC, DCJ, BHA, CDHS, CDLE, DVR, CWDC) and careeronestop.org return HTTP 403 to scripts. They were **not** circumvented: no browser impersonation, no staging copies, no API keys taken from web pages. Where a blocked page was the authoritative source, its content was read from search-engine copies and cited as such, or the gap is documented with a manual step to fill it. Since 2026-11-24, project staff have copied the official lists from several blocked pages by hand (CDLE workforce centers, DCJ community corrections, BHA IPS, DVR offices, CDOC parole offices). Each copy is saved unchanged in `Data/raw/` and parsed by the layer's build script. See [FOLLOW_UP.md](sources/FOLLOW_UP.md).

## Privacy choices
- **Recovery residences** are mapped only as counts per city, and no house addresses or resident contacts were stored.
- **Domestic violence shelters** were deliberately not mapped.
- A reentry program whose only public street address was an apartment unit (My Father's House) was not mapped.

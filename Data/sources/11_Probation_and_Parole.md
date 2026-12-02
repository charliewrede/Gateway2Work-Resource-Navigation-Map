# Layer 11 — Probation and Parole Offices

**Output:** `Data/Probation_and_Parole_Offices.geojson` (70 offices: 52 probation + 18 parole) · **Build script:** `scripts/build_11_probation_parole.py` · **Built:** 2026-11-13

## 1. Is there a statewide dataset?
No GIS dataset. Two official rosters:
- **Probation** is run by the **Colorado Judicial Branch** (by judicial district). coloradojudicial.gov has a probation location page for each county, with structured address fields.
- **Parole** is run by the **CDOC Division of Adult Parole**. CDOC's "Parole Offices" page (19 offices, Dec 2025) blocks automated access (403).

## 2. Probation: method
1. For each of the 64 counties, the script tried the two URL patterns the Judicial site uses (`/location/<county>-probation`, `/courts/trial-courts/<county>-county/<county>-county-probation`). **All 64 pages were found** and saved to `Data/raw/judicial/` (URL list in `found.json`).
2. Addresses were read from the page's **structured address markup** (`address-line1`, `address-line2`, `locality`, `postal-code`), not from free text. A first attempt that matched free text picked up a building-closure banner instead of the address. That bad attempt was discarded and its cache entries purged.
3. Cleaning: when line 1 was a building name ("Bent County Courthouse", "Montrose County Courts Building", "Woodland Park Professional Building", "Gunnison County Courthouse"), the street in line 2 was used. PO Boxes were dropped for geocoding. The Judicial page's typo "Las Amimas" was corrected to Las Animas.
4. Counties that share an office (e.g., Adams and Broomfield share 12200 Pecos St, Westminster) were merged into one point, with all counties in `counties_served`.
5. **Denver:** the county page lists only phone numbers. The address comes from the Judicial Branch "Denver Adult Probation" listing: 303 W Colfax Ave, 5th Floor (confirmed by the Denver DA's contact page).
6. **11 counties have no probation office of their own.** Their pages list only the district's chief probation officer. Baca, Cheyenne and Kiowa are served from **Prowers** (15th JD), and Hinsdale and Ouray from the **7th JD** offices; those are added to the host office's `counties_served`. Jackson, Mineral, Saguache, San Juan and Sedgwick are served by neighboring offices in their districts. **Otero (16th JD, La Junta)** has no address on its page: the district's chief probation officer is at 719-384-5973. **Add the La Junta office once its address is confirmed.**
7. Note: partway through, coloradojudicial.gov began returning 403 to this session (rate limiting after about 130 page requests). No further requests were made.

## 3. Parole: method (rebuilt 2026-11-30)
- **Source:** CDOC Division of Adult Parole, "Parole Offices" page, https://cdoc.colorado.gov/parole-and-re-entry-services/general-information/parole-offices. cdoc.colorado.gov blocks automated tools, so project staff copied the page on **2026-11-30**. The office listing is saved unchanged as **`Data/raw/cdoc_parole_offices_2026-11-30.txt`**; the leadership and unit staff list was left out. The build script reads it directly. Every feature has `verified` = "Official CDOC parole office list, copied from the CDOC page by project staff 2026-11-30".
- **Offices:** the page says there are **19**. **18 are mapped** at their street addresses, with phone, fax, office hours and manager. The Broadway (downtown Denver) office is at the Adult Parole Headquarters address, 940 Broadway. **West Denver** is named in the page's overview but has no address listed, so it isn't mapped. The Fugitive Apprehension Unit (236 Wyandot St) isn't a reporting office and isn't mapped.
- **Counties each office covers** are not on the CDOC page. They come from the WAGEES "Adult Parole Locations" page (https://wageesco.org/find-by-location/, Latino Coalition for Community Leadership, 2025), noted in `counties_served_source`.
- **Fixes** (in `corrections_note`):
  - **Montrose:** the page gives ZIP 81414, which is Cory; Aerotech Parkway is in Montrose, 81401, which is used to locate it.
  - **Cañon City:** the page gives 110 Main St, but a CDOC RESTORE page gives 121 Main St. The map uses 110.
- **Every parole popup** notes CDOC's instruction: if your parole agreement doesn't name an office, call CWISE at 1-800-426-9143.
- **What changed from 2026-11-13:** the earlier version had addresses for only 4 offices, and the other 14 were placed at city centers. Now all 18 are at street addresses. **Colorado Springs moved:** the old 888 Garden of the Gods Rd came from map listings and was wrong (it is the Center for Employment Opportunities office, Layer 25); CDOC gives 1150 Academy Park Loop, Suite 212. "Denver" is now "Denver (Broadway)".

## 4. Coordinates
Probation: 51 Census + 0 OSM; Costilla (304 Main, San Luis) didn't geocode, so it's placed at the San Luis town center (`manual`, approximate). Parole: 18 by Census geocoder (exact address match).

## 5. Follow-up
- Add the West Denver parole office once CDOC lists its address (parole line 1-800-426-9143).
- Add the 16th JD probation office in La Junta.

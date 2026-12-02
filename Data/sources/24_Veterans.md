# Layer 24 — Veterans Services (all VA facilities in Colorado)

**Output:** `Data/Veterans_Employment_and_Reentry.geojson` (41 VA locations) · **Build script:** `scripts/build_24_veterans.py` · **Rebuilt:** 2026-12-01

## 1. Scope (project decision, 2026-12-01)
Every **U.S. Department of Veterans Affairs** location in Colorado is mapped, whether or not it offers employment services: medical centers, clinics, Vet Centers, the benefits office, VA residential and nursing care, and national cemeteries. The file name is unchanged; the map label is "Veterans Services (L24)".

## 2. Sources: the VA's own pages
va.gov and cem.va.gov don't block automated tools, so the pages were read directly on 2026-12-01 and saved unchanged in **`Data/raw/va_2026-12-01/`**. Each health care "Locations" page carries a machine-readable list of every location, with name, address, phone and page link. That list is what the build reads.

| Facility type | VA page | Count |
|---|---|---|
| Health care, eastern Colorado | https://www.va.gov/eastern-colorado-health-care/locations/ | 19 |
| Health care, western Colorado | https://www.va.gov/western-colorado-health-care/locations/ (Moab, UT left out) | 5 |
| Health care, northern Colorado (Cheyenne VA system) | https://www.va.gov/cheyenne-health-care/locations/ (Wyoming and Nebraska sites left out) | 4: Fort Collins, Loveland ×2, Sterling |
| Health care, southwest Colorado (New Mexico VA system) | https://www.va.gov/new-mexico-health-care/locations/ (New Mexico sites left out) | 1: Durango |
| Vet Centers (readjustment counseling) | https://www.va.gov/boulder-vet-center/, and likewise colorado-springs, denver, fort-collins, grand-junction, pueblo | 6 |
| Benefits office (incl. Veteran Readiness & Employment) | https://www.va.gov/denver-va-regional-benefit-office/ | 1 |
| National cemeteries | https://www.cem.va.gov/cems/nchp/ftlogan.asp, pikespeak.asp, ftlyon.asp | 3 |
| Not on the location pages, but confirmed on other VA pages | Valor Point Homeless Domiciliary, Lakewood: VA Eastern Colorado news release. Pueblo VA Community Living Center: VA Community Living Center Locations list (PDF). Addresses and coordinates from the VA's VAST record (`Data/raw/hifld_vha_facilities_CO.json`). | 2 |

Every feature has `verified` = "Listed on the VA's own website (va.gov / cem.va.gov), read 2026-12-01", plus `facility_type`, phone and a link to its VA page.

**Vet Center satellites:** the Vet Center pages mention satellite locations only in a national announcement; no Colorado satellites are listed.

## 3. Changes from the 2026-11-13 version (36 → 41)
The old layer came from a 2023 copy of the VA's VAST database, through HIFLD. That copy stored street addresses in a note field, so most points showed no address.
- **Added:** Castle Rock VA Clinic, Englewood VA Clinic, Space Center VA Clinic (Colorado Springs), Sterling VA Clinic, and Fort Logan, Pikes Peak and Fort Lyon national cemeteries.
- **Renamed:** "Aurora VA Clinic" is now the **Lieutenant Colonel John W. Mosley VA Clinic** (21825 E Quincy Ave); the old VA page redirects to it.
- **Removed:**
  - "Denver VA Clinic": its VA page now redirects to Rocky Mountain Regional VA Medical Center.
  - "Western Colorado VA Mobile Clinic": a mobile unit, and not on the VA's location list.
- **Dropped field:** staff names in the homeless-program contact field are no longer shown.
- **Not mapped:** the new 20-bed Ascend PTSD Domiciliary, mentioned in the VA news release, has no address published.

## 4. Coordinates
- **Census geocoder:** 37, plus 1 non-exact match, flagged approximate (Mosley clinic).
- **OpenStreetMap:** 2 (Castle Rock, Space Center).
- **VA's own VAST coordinates:** Salida, which no geocoder matched, plus the 2 VAST-sourced sites.

## 5. Not included
- **County Veterans Service Officers:** the official directory, vets.colorado.gov/services/county-veterans-service-offices, blocks automated tools. It still needs to be copied.
- **Colorado State Veterans Community Living Centers** (Fitzsimons, Florence, Homelake, Rifle, Walsenburg): these are run by the state (CDHS), not the VA, and their pages block automated tools.
- **Veteran programs on other layers:** VOA Women Veterans Program and Mile High Behavioral Healthcare veteran housing (Layer 15); workforce centers' veteran staff (Layer 2).

## 6. Updating
Re-download the pages listed above into a new `Data/raw/va_<date>/` folder, change `DIR` in the build script, and run `python3 scripts/run_all.py`. The build prints every location it leaves out for being outside Colorado.

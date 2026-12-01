# Layer 19 — Human Services Departments

**Output:** `Data/Human_Services_Departments.geojson` (79 offices: 64 counties + 2 tribal social services programs) · **Build script:** `scripts/build_19_human_services.py` · **Built:** 2026-12-01

## 1. Source
**Colorado Department of Human Services (CDHS), "Contact your county human services department":** https://cdhs.colorado.gov/contact-your-county-human-services-department

cdhs.colorado.gov blocks automated tools. A CDHS test copy of the page was reachable, but it wasn't used, because that would get around the block. Project staff copied the page on **2026-12-01**; it is saved unchanged as **`Data/raw/cdhs_county_human_services_2026-12-01.txt`**. The build script reads the file directly and **stops if it doesn't find exactly 64 counties**. Every feature has `verified` = "Official CDHS county contact list, copied from the CDHS page by project staff 2026-12-01".

The page lists all **64 county departments** of human or social services, plus **Southern Ute Indian Tribe** and **Ute Mountain Ute Tribe** social services. Each entry gives the department name, phone, address(es) and hours. The copy doesn't include website links, because only the link text was copied.

## 2. What is mapped
- **One point per office (79).** 81 offices are listed:
  - **Mineral and Rio Grande** share one office (1015 6th St, Del Norte), so they are one point, with both counties in `counties_served`.
  - **Saguache's Center office** (220 Worth St) is listed as **"TEMPORARILY CLOSED"**, so it isn't mapped.
- **Counties with several offices** each get a point per office: Boulder (3), Chaffee (2), Clear Creek (2), Denver (4), Eagle (3), Garfield (2), Larimer (3), Park (2) and Rio Blanco (2).
- **Shared departments** (from CDHS's notes, shown in `status_note`):
  - Grand and Jackson share a department; each keeps its own office.
  - Gunnison and Hinsdale share one; Hinsdale's office is "Hinsdale County Public Health & Community Services" in Lake City.
- **Popup:** department name, address, phone, hours, counties served, and a standard description of what county human services handles: SNAP, Health First Colorado (Medicaid), Colorado Works (TANF), child care assistance, Old Age Pension, child support and protective services, plus applying online through Colorado PEAK. That description is general and isn't from the CDHS page. Tribal programs show "Tribal social services (serves tribal members; ask about eligibility)".

## 3. Coordinates
- **Census geocoder:** 69 offices, exact match.
- **OpenStreetMap, at the house number:** 4 offices (Broomfield, Eagle, Saguache, Summit).
- **On the correct street, exact building not confirmed:** 3 offices, flagged approximate: Chaffee's Buena Vista office (114 Linderman Ave), Gilpin (15193 Highway 119) and Ute Mountain Ute (309 Sunset Blvd, Towaoc).
- **At the town center, flagged approximate**, because no geocoder could match the address: Alamosa (8900-C Independence Way), Eagle County's El Jebel office (0020 Eagle County Dr, Suite E) and Southern Ute (116 Capote Dr, Ignacio). The popup shows the full CDHS address.
- **Geocoder-only fix:** Dolores (8560 Road 7.2, Dove Creek) was looked up as "8560 Rd 7.2". The popup shows CDHS's wording.
- **County check:** every county office's point falls inside a county it serves. Douglas County's office has an Englewood mailing city but sits in Douglas County.

## 4. Updating
1. Copy the CDHS page into a new `Data/raw/cdhs_county_human_services_<date>.txt`, keeping the header and divider line, and change `FILE` in the build script.
2. Run `python3 scripts/run_all.py`.
3. The build stops if the count of counties isn't 64, or if a county's address can't be read.

# Layer 14 — Recovery Residences and Transitional Housing

**Output:** `Data/Recovery_Residences.geojson` (24 points: 19 certified recovery residence operators at their office, plus 5 transitional housing sites) · **Full operator list:** `Data/Recovery_Residence_Operators.csv` (all 100 certified operators) · **Build script:** `scripts/build_14_recovery_residences.py` · **Rebuilt:** 2026-12-01

## 1. Approach (project decision, 2026-12-01)
The map shows the **companies** that run certified recovery residences, placed at their **office or headquarters**, with their website so people can find a home themselves. **Individual recovery homes are never mapped**, because they are people's homes.

## 2. Source: the official certified operator list
**Ohio Recovery Housing – Colorado (ORH-C), "Certified Recovery Residence List":** https://corecoveryhousing.org/certified-recovery-residences/

- BHA contracts with ORH-C to certify recovery residences in Colorado (https://bha.colorado.gov/certified-recovery-residences). The former certifying body, CARR, closed on June 30, 2025.
- The list loads only in a web browser, and an automated download was refused (HTTP 403). Project staff copied it on **2026-12-01**. It is saved unchanged as **`Data/raw/orhc_certified_recovery_residences_2026-12-01.txt`**.
- It lists **100 operators**, each with a contact email, a phone, and the cities where it has certified residences. The build script reads the file directly and checks that there are 100.
- City names are tidied for display: typos fixed ("Puenlo" → Pueblo, "Canyon City" → Cañon City, "Engelwood" → Englewood, "Wheatridge" → Wheat Ridge, "Ft. Collins" → Fort Collins) and duplicates removed.

## 3. Finding each operator's office
Each operator's own website was read on 2026-12-01: its homepage, plus its Contact, About or Locations page. The website comes from the operator's email domain on the list. **An operator is mapped only when its site presents an address as an office, headquarters or treatment facility.** The page and the site's own label for the address are recorded for every mapped operator: `source_url` is the page, and `office_note` ("About This Address") is the label.

**Mapped (19):**

| Operator | Office | Site's label |
|---|---|---|
| Advantage Treatment Centers | 12220 Hwy 61, Sterling | Sterling location (corporate mail: PO Box 328, Sterling) |
| Centennial Mental Health Center | 211 W Main St, Ste 1, Sterling | Administration Office (residence is in Fort Morgan) |
| Choice House | 6901 Lookout Rd, Boulder | "Our Location" (treatment center) |
| Crossroads Turning Points | 1530 W 17th St, Pueblo | Corporate Office |
| Flatirons Recovery | 2770 Dagny Way, Suite 202, Lafayette | Contact page "Address" |
| Foundations 4 Life | 2956 North Ave #6, Grand Junction | Contact page "Address" |
| Hazelbrook Sober Living Homes | 14109 E Exposition Ave, Aurora | "Office location" (The REAL Center) |
| Homeward Pikes Peak | 2010 E Bijou St, Colorado Springs | "Office Location" |
| Hope COS | 5440 N Union Blvd, Colorado Springs | "Community Space" (no admin office listed) |
| House of RAHAB (The Don't Look Back Center) | 14211 E 4th Ave, Bldg 3, Suite 305, Aurora | tdlbc.org no longer resolves. The office is from the WAGEES page used in Layer 10, with the same phone, 720-638-8397. |
| Jefferson Center | 7828 Vance Dr, Arvada | North Wadsworth Office |
| Kings and Priest Ministry (Discovery Café) | 1004 Grand Ave, Glenwood Springs | Discovery Café "Location" (residence is in Rifle) |
| Mile High Sober Living (Mile High Recovery Center) | 1633 Fillmore St #212, Denver | "Visit us" |
| North Range Behavioral Health | 1300 N 17th Ave, Greeley | Main Center (administration) |
| Paragon Behavioral Health Connections | 11290 W Alameda Ave, Suite 160, Lakewood | "Lakewood (main)" |
| Purple Mountain Recovery | 3225 Austin Bluffs Pkwy, Suite 100, Colorado Springs | "Colorado Springs (Main)" |
| Red Rock Recovery Center | 8805 W 14th Ave #200, Lakewood | "PHP, IOP and Ascent sober living" |
| Redpoint Properties (The Redpoint Center) | 1831 Lefthand Cir, Suite H, Longmont | Longmont location (also Glenwood Springs) |
| Valiant Living | 5600 S Quebec St, Ste B-126, Greenwood Village | "Men's Treatment Program" |

**Not mapped (81).** Each is listed in `Recovery_Residence_Operators.csv` with its website (where one exists), phone and email, and the reason:

| Reason | Count |
|---|---|
| No website (personal email address on the certifier list) | 27 |
| Website gives no address | 14 |
| City only, no street address | 10 |
| Only house addresses (withheld for privacy) | 9 (incl. home cross streets, house names, apartment residence) |
| Website couldn't be reached on 2026-12-01 (dead domain, certificate error, HTTP 522/404) | 8 |
| Only a PO Box | 3 |
| Address shown but not labeled as an office; may be a home. **Held for review:** Lighthouse (its "Main Office" is on Evergreen Dr and it also has an "Evergreen Men's House"), Stride Sober Living, The Bridge House | 3 |
| Website is a placeholder, coming soon, empty, or redirects to an unrelated page host | 5 |
| Office outside Colorado (Hope is Alive: Oklahoma City; Phoenix Sober Living: Arizona) | 2 |

Phone and email in popups are from the certifier list. Services text is a short summary in each operator's own words from its website. A few operators' websites show a different phone from the certifier list; the certifier's is used.

## 4. Reentry transitional housing sites (from former Layer 12)
These are programs and facilities with published addresses, not private homes, so they are mapped at their street addresses.

| Site | Source | Coordinates |
|---|---|---|
| Independence House (RRK Enterprise), 2765 S Federal Blvd, Denver: federal BOP Residential Reentry Center, 25 beds (20 M / 5 F) | **BOP RRC public feed**, https://www.bop.gov/PublicInfo/execute/rrc?todo=query&output=json, saved as `Data/raw/bop_rrc.json`. The only Colorado RRC. | BOP |
| Bridge House Ready to Work, Boulder (4747 Table Mesa Dr) | WAGEES partner page, https://wageesco.org/community-partners/bridge-house-ready-to-work-boulder/ | Census |
| Bridge House Ready to Work, Aurora (3176 S Peoria Ct) | Same WAGEES page | OpenStreetMap |

"The Bridge House" (The BridgeHouse LLC, Aurora) on the certifier list is a different organization from Bridge House Ready to Work.

## 4b. Sober transitional housing from 2-1-1 Colorado (added 2026-12-01)
Two program facilities listed in 2-1-1 Colorado (see [15_Homelessness.md](15_Homelessness.md) for the source files) are mapped here, not in Layer 15, because they are sober transitional housing:
- **RecoveryWorks**, 14825 W Colfax Ave, Lakewood: transitional housing program and sober transitional housing (MAT, peer support, case management).
- **Providence Network**, 357 N Broadway, Denver: sober transitional housing for young men aged 18–25 leaving homelessness.

Murff's Coaching Corner (sober living for men, Colorado Springs) is listed in 2-1-1 at a residential house address, so it isn't mapped (privacy rule).

## 5. Removed
**Oxford House city summaries** (22 points, 2026-11-13) were removed on 2026-12-01, because Oxford House isn't on the certified list. The raw counts are kept in `Data/raw/oxford_house_CO_by_city.json`, and the directory is https://www.oxfordvacancies.com/?state=CO.

## 6. Coordinates
19 operator offices: Census geocoder (exact match). Transitional sites: BOP 1, Census 1, OpenStreetMap 1. Every point's county matches its city.

## 7. Updating
1. Copy the ORH-C list into a new `Data/raw/orhc_certified_recovery_residences_<date>.txt`, keeping the same header and divider line, and change `LIST` in the build script.
2. Run `python3 scripts/run_all.py`. The build stops if an operator in `OFFICES` or `SITES` is no longer on the list, or if a new operator hasn't been checked. Add new operators to one of the two tables.
3. **From July 1, 2027**, Colorado requires recovery residences to hold a BHA license (SB26-113). Switch to BHA's license list once it is published.

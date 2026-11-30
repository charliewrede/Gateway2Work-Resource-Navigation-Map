# Layer 8: IPS (Individual Placement and Support) Agencies

**Output:** `Data/IPS_Agencies.geojson` (11 agencies) · **Build script:** `scripts/build_08_ips.py` · **Rebuilt:** 2026-11-29

## 1. Source (since 2026-11-29)
**Colorado Behavioral Health Administration (BHA), Individual Placement and Support page, "Colorado IPS Providers":** https://bha.colorado.gov/behavioral-health/ips (the page says it was last updated October 28, 2026)

BHA runs Colorado's IPS program, so this is the official list. bha.colorado.gov blocks automated tools, so project staff copied the page on **2026-11-29**. The copy is saved unchanged as **`Data/raw/bha_ips_page_2026-11-29.txt`**. The build script reads the "Name: serves ..." lines from that file directly, and every provider on the list is mapped and no others. The "serves" text becomes each point's **Area Served**. Every feature has `verified` = "Official BHA IPS provider list, copied from the BHA page by project staff 2026-11-29".

| BHA list | Area served |
|---|---|
| AllHealth Network (AHN) | Arapahoe and Douglas counties |
| Axis Health System | Durango, Montrose, Gunnison, Crested Butte, Telluride, Pagosa Springs |
| Behavioral Health Group (BHG) Longmont | Longmont and surrounding areas |
| Centennial Mental Health | Cheyenne, Elbert, Kit Carson, Lincoln, Logan, Morgan, Phillips, Sedgwick, Washington and Yuma counties |
| Colorado Coalition for the Homeless | Denver Metro Area |
| Community Reach Center | Adams County |
| Crossroads Turning Point | Pueblo and surrounding areas |
| Diversus Health Mental Health | Colorado Springs, El Paso, Park, Teller |
| Jefferson Center for Mental Health | Jefferson County |
| North Range Behavioral Health | Weld County |
| Summit Stone Health Partners | Fort Collins, Loveland, Estes Park |

**Spelling fixes** (the BHA spelling is kept in `bha_name`; the reason is in `corrections_note`): "Crossroads Turning Point" is shown as Crossroads' Turning Points, and "Summit Stone" as SummitStone, the agencies' own names.

## 2. Addresses
The BHA list names agencies and the areas they serve, but gives no addresses. Each agency is placed at one site:

| Agencies | Site used | Where to check |
|---|---|---|
| AllHealth (5500 S Sycamore St, Littleton), BHG Longmont (850 23rd Ave), Crossroads (509 E 13th St, Pueblo) | The agency's SAMHSA treatment-locator record in the town BHA names | https://findtreatment.gov |
| Axis, Centennial (211 W Main St, Sterling), Community Reach, Diversus, Jefferson Center, North Range, SummitStone | The agency's main office (Layer 23, from each provider's own website) | Each agency's website |
| Colorado Coalition for the Homeless | Headquarters, 2111 Champa St, Denver (GuideStar profile) | coloradocoalition.org |

All 11 matched the Census geocoder exactly. **Axis Health System** is flagged "Address unconfirmed" because sources list three different main offices.

IPS employment specialists work out of treatment teams. Each point marks the agency, not necessarily the clinic where IPS is delivered, and agencies such as Axis and Centennial serve many towns.

## 3. Changes from the previous version (10 → 11)
The earlier layer (2026-11-13) combined three rosters, because the BHA page could only be seen through search-engine snippets: the BHA page, the SOR "IPS Program Year 5 Evaluation Report" for 2022–23 (`Data/raw/sor_ips_annual_report_22-23.pdf`, kept for reference), and an older ~2020 state list.
- **Added:** Centennial Mental Health (Sterling), which is on the current BHA list.
- **Confirmed:** Community Reach, Jefferson Center, North Range and Colorado Coalition for the Homeless are on the current BHA list. They had been flagged "older list only", and the flags are removed.
- **Removed:** none. All 10 earlier agencies are on the BHA list.
- The old version is in git history.

## 4. Updating
When the BHA page changes, copy it into a new `Data/raw/bha_ips_page_<date>.txt`, change `RAW_FILE` in the build script, and add an address to `ADDRESSES` for any new provider. The script stops with an error if a provider has no address. Then run `python3 scripts/run_all.py`.

# Layer 7: Prisons

**Output:** `Data/Prisons.geojson` (28 points) · **Build script:** `scripts/build_07_prisons.py` · **Rebuilt:** 2026-11-25 (HIFLD-first)

## 1. Base dataset (authoritative): HIFLD Prison Boundaries, "Prison_Points"
| | |
|---|---|
| What | The Homeland Infrastructure Foundation-Level Data (HIFLD) *Prison Boundaries* feature class: secure detention facilities from federal (excluding military) to local. *Prison_Points* is the same data converted to points ("Feature to Point", the center of each facility polygon). The item notes that a point "may or may not correspond directly to the street address". |
| Publisher | FEMA HQ Preparedness (REPP), on ArcGIS Online. **Item updated 2022-10-28.** Confirmed as the authoritative layer by project staff (2026-11-25). |
| Link | https://services.arcgis.com/XG15cJAlne2vxtgt/ArcGIS/rest/services/Prison_Points/FeatureServer/0 |
| Colorado records | 117 (`Data/raw/hifld_prison_points_CO.geojson`). The record-level dates are older than the item date: `SOURCEDATE` 2015–2019, `VAL_DATE` (validated) 2019-12-20. Each feature keeps them as `hifld_source_date` and `hifld_validated`. |
| Archived copy | HIFLD Open was taken offline 2025-08-26. The DataLumos archive is at DOI 10.3886/E240534V1. |

**How the layer is built:** every Colorado HIFLD record with `TYPE` STATE or FEDERAL and `STATUS` OPEN is mapped, at its HIFLD point and with HIFLD's security level, capacity, phone and type, unless it is in the exclusion list in §3. A newer official source changes a record only where it shows something has changed since HIFLD's 2017–2019 records. Each change is written to the feature's `corrections_note`, with the HIFLD value kept for comparison.

## 2. Newer sources used for updates
| Source | Used for | Raw copy |
|---|---|---|
| *Colorado Department of Corrections Facility Address List*, Mar 2025. CDOC document attached to a procurement, hosted at https://seams.org/wp-content/uploads/2025/03/Attachment-A-Facilty-Address-List.pdf. Third-party host, so it was double-checked: its 18 names match CDOC's roster, and its addresses geocode within 2.1 km of the HIFLD points. | Current CDOC names and street addresses; CDOC facilities not on it are treated as closed | `Data/raw/cdoc_facility_address_list_2025-03.pdf` |
| Federal Bureau of Prisons locations feed, https://www.bop.gov/PublicInfo/execute/locations?todo=query&output=json | Current federal names, phones, web pages | `Data/raw/bop_locations.json` |
| CoreCivic facility pages (Bent County, Crowley County) | Operator, and the confirmation that they hold CDOC inmates | none |
| Wikipedia "Skyline Correctional Center"; Denver7 (2025) | Skyline's current name, The Beacon at Skyline | none |

**Changes from HIFLD** (formatting-only differences such as "Highway" and "Hwy" are ignored):
| Facility | HIFLD | Map now | Source |
|---|---|---|---|
| Buena Vista | "Buena Vista Correctional Facility", 5125 Hwy 24 & 285 | Buena Vista Correctional **Complex**, **15125** Hwy 24 & 285 | CDOC 2025 |
| Arrowhead, Centennial, CSP, Four Mile, Fremont (Cañon City East complex) | "E US Highway 50 (&) Evans Blvd" (no number) | 57500 East Highway 50 & Evans Road | CDOC 2025 |
| Skyline | Skyline Correctional Center | The Beacon at Skyline Correctional Center | Wikipedia; Denver7 |

## 3. HIFLD records not mapped on this layer (31 of the 117 are state/federal)
| Records | Reason |
|---|---|
| Kit Carson Correctional Facility | HIFLD says open, but it closed (CoreCivic, 2016) and isn't on the CDOC 2025 list or CoreCivic's Colorado list |
| Cheyenne Mountain Re-entry Center; Colorado Correctional Center | HIFLD says open; not on the CDOC 2025 list |
| Fort Lyon, High Plains, Huerfano, Colorado Women's CF | HIFLD status CLOSED |
| 13 Division of Youth Services centers | Juvenile facilities, not prisons |
| Southern Ute Tribal Detention Center (Ignacio) | Tribal jail, not a prison. **Open question:** add it to Layer 6 (Jails)? |
| Aurora Detention Facility (ICE, GEO) | Immigration detention, not a criminal prison. **Open question:** map it? |

County and city jails (`TYPE` COUNTY or LOCAL) are Layer 6.

## 4. Changes from the previous version (26 → 28)
- **Added:** FCI Englewood – Minimum Security Camp and FCI Englewood – Detention Center. They are separate HIFLD records with their own footprints, 256–344 m from the main FCI, the same way the Florence camp was already mapped separately.
- **FCI Englewood** now uses its HIFLD point instead of the BOP feed's point, 375 m away.
- **Security level** (HIFLD `SECURELVL`) and **facility type** are now in every popup. HIFLD phone numbers fill in the 18 CDOC facilities, which had none.
- The other 25 facilities are the same, at the same HIFLD points as before.

## 5. Coordinates and verification
Every point is the HIFLD footprint center. Each was compared with a Census geocode of its street address, and the distance is in the `verified` property:

| Distance | Facilities |
|---|---|
| 0.2–0.6 km | Bent County, CSP, DRDC, La Vista, YOS, FPC Florence, Limon, Sterling, Centennial, CTCF, Arkansas Valley, Arrowhead, Crowley County, DWCF, San Carlos |
| 0.8–1.5 km | FCI Florence, FCI Englewood (all 3 units), USP Florence High, USP Florence ADMAX, Buena Vista, Four Mile |
| 2.1 km | Fremont, inside the ~2 km-wide Cañon City East complex |
| Not geocodable | Delta, Rifle, Trinidad, The Beacon at Skyline (rural or highway addresses); HIFLD point only |

## 6. Open questions before publication
- **Rifle Correctional Center:** proposed for closure in budget talks; still operating in late 2025 (evacuated for a wildfire in Aug 2025).
- **Delta Correctional Center:** closure discussed in 2025 (KVNF, 2025-03-06).
- **The Beacon at Skyline:** reported proposed for closure in 2025, and not on the March 2025 address list.
- **HIFLD capacity** figures are from 2017–2019. They are kept in the data but hidden in popups.
- Each status question has a `status_note` property, so it shows in the popup.

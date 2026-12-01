# Layer 15 — Homelessness and Housing Service Providers

**Output:** `Data/Homelessness_and_Housing_Services.geojson` (93 sites in 19 counties) · **Build script:** `scripts/build_15_homelessness.py` (parser: `scripts/two11.py`) · **Rebuilt:** 2026-12-01

## 1. Source: 2-1-1 Colorado
**2-1-1 Colorado resource search** (Mile High United Way's statewide referral line and directory): https://search.211colorado.org/

The search loads only in a web browser, so project staff copied six sets of search results on **2026-12-01**. They are saved unchanged in `Data/raw/`:

| File | What it held | Used |
|---|---|---|
| `211_housing_homeless_search_2026-12-01.txt` | Coordinated entry, outreach, transitional and supportive housing | Yes |
| `211_housing_homeless_search_2_2026-12-01.txt` | Day shelters, drop-in centers, severe-weather shelters, DV shelters, maternity homes | Partly (no DV, no confidential) |
| `211_housing_homeless_search_3_2026-12-01.txt` | Shelters (plus a few assisted living listings) | Yes, except assisted living |
| `211_housing_homeless_search_4_2026-12-01.txt` | Assisted living, memory care and long-term care for older adults | **No.** Kept as a record. |
| `211_housing_homeless_search_5_2026-12-01.txt` | Transitional and supportive housing, plus medical lodging and senior care | Housing listings only |
| `211_housing_homeless_search_6_2026-12-01.txt` | Transitional housing, plus assisted living and brain-injury residences | Housing listings only |

**How the files are read:** `two11.py` reads all six files: 263 listings in total. It groups them into **one point per agency and street address**, and each point lists every 2-1-1 program at that address, with its description, eligibility, area served, hours and phone. For example, All Roads Shelter's overnight, day and severe-weather shelters are one point. Every point has `verified` = "Listed in 2-1-1 Colorado (copied by project staff 2026-12-01); address as listed by 2-1-1".

**Addresses** are 2-1-1's, not separately confirmed on each provider's site. 2-1-1 listings are kept current by the agencies themselves, so the "Claim your Agency" text appears on every listing. The copied text has no website links. Websites are filled in only where this project already documented them: Denver Rescue Mission, Catholic Charities of Denver, All Roads Shelter, Homeward Alliance, Springs Rescue Mission, Manna, Loaves and Fishes, Jefferson Center, Homeward Pikes Peak, North Range and The Don't Look Back Center.

## 2. Not mapped (132 listings)
| Reason | Listings |
|---|---|
| **Domestic violence, sexual assault or victim services.** These are never mapped (project rule), even when 2-1-1 shows an address. | 14 |
| "Confidential" or "No Physical Address" location (including most DV shelters, maternity homes, and Fort Collins Rescue Mission's men's shelter) | 37 |
| Not a homelessness or housing service: assisted living, memory care, long-term care, respite care, senior care programs, medical and patient lodging (Ronald McDonald House, Fisher House, American Cancer Society), brain-injury residences | 80 |
| Sober-living house at a residential address (Murff's Coaching Corner). A private residence, so not mapped. | 1 |

The build script prints every listing it doesn't map, with the reason.

## 3. Sent to Layer 14 instead
Sober transitional housing goes to **Layer 14** (Recovery Residences and Transitional Housing): **RecoveryWorks** (14825 W Colfax Ave, Lakewood) and **Providence Network** (357 N Broadway, Denver).

## 4. Kept from the 2026-11-13 version (addresses from providers' own sites)
- Denver Rescue Mission headquarters (6100 Smith Rd)
- Colorado Coalition for the Homeless (2111 Champa St)
- Fort Collins Rescue Mission (316 Jefferson St). 2-1-1 lists its men's shelter location as confidential, but Denver Rescue Mission's own site publishes this address.
- **Pueblo Rescue Mission (728 W 4th St).** Still flagged as unconfirmed. **2-1-1 now lists SafeSide Recovery's shelter and coordinated entry at this same address** (and a weather shelter at 710 W 4th St), so Pueblo Rescue Mission may no longer operate there. It needs a phone call.
- **Merged with their 2-1-1 listing** (one point each, original names kept because Layer 20 uses them): Springs Rescue Mission, and Catholic Charities of Denver at 6240 Smith Rd.
- **Replaced by their 2-1-1 listing:**
  - Boulder Shelter for the Homeless is now **All Roads Shelter**, at the same address (4869 N Broadway).
  - Homeward Alliance is at the same address.

## 5. Overlaps with other layers
Some organizations appear in more than one layer, because they offer more than one kind of service:
- **Also in Layer 10 (reentry):** Manna and Loaves and Fishes.
- **Also in Layer 24:** the VA's Community Resource and Referral Center (3836 York St).
- **Also in Layer 14, at the same office:** North Range and Homeward Pikes Peak.

## 6. Coordinates
88 by Census geocoder (exact match). 4 by OpenStreetMap at the house number: Crossroads Ministry of Estes Park, Ithaka Housing, Manna, and Woodland Park Community Church. 1 OpenStreetMap on the correct street: Loaves and Fishes, 241 Justice Center Rd, Cañon City, flagged approximate. Each point's county matches its city.

## 7. Gaps
- **Search coverage:** these are the results of the searches staff ran, not a complete export. Any 2-1-1 category not yet copied could add sites, such as Homeless Permanent Supportive Housing, Runaway/Youth Shelters and Housing Authorities.
- **Websites:** most points have no website, because the copied text doesn't include the links.

## 8. Updating
1. Copy 2-1-1 search results into new `Data/raw/211_housing_homeless_search*_<date>.txt` files, keeping the header and divider line, and change the date pattern in `two11.FILES`.
2. Run `python3 scripts/run_all.py`.
3. Check the "not mapped" lines the build prints. Add any new non-housing listing type to `NOT_HOUSING` in `two11.py`.

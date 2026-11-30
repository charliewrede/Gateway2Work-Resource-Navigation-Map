# Layer 9: DVR Offices

**Output:** `Data/DVR_Offices.geojson` (27 field offices) · **Build script:** `scripts/build_09_dvr.py` · **Rebuilt:** 2026-11-29

## 1. Source (since 2026-11-29)
**Colorado Division of Vocational Rehabilitation (DVR, part of CDLE), "Contact Us" page, "DVR Field Office Locations":** https://dvr.colorado.gov/contact-us

dvr.colorado.gov blocks automated tools, so project staff copied **three DVR office lists** on **2026-11-29**. They are saved unchanged in **`Data/raw/dvr_2026-11-29/`**:

| File | What it is | Role |
|---|---|---|
| `3_contact_us_field_offices.txt` | Contact Us page: mailing address, hours, and the field office list | **Used for the map.** It's the newest: it gives the new Cañon City and Pueblo addresses. |
| `1_office_list_a.txt` | Another DVR office list (with "includes" towns and emails) | Cross-check. It's older, showing Cañon City and Pueblo as "New Location Coming Soon". |
| `2_office_list_b.txt` | Another DVR office list ("X Office", phone, address) | Cross-check. The build script compares the street number and phone of every office it shares with the Contact Us list (24 of 27). |

Every field office on the Contact Us list is mapped, and no others. The build script parses the file directly. Every feature has `verified` = "Official DVR field office list, copied from the DVR Contact Us page by project staff 2026-11-29".

**Each popup shows:**
- **From the list:** address, phone, email(s), towns covered (Area Served, from "includes ..."), mailing address, and Golden's "closed Fridays" note.
- **Hours:** "Monday–Friday, 8:00 a.m.–5:00 p.m.", which the page states for all locations.
- **Website:** https://dvr.colorado.gov/. The DVR lists have no per-office web pages.
- **Services, eligibility, youth services and waitlist (added 2026-11-30):** the office lists don't describe services, because DVR describes them statewide and they are the same at every field office. They were read from **web-search summaries of DVR's own pages** (Adults, Programs and Services, Youth, Educators, Waitlist, Blind and Low Vision Services), since the site blocks automated tools. Every statement and the page it came from is listed in **`Data/raw/dvr_2026-11-29/4_services_from_search_2026-11-30.md`**. They are summaries, not DVR's exact wording. Copying those pages into that folder would let the build quote DVR directly.
  - **Waitlist:** DVR says its waitlist has been active since **January 28, 2026**, with all categories closed. New applicants are waitlisted unless they meet the highest priority. It is shown in amber under the address on every office, because it is the first thing a referrer needs to know.
  - **Blind and Low Vision Services** (Lakewood) also lists BLVS services: Personal Adjustment Training and the Business Enterprise Program. Its website links to the BLVS page.
  - Not mapped: Older Individuals Who Are Blind and Independent Living Services, which are delivered through independent living centers rather than DVR offices.

**Not mapped:** the mailing address (707 17th St, Suite 2700, Denver). The page says "Client services are not offered at this location."

## 2. Where the three lists disagree (recorded in each feature's `corrections_note`)
| Office | Disagreement | Map uses |
|---|---|---|
| Cortez | 20 W North St (Contact Us, list A) vs 22 W North St (list B). The Cortez Workforce Center, same phone 970-565-3759, is at 22. | 20 (Contact Us), flagged "Street number unconfirmed" |
| Golden | Suite 400 (list A) vs 1400 (Contact Us, list B) | Suite 1400 |
| Lamar / La Junta | List A: "La Junta / Lamar, coming soon", 719-688-2761. List B: La Junta office at 1904 San Juan Ave, Room 109. Contact Us: Lamar only (includes La Junta), 719-688-2561 | Lamar, 405 E Olive St, 719-688-2561 |
| Salida | Suites 214 and 216 (list A) vs Suite 124 (Contact Us, list B) | Suite 124 |
| Steamboat Springs | ZIP 80488 (a PO-box ZIP); list A has a different PO box | 80488 shown; 80487 used to place it |
| Delta | List B calls it "Montrose Satellite Office @ Delta Workforce Center" | Delta |
| Denver West | List A spells "Hampton Ave" | W Hampden Ave |

## 3. Changes from the previous version (14 → 27)
The earlier layer (2026-11-13) was read from search-engine snippets of DVR pages, plus Network of Care (Aurora) and AskJAN (Montrose).
- **Confirmed:** all 13 earlier field offices, at the same points. Aurora and Montrose had been flagged as unconfirmed; they are on the DVR list and the flags are removed. "Englewood" is now named **Denver West**.
- **Added (14):** Cañon City, Cortez, Craig, Denver East, Denver Metro Blind and Low Vision Services (Lakewood), Frisco, Glenwood Springs, Lamar, Longmont, Loveland, Pueblo, Salida, Steamboat Springs, Sterling. Longmont and Salida were left off before because the snippets had no street addresses.
- **Removed (1):** DVR Administrative Office, 707 17th St (no client services).

Many DVR offices share a building with the local workforce center (Layer 2): Alamosa, Cañon City, Craig, Delta, Durango, Fort Morgan, Frisco, Glenwood Springs, Golden, Lamar, Montrose, Salida, Steamboat Springs, Trinidad.

## 4. Coordinates
25 by Census geocoder (exact match); 2 by OpenStreetMap (Frisco, Loveland), both at the house number and checked.

## 5. Not included
**Authorized service providers (DVR vendors)** aren't published as a public list, so they aren't mapped. Many workforce, IPS (Layer 8) and community mental health (Layer 23) organizations are DVR vendors.

## 6. Updating
Copy the Contact Us page into a new `Data/raw/dvr_<date>/3_contact_us_field_offices.txt` (and the other two lists if available), change `DIR` in the build script, and run `python3 scripts/run_all.py`. The build output lists any office where list B disagrees with the Contact Us page in a way `NOTES` doesn't explain.

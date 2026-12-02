# Layer 25 — Social Enterprises and Transitional Employment Programs

**Output:** `Data/Social_Enterprises_and_Transitional_Employment.geojson` (66 sites) · **Build script:** `scripts/build_25_social_enterprises.py` · **Rebuilt:** 2026-12-02

## 1. Sources
| Group | Source | Sites |
|---|---|---|
| **Goodwill of Colorado: every location** | Goodwill's own locations map, a Google My Map embedded on https://goodwillcolorado.org/shop/locations/. Its KML export was downloaded on 2026-12-02 and saved unchanged as `Data/raw/goodwill_2026-12-02/goodwill_locations_map.kml`; the page itself is saved alongside. Name, address, phone and hours come from Goodwill's descriptions; coordinates are Goodwill's own. | 59: 44 stores, 10 donation centers, 4 outlet stores, Déjà Blue boutique |
| **ReHire Colorado partners** | CDHS's ReHire Colorado page (the state transitional jobs program), copied by project staff on 2026-12-02: `Data/raw/cdhs_rehire_colorado_partners_2026-12-02.txt`. It names three partners: Goodwill of Colorado, Catholic Charities Diocese of Pueblo, and the Center for Employment Opportunities (CEO). | 3 offices + Goodwill's 2 campuses |
| Other employment social enterprises (2026-11-13) | Colorado Attorney General *Reentry Report* (2021); Rose Community Foundation handout (2024); WAGEES partner page | 4: Bayaud Enterprises, Women's Bean Project, Mile High WorkShop, Bridge House Ready to Work (Boulder) |

## 2. Details
- **Why Goodwill stores count:** Goodwill runs its stores as social enterprises. Store revenue funds its job training, and stores hire people facing barriers to work. Each store popup says this, along with its phone and hours. `site_type` gives the store type (store, donation center, outlet, boutique) so stores can be told apart from program offices.
- **Goodwill's Career Development Center**, which administers ReHire Colorado, is at Goodwill's two administrative campuses: 6850 Federal Blvd, Denver (Outlet Store & Administrative Offices) and 1460 Garden of the Gods Rd, Colorado Springs (Donation Center & Administrative Offices). Both are tagged `rehire_colorado` = "Yes (Career Development Center)". They replace the two separate Goodwill points in the 2026-11-13 version.
- **Catholic Charities, Diocese of Pueblo:** 429 W 10th St, Pueblo, 719-544-4233, from its contact page (https://www.ccsoco.org/contact). The ReHire service area (Pueblo, Fremont, Las Animas, Huerfano) is from the CDHS page. The CDHS page names a contact person; names aren't shown on the map.
- **CEO:** Denver at 3532 Franklin St, Suite S (720-279-8489), and Colorado Springs at 888 Garden of the Gods Rd, Suite 110 (719-694-5450). Both have hours Monday–Friday, 8:30 a.m.–4:30 p.m. These come from CEO's own location pages, as shown in search results, because ceoworks.org blocks automated tools. The Colorado Springs address is correct for CEO. The same address was wrongly attached to the parole office in an earlier version of Layer 11.
- **Bridge House Ready to Work (Boulder)** is also in Layer 14, because it combines paid work with housing.

## 3. Checked and excluded
- **Purple Door Coffee** (Denver): reported closed (Westword), so not added.
- **Mile High Youth Corps** and **Change Please**: no address could be confirmed. Change Please is in Layer 1 as a Recovery Friendly Workplace.

## 4. Coordinates
59 Goodwill sites use Goodwill's own map coordinates. The other 7 were placed by the Census geocoder (6) and OpenStreetMap (1).

## 5. Updating
- **Goodwill:** re-download the KML from `https://www.google.com/maps/d/kml?mid=1fUYjdpOKXLgx-OBekFEjzFFPwRMtSB4&forcekml=1` into a new dated folder and change `KML` in the build script.
- **ReHire partners:** re-copy the CDHS page.
- **Possible additions:** REDF's portfolio of employment social enterprises; other Goodwill organizations serving Colorado, if any.

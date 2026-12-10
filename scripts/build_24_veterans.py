"""
Layer 24 - Veterans Services (all VA facilities in Colorado)

PROVENANCE SUMMARY (full write-up: Data/sources/24_Veterans.md)
  Rebuilt 2026-12-01 from the VA's own pages (va.gov / cem.va.gov), read directly and saved
  unchanged in Data/raw/va_2026-12-01/:
    Health care locations (machine-readable list on each page):
      https://www.va.gov/eastern-colorado-health-care/locations/
      https://www.va.gov/western-colorado-health-care/locations/
      https://www.va.gov/cheyenne-health-care/locations/      (northern Colorado clinics)
      https://www.va.gov/new-mexico-health-care/locations/    (Durango clinic)
      Only Colorado locations are kept.
    Vet Centers   : https://www.va.gov/<city>-vet-center/ (Boulder, Colorado Springs, Denver,
                    Fort Collins, Grand Junction, Pueblo)
    Benefits      : https://www.va.gov/denver-va-regional-benefit-office/
    Cemeteries    : https://www.cem.va.gov/cems/nchp/{ftlogan,pikespeak,ftlyon}.asp
    Not on the location pages but confirmed on other VA pages (address/coordinates from the
    VA VAST record in Data/raw/hifld_vha_facilities_CO.json):
      Valor Point Homeless Domiciliary (VA Eastern Colorado news release)
      Pueblo VA Community Living Center (VA Community Living Center Locations list, PDF)
  Coords : U.S. Census geocoder (OpenStreetMap fallback); VA VAST coordinates where a
           geocoder can't match the address.
"""
import html, json, os, re
from common import RAW, geocoded_feature, make_feature, write_layer

CAT = "Veterans Services"
DIR = os.path.join(RAW, "va_2026-12-01")
VERIFIED = "Listed on the VA's own website (va.gov / cem.va.gov), read 2026-12-01"
SYSTEMS = {
 "eastern-colorado-health-care": "VA Eastern Colorado Health Care",
 "western-colorado-health-care": "VA Western Colorado Health Care",
 "cheyenne-health-care": "VA Cheyenne Health Care",
 "new-mexico-health-care": "VA New Mexico Health Care",
}
VET_CENTERS = ["boulder", "colorado-springs", "denver", "fort-collins", "grand-junction", "pueblo"]
CEMETERIES = {"ftlogan": "Fort Logan National Cemetery", "pikespeak": "Pikes Peak National Cemetery",
              "ftlyon": "Fort Lyon National Cemetery"}
NOTES = {
 "York Street VA Clinic": "Community Resource & Referral Center (CRRC): walk-in help for homeless and at-risk veterans",
 "Sterling VA Clinic": "Inside Northeastern Junior College, Hays Student Center, 2nd floor",
}


def ld_items(path):
    t = open(path, encoding="utf-8").read()
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            continue
        for x in (d if isinstance(d, list) else [d]):
            if isinstance(x, dict) and x.get("@type") == "ItemList":
                for it in x["itemListElement"]:
                    yield it["item"]
            elif isinstance(x, dict) and x.get("address"):
                yield x


def ftype(name):
    n = name.lower()
    return ("VA Medical Center" if "medical center" in n else
            "Vet Center (readjustment counseling)" if "vet center" in n else
            "VA benefits office (incl. Veteran Readiness & Employment)" if "benefit office" in n else
            "VA health clinic")


def add(name, street, city, zip_, phone, web, ftype_, source, url, fallback=None, note=None):
    rec = dict(name=name, address=street, city=city, zip=(zip_ or "")[:5] or None, phone=phone, website=web,
               verified=VERIFIED)
    f, p = geocoded_feature(dict(rec, address=street.split(",")[0]), CAT, source, url)
    if f:
        f["properties"]["address"] = street
    elif fallback:                                   # VA's own coordinates (VAST)
        f = make_feature(fallback[0], fallback[1], category=CAT, source=source, source_url=url,
                         geocode="source (VA VAST)", **rec)
    else:
        probs.append(p); return
    f["properties"].update({k: v for k, v in dict(facility_type=ftype_, status_note=note).items() if v})
    feats.append(f)


vast = {a["STA_NAME"]: a for a in (x["attributes"] for x in
        json.load(open(os.path.join(RAW, "hifld_vha_facilities_CO.json")))["features"])}
feats, probs, dropped = [], [], []

# 1) health care locations
for slug, system in SYSTEMS.items():
    page = f"https://www.va.gov/{slug}/locations/"
    for i in ld_items(os.path.join(DIR, f"{slug}_locations.html")):
        a = i.get("address", {})
        if a.get("addressRegion") != "CO":
            dropped.append(f"{i['name']} ({a.get('addressLocality')}, {a.get('addressRegion')})"); continue
        v = vast.get(i["name"])
        add(i["name"], a["streetAddress"], a["addressLocality"], a.get("postalCode"), i.get("telephone"),
            i.get("url"), ftype(i["name"]), f"U.S. Department of Veterans Affairs, {system} locations page", page,
            fallback=(v["LON"], v["LAT"]) if v else None, note=NOTES.get(i["name"]))

# 2) Vet Centers and the benefits office (one page each)
for slug in [f"{v}-vet-center" for v in VET_CENTERS] + ["denver-va-regional-benefit-office"]:
    page = f"https://www.va.gov/{slug}/"
    i = next(ld_items(os.path.join(DIR, f"{slug}.html")))
    a = i["address"]
    add(i["name"], a["streetAddress"], a["addressLocality"], a.get("postalCode"), i.get("telephone"),
        page, ftype(i["name"]), f"U.S. Department of Veterans Affairs, {i['name']} page", page)

# 3) national cemeteries (cem.va.gov)
for code, name in CEMETERIES.items():
    page = f"https://www.cem.va.gov/cems/nchp/{code}.asp"
    t = open(os.path.join(DIR, f"cem_{code}.html"), encoding="utf-8", errors="replace").read()
    L = [l.strip() for l in html.unescape(re.sub(r"<[^>]+>", "\n", re.sub(r"<script.*?</script>|<style.*?</style>",
         "", t, flags=re.S))).splitlines() if l.strip()]
    k = next(k for k, l in enumerate(L) if L[k - 1] == name and re.search(r",\s*CO\s+\d{5}", L[k + 1]))
    city, zip_ = re.match(r"(.+),\s*CO\s+(\d{5})", L[k + 1]).groups()
    phone = L[k + 3] if L[k + 2].startswith("Phone") else None
    add(name, L[k], city, zip_, phone, page, "VA national cemetery (burials and memorial benefits)",
        f"U.S. Department of Veterans Affairs, National Cemetery Administration, {name} page", page)

# 4) VA facilities not on the location pages, confirmed elsewhere on va.gov
OTHER = [
 ("Valor Point VA Domiciliary", "Valor Point Homeless Domiciliary (VA)",
  "VA residential treatment for veterans experiencing homelessness (40 beds)",
  "U.S. Department of Veterans Affairs, VA Eastern Colorado news release (lists the Homeless Domiciliary at Valor Point); address from VA VAST",
  "https://www.va.gov/eastern-colorado-health-care/news-releases/va-rocky-mountain-network-announces-new-healthcare-system-director-duane-gill-brings-leadership-proven/"),
 ("Pueblo VA Community Living Center", "Pueblo VA Community Living Center",
  "VA Community Living Center (nursing home care)",
  "U.S. Department of Veterans Affairs, VA Community Living Center Locations list; address from VA VAST",
  "https://www.va.gov/Geriatrics/docs/VA_Community_Living_Center_Locations.pdf"),
]
# phone and web page for each (va.gov pages, 2026-12-10): Valor Point on VA's
# Diffusion Marketplace facility page; Pueblo CLC phone on the VA Eastern
# Colorado Geriatrics and Extended Care page.
OTHER_CONTACT = {
 "Valor Point VA Domiciliary": ("720-376-6100", "https://marketplace.va.gov/facilities/valor-point-domiciliary"),
 "Pueblo VA Community Living Center": ("719-295-7260", "https://www.va.gov/eastern-colorado-health-care/programs/geriatrics-and-extended-care/"),
}
for key, name, ft, src, url in OTHER:
    v = vast[key]
    ph, web = OTHER_CONTACT[key]
    add(name, v["S_ADD2"], v["S_CITY"], v["S_ZIP"], ph, web, ft, src, url, fallback=(v["LON"], v["LAT"]))

print("not in Colorado (left out):", "; ".join(dropped))
write_layer("Veterans_Employment_and_Reentry.geojson", feats, probs)

"""
Layer 25 - Social Enterprises and Transitional Employment Programs

PROVENANCE SUMMARY (full write-up: Data/sources/25_Social_Enterprises.md)
  Goodwill of Colorado : every location on Goodwill's own locations map (Google My Map
        embedded on https://goodwillcolorado.org/shop/locations/), KML downloaded 2026-12-02:
        Data/raw/goodwill_2026-12-02/goodwill_locations_map.kml (stores, donation centers,
        outlet stores, Deja Blue boutique). Coordinates are Goodwill's own.
        Goodwill runs these stores as social enterprises (revenue and jobs fund its
        employment programs) and administers ReHire Colorado from its Career Development
        Center (Federal Blvd, Denver; Garden of the Gods Rd, Colorado Springs).
  ReHire Colorado partners : CDHS ReHire Colorado page, copied by project staff 2026-12-02:
        Data/raw/cdhs_rehire_colorado_partners_2026-12-02.txt (Goodwill of Colorado,
        Catholic Charities Diocese of Pueblo, Center for Employment Opportunities).
        Office addresses: ccsoco.org contact page (Catholic Charities); CEO's own location
        pages, ceoworks.org/locations/denver and /colorado-springs (address as shown by
        search results - ceoworks.org blocks automated tools).
  Other social enterprises (2026-11-13): Colorado Attorney General Reentry Report (2021),
        Rose Community Foundation handout (2024); addresses from each organization's site,
        GuideStar/ColoradoGives, or the WAGEES partner page.
"""
import html, os, re
import xml.etree.ElementTree as ET
from common import RAW, geocoded_feature, make_feature, write_layer

CAT = "Social Enterprises and Transitional Employment"
KML = os.path.join(RAW, "goodwill_2026-12-02", "goodwill_locations_map.kml")
GW_PAGE = "https://goodwillcolorado.org/shop/locations/"
REHIRE = "https://cdhs.colorado.gov/rehire-colorado"
REHIRE_SVC = ("ReHire Colorado (state transitional jobs program, CDHS): paid work experience, job search help, resume "
              "writing and vocational training for veterans, people 50 and older, and non-custodial parents")
GW_SVC = {
 "Goodwill Stores": "Goodwill retail store (social enterprise: store revenue funds Goodwill's job training; hires people facing barriers)",
 "Goodwill Donation Centers": "Goodwill donation center (social enterprise site)",
 "Outlet World": "Goodwill outlet store (social enterprise: store revenue funds Goodwill's job training; hires people facing barriers)",
 "Deja Blue Boutique": "Goodwill boutique (social enterprise)",
}
# Goodwill's two administrative campuses house its Career Development Center (ReHire Colorado).
CAMPUS = {"6850 Federal Blvd.", "1460 Garden of the Gods Rd."}
NS = {"k": "http://www.opengis.net/kml/2.2"}
PHONE = re.compile(r"\b(\d{3}-\d{3}-\d{4})\b")

feats, probs = [], []

# ---------------- Goodwill of Colorado: every location on its own map ----------------
root = ET.parse(KML).getroot()
n_gw = 0
for folder in root.iter("{http://www.opengis.net/kml/2.2}Folder"):
    fname = folder.findtext("k:name", namespaces=NS).strip()
    for pm in folder.findall("k:Placemark", NS):
        name = re.sub(r"\s+", " ", pm.findtext("k:name", namespaces=NS)).strip()
        desc = html.unescape(pm.findtext("k:description", default="", namespaces=NS))
        lines = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", l)).strip() for l in re.split(r"<br\s*/?>", desc)]
        lines = [l for l in lines if l and l != "Store & Donation Center"]
        k = next(i for i, l in enumerate(lines) if re.search(r",\s*CO\s+\d{5}$", l))   # "City, CO 80003" line
        assert k >= 1, f"Goodwill address not parsed: {name}"
        street = lines[k - 1]
        city, z = re.match(r"(.+?),\s*CO\s+(\d{5})$", lines[k]).groups()
        city = city.replace("Ft. Collins", "Fort Collins")
        rest = lines[k + 1:]
        ph = next((PHONE.search(l) for l in rest if PHONE.search(l)), None)
        hours = re.sub(r"Hours:?;\s*", "Hours: ", "; ".join(l for l in rest if not PHONE.fullmatch(l))) or None
        lon, lat = map(float, pm.findtext(".//k:coordinates", namespaces=NS).strip().split(",")[:2])
        svc = GW_SVC.get(fname.replace("é", "e").replace("É", "E"), "Goodwill location (social enterprise)")
        if street in CAMPUS:
            svc += "; Goodwill Career Development Center (job training and placement; administers ReHire Colorado)"
        f = make_feature(lon, lat, name=name if name.startswith(("Goodwill", "Déjà")) else f"Goodwill {name}",
                         category=CAT, address=street, city=city, zip=z, phone=ph.group(1) if ph else None,
                         website=GW_PAGE, services=svc, source="Goodwill of Colorado locations map (goodwillcolorado.org)",
                         source_url=GW_PAGE, geocode="source (Goodwill map)",
                         verified="On Goodwill of Colorado's own locations map, downloaded 2026-12-02")
        f["properties"].update({k: v for k, v in dict(organization="Goodwill of Colorado", site_type=fname,
                                hours=hours, rehire_colorado="Yes (Career Development Center)" if street in CAMPUS else None).items() if v})
        feats.append(f); n_gw += 1
print(f"Goodwill locations: {n_gw}")

# ---------------- ReHire Colorado partners (besides Goodwill) and other social enterprises ----
OTHER = [
 # name, street, city, zip, phone, website, services, source, source_url, extra
 ("Catholic Charities, Diocese of Pueblo (ReHire Colorado)", "429 W 10th Street", "Pueblo", "81003", "719-544-4233",
  "https://www.ccsoco.org/", REHIRE_SVC + "; serves Pueblo, Fremont, Las Animas and Huerfano counties",
  "CDHS ReHire Colorado partner list (copied 2026-12-02); address from ccsoco.org contact page", "https://www.ccsoco.org/contact",
  dict(rehire_colorado="Yes (partner)", area_served="Pueblo, Fremont, Las Animas and Huerfano counties")),
 ("Center for Employment Opportunities (CEO) - Denver", "3532 Franklin Street, Suite S", "Denver", "80205", "720-279-8489",
  "https://www.ceoworks.org/locations/denver",
  "Transitional paid work crews, job coaching and full-time job placement for people recently released from incarceration; ReHire Colorado partner",
  "CDHS ReHire Colorado partner list (copied 2026-12-02); address from CEO's Denver location page", "https://www.ceoworks.org/locations/denver",
  dict(rehire_colorado="Yes (partner)", hours="Monday-Friday, 8:30 a.m.-4:30 p.m.")),
 ("Center for Employment Opportunities (CEO) - Colorado Springs", "888 Garden of the Gods Road, Suite 110", "Colorado Springs", "80907",
  "719-694-5450", "https://www.ceoworks.org/locations/colorado-springs",
  "Transitional paid work crews, job coaching and full-time job placement for people recently released from incarceration; ReHire Colorado partner",
  "CDHS ReHire Colorado partner list (copied 2026-12-02); address from CEO's Colorado Springs location page",
  "https://www.ceoworks.org/locations/colorado-springs", dict(rehire_colorado="Yes (partner)", hours="Monday-Friday, 8:30 a.m.-4:30 p.m.")),
 ("Bayaud Enterprises", "333 W Bayaud Avenue", "Denver", "80223", None, "https://www.bayaudenterprises.org/",
  "Social enterprises (Business Solutions) providing supported and transitional employment",
  "CO Attorney General Reentry Report (2021) / Rose Community Foundation handout (2024); address: GuideStar, ColoradoGives, NPI registry agree",
  "https://www.bayaudenterprises.org/", {}),
 ("Women's Bean Project", "1300 W Alameda Avenue", "Denver", "80223", None, "https://womensbeanproject.com/",
  "Full-time paid transitional jobs for women facing barriers",
  "Rose Community Foundation handout (2024); address: own website", "https://womensbeanproject.com/", {}),
 ("Mile High WorkShop", "3795 E 38th Avenue, Unit A", "Denver", "80205", None, "https://www.coloradogives.org/organization/MileHighWorkShop",
  "Employment social enterprise and job training for people facing barriers (incl. recovery, reentry)",
  "CO Attorney General Reentry Report (2021); address: ColoradoGives; Second Chance Business Coalition listing",
  "https://www.coloradogives.org/organization/MileHighWorkShop", {}),
 ("Bridge House Ready to Work - Boulder", "4747 Table Mesa Drive", "Boulder", "80305", "303-575-4962", "https://boulderbridgehouse.org/",
  "Paid work in social enterprise + housing (Ready to Work); also in Layer 14",
  "WAGEES partner page", "https://wageesco.org/community-partners/bridge-house-ready-to-work-boulder/", {}),
]
for name, a, city, z, ph, web, svc, src, url, extra in OTHER:
    f, p = geocoded_feature(dict(name=name, address=a, city=city, zip=z, phone=ph, website=web, services=svc), CAT, src, url)
    if p:
        probs.append(p); continue
    f["properties"].update(extra)
    feats.append(f)

write_layer("Social_Enterprises_and_Transitional_Employment.geojson", feats, probs)

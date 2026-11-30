"""
Layer 11 - Probation and Parole Offices

PROVENANCE SUMMARY (full write-up: Data/sources/11_Probation_and_Parole.md)
  Probation : Colorado Judicial Branch probation location page for each of the
              64 counties (coloradojudicial.gov), downloaded 2026-11-13 to
              Data/raw/judicial/*.html; list of URLs in Data/raw/judicial/found.json.
              Address parsed from each page's "Address ... CO 8xxxx" block.
  Parole    : CDOC Division of Adult Parole "Parole Offices" page (19 offices;
              18 with addresses - West Denver has none listed). Copied by
              project staff 2026-11-30: Data/raw/cdoc_parole_offices_2026-11-30.txt.
              Counties each office covers: WAGEES Adult Parole Locations page.
  Coords    : Census geocoder (OpenStreetMap fallback).
"""
import glob, html, json, os, re
from common import geocoded_feature, geocode, make_feature, write_layer, RAW

CAT = "Probation and Parole Offices"
JD = os.path.join(RAW, "judicial")
found = json.load(open(os.path.join(JD, "found.json")))

def page_for(county):
    for fn in glob.glob(os.path.join(JD, "*.html")):
        b = os.path.basename(fn)
        if b.startswith(county + "-"):
            return fn

feats, probs, seen, no_office = [], [], {}, []
for county, url in sorted(found.items()):
    fn = page_for(county)
    t = open(fn, encoding="utf-8", errors="ignore").read()
    # Pages use structured address markup (Drupal address field):
    #   <span class="address-line1">, <span class="locality">, <span class="postal-code">
    def field(cls):
        m = re.search(r'class="[^"]*\b' + cls + r'\b[^"]*"[^>]*>([^<]*)', t)
        return html.unescape(m.group(1)).strip() if m else ""
    street, city, z = field("address-line1"), field("locality"), field("postal-code")
    line2 = field("address-line2")
    tm = re.search(r"<title>([^<|]+)", t)
    title = html.unescape(tm.group(1)).strip() if tm else county.title() + " Probation"
    if not (street and city):
        no_office.append(county)
        continue
    if line2 and not street[0].isdigit() and line2[0].isdigit():
        street, line2 = line2, street            # line1 was a building name
    if line2 and not re.match(r"P\.?\s?O\.?\s*Box", line2, re.I):
        street = f"{street}, {line2}"
    if city == "Las Amimas":                     # typo on the Judicial page
        city = "Las Animas"
    key = (street.lower(), city.lower())
    cname = county.replace("-", " ").title()
    if key in seen:                       # several counties share one office
        seen[key]["properties"]["counties_served"] += ", " + cname
        continue
    rec = dict(name=title, address=street, city=city, zip=z, county=cname)
    f, p = geocoded_feature(rec, CAT, "Colorado Judicial Branch, county probation location page", url)
    if p: probs.append(p); continue
    f["properties"].update(office_type="Probation (Colorado Judicial Branch)", counties_served=cname)
    seen[key] = f
    feats.append(f)
# Denver: county page lists phone numbers only; address from the Judicial
# Branch "Denver Adult Probation" location listing (via search; site later
# rate-limited this session) - 303 W. Colfax Ave., 5th Floor.
f, p = geocoded_feature(dict(name="Denver Adult Probation", address="303 W Colfax Avenue, 5th Floor", city="Denver",
                             zip="80204", county="Denver", phone="303-607-7104"), CAT,
                        "Colorado Judicial Branch, Denver Adult Probation location listing",
                        "https://www.coloradojudicial.gov/location/denver-adult-probation")
if not p:
    f["properties"].update(office_type="Probation (Colorado Judicial Branch)", counties_served="Denver (district court); Denver County Court probation: 720-913-8300")
    feats.append(f)
# Counties whose page names the district office that serves them
SERVED = {"baca": "Prowers", "cheyenne": "Prowers", "kiowa": "Prowers",
          "hinsdale": "Montrose", "ouray": "Montrose"}
for c, host in SERVED.items():
    for f in feats:
        if f["properties"].get("county") == host:
            f["properties"]["counties_served"] += ", " + c.title()
print("probation offices:", len(feats))
print("counties with no office page address:", no_office)

# ---- CDOC Adult Parole -------------------------------------------------------
# Office list, addresses, phones and hours: CDOC Division of Adult Parole,
# "Parole Offices" page. cdoc.colorado.gov blocks automated tools, so project
# staff copied the page on 2026-11-30: Data/raw/cdoc_parole_offices_2026-11-30.txt
PAROLE_URL = "https://cdoc.colorado.gov/parole-and-re-entry-services/general-information/parole-offices"
PAROLE_SRC = "CDOC Division of Adult Parole, Parole Offices page"
PAROLE_VERIFIED = "Official CDOC parole office list, copied from the CDOC page by project staff 2026-11-30"
PAROLE_RAW = os.path.join(RAW, "cdoc_parole_offices_2026-11-30.txt")
# Counties each office covers: not on the CDOC page; from the WAGEES "Adult
# Parole Locations" page (wageesco.org/find-by-location, LCCL, 2025).
WAGEES_URL = "https://wageesco.org/find-by-location/"
COVER = {
 "Alamosa": "Alamosa, Conejos, Costilla, Mineral, Rio Grande, Saguache", "Aurora": "Aurora",
 "Canon City": "Fremont area", "Colorado Springs": "El Paso area", "Craig": "Eagle, Moffat, Rio Blanco, Routt",
 "Denver (Broadway)": "Denver", "Durango": "Archuleta, Dolores, La Plata, Montezuma, San Juan",
 "Englewood": "Arapahoe, Douglas, Elbert, south Jefferson", "Fort Collins": "Larimer, Jackson",
 "Grand Junction": "Delta, Garfield, Gunnison, Hinsdale, Mesa, Montrose, Ouray, Pitkin, San Miguel",
 "Greeley": "Northern and eastern Weld", "La Junta": "Baca, Bent, Cheyenne, Crowley, Huerfano, Kiowa, Kit Carson, Las Animas, Lincoln, Otero, Prowers",
 "Longmont": "Boulder, southern Weld", "Montrose": "Montrose area", "Pueblo": "Pueblo area",
 "Rifle": "Eagle, Garfield", "Sterling": "Morgan, Logan, Sedgwick, Phillips, Washington, Yuma",
 "Westminster": "Adams, Broomfield, Clear Creek, Gilpin, Grand, north Jefferson, Summit",
}
PAROLE_NOTES = {
 "Montrose": ("81401", "CDOC page gives ZIP 81414 (Cory); Aerotech Parkway is in Montrose, 81401, used for locating it."),
 "Canon City": (None, "CDOC Parole Offices page gives 110 Main St; a CDOC RESTORE page gives 121 Main St. Map uses 110."),
}


def phone10(s):
    d = re.sub(r"\D", "", s or "")
    return f"{d[:3]}-{d[3:6]}-{d[6:10]}" if len(d) >= 10 else None


def parse_parole(text):
    lines = [l.strip() for l in text.splitlines()]
    offices = []
    for i, l in enumerate(lines):
        m = re.match(r"^([A-Z][A-Za-z ]+) Parole Office$", l)
        if not m:
            continue
        o = dict(city=m.group(1), addr=[])
        for nxt in lines[i + 1:]:
            if not nxt:
                continue
            if nxt.startswith("Phone"):
                ph = re.search(r"Phone:?\s*([^|]+)", nxt); fx = re.search(r"Fax:\s*(.+)$", nxt)
                o["phone"], o["fax"] = phone10(ph.group(1)), phone10(fx.group(1)) if fx else None
            elif nxt.startswith("Office Hours:"):
                o["hours"] = nxt.split(":", 1)[1].strip()
            elif re.search(r"Manager\s*$", nxt):
                o["manager"] = re.sub(r"\s+", " ", nxt.replace(" - ", ", ")); break
            elif "phone" not in o:
                o["addr"].append(nxt)
        offices.append(o)
    return offices


ptext = open(PAROLE_RAW, encoding="utf-8").read()
parole = parse_parole(ptext)
# Broadway (downtown Denver) office: at the Adult Parole Headquarters address,
# 940 Broadway (the page's Housing and Stabilization Unit lists its manager).
parole.append(dict(city="Denver (Broadway)", addr=["940 Broadway, Denver, CO 80203"], phone="303-763-2420",
                   fax="303-831-9015", manager="Dana Sweeney, Manager"))
print("parole offices on CDOC page:", len(parole), "(West Denver is named on the page but has no address listed)")

for o in parole:
    full = ", ".join(o["addr"])
    m = re.match(r"^(.*),\s*([A-Za-z ]+),\s*CO\s+(\d{5})$", full)
    if not m:
        probs.append(f"PAROLE ADDRESS NOT PARSED: {o['city']} | {full}"); continue
    street, city, z = m.group(1).strip(" ,").replace(".", ""), m.group(2).strip(), m.group(3)
    gzip, note = PAROLE_NOTES.get(o["city"], (None, None))
    name = f"{o['city']} Parole Office (CDOC Division of Adult Parole)"
    f, p = geocoded_feature(dict(name=name, address=street, city=city, zip=gzip or z, phone=o.get("phone"),
                                 verified=PAROLE_VERIFIED), CAT, PAROLE_SRC, PAROLE_URL)
    if p:
        probs.append(p); continue
    f["properties"]["zip"] = z                        # show the ZIP as CDOC lists it
    f["properties"].update({k: v for k, v in dict(
        office_type="Parole (CDOC Division of Adult Parole)", fax=o.get("fax"), hours=o.get("hours"),
        manager=o.get("manager"),
        counties_served=COVER.get(o["city"]), counties_served_source="WAGEES Adult Parole Locations page" if o["city"] in COVER else None,
        corrections_note=note,
        status_note="If your parole agreement doesn't name an office, call CWISE at 1-800-426-9143 (CDOC).").items() if v})
    feats.append(f)

write_layer("Probation_and_Parole_Offices.geojson", feats, probs)

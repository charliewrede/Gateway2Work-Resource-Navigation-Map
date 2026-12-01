"""
Layer 19 - Human Services Departments (county departments of human / social services)

PROVENANCE SUMMARY (full write-up: Data/sources/19_Human_Services.md)
  Source : Colorado Department of Human Services, "Contact your county human services
           department", https://cdhs.colorado.gov/contact-your-county-human-services-department
           cdhs.colorado.gov blocks automated tools, so project staff copied the page on
           2026-12-01: Data/raw/cdhs_county_human_services_2026-12-01.txt (unchanged).
           64 counties + Southern Ute and Ute Mountain Ute tribal social services.
  Points : one per office listed (some counties list several). Offices listed for more
           than one county (Mineral + Rio Grande, same address) become one point.
  Coords : U.S. Census geocoder (OpenStreetMap fallback).
"""
import os, re
from common import RAW, geocode, geocoded_feature, make_feature, write_layer

CAT = "Human Services Departments"
SRC = "Colorado Department of Human Services, Contact your county human services department"
URL = "https://cdhs.colorado.gov/contact-your-county-human-services-department"
VERIFIED = "Official CDHS county contact list, copied from the CDHS page by project staff 2026-12-01"
FILE = os.path.join(RAW, "cdhs_county_human_services_2026-12-01.txt")
SERVICES = ("County human services: food assistance (SNAP), Health First Colorado (Medicaid) enrollment, "
            "cash assistance (Colorado Works/TANF), child care assistance (CCCAP), Old Age Pension and adult "
            "financial aid, child support, and child and adult protective services. Apply in person, by phone, "
            "or online at Colorado PEAK (co.gov/peak).")
TRIBAL = "Tribal social services (serves tribal members; ask about eligibility)"

# Address written differently only for the geocoder (popup shows the CDHS text).
GEOCODE_AS = {"8560 Road 7.2": "8560 Rd 7.2"}
CITY = re.compile(r"^(.+?),?\s+CO\s+(\d{5})$")
PHONE = re.compile(r"^Phone:\s*(.+)$")
STREET = re.compile(r"^(?:Address:\s*)?(0?\d[\w\-/.]*\s.+)$")


def blocks(text):
    text = text.split("-" * 70, 1)[1].replace("(opens in new window)", "")
    # a few headings run on from the previous line ("...5 p.m.Kit Carson County")
    text = re.sub(r"(?<=[.a-z])((?:[A-Z][a-z]+ )+(?:County|Tribe))\n", r"\n\1\n", text)
    lines = [l.strip() for l in text.splitlines()]
    starts = [i for i, l in enumerate(lines) if re.match(r"^(?:[A-Z][a-z]+ )+(?:County|Tribe)$", l)
              and any(x.startswith("Website:") for x in lines[i + 1:i + 4])]
    for a, b in zip(starts, starts[1:] + [len(lines)]):
        yield lines[a], [l for l in lines[a + 1:b] if l]


def parse(head, body):
    dept = next((l[8:].strip() for l in body if l.startswith("Website:")), head)
    note = next((l[5:].strip() for l in body if l.startswith("Note:")), None)
    addrs, phones, hours, closed = [], [], [], []
    for i, l in enumerate(body):
        m = CITY.match(l)
        if m and i and STREET.match(body[i - 1]):
            street = STREET.match(body[i - 1]).group(1)
            prev = body[i - 2] if i >= 2 else ""
            building = prev if prev and not re.match(r"^(Address|Addresses|Phone|Hours|Website|Note)", prev) \
                and not prev.lower().endswith("office") and not CITY.match(prev) else None
            label = next((body[k] for k in range(i - 1, -1, -1) if body[k].lower().endswith(" office")), None)
            addrs.append(dict(idx=i, street=street, city=m.group(1).strip(), zip=m.group(2), building=building, label=label))
        elif PHONE.match(l):
            phones.append((i, PHONE.match(l).group(1).strip()))
        elif l.startswith("Hours"):
            hours.append((i, l.split(":", 1)[1].strip() + (" " + body[i + 1] if i + 1 < len(body) and body[i + 1].startswith("Fridays") else "")))
        elif "TEMPORARILY CLOSED" in l.upper():
            closed.append(i)
    for n, a in enumerate(addrs):
        nxt = addrs[n + 1]["idx"] if n + 1 < len(addrs) else 10 ** 6
        prev_city = addrs[n - 1]["idx"] if n else -1
        if len(phones) <= 1:
            a["phone"] = phones[0][1] if phones else None
        elif phones[0][0] < addrs[0]["idx"]:                     # phone listed before each office
            a["phone"] = [p for i, p in phones if prev_city < i < a["idx"]][-1:] or [phones[0][1]]
            a["phone"] = a["phone"][0]
        else:                                                   # phone listed after each office
            a["phone"] = next((p for i, p in phones if a["idx"] < i < nxt), phones[-1][1])
        own = [h for i, h in hours if a["idx"] < i < nxt]
        a["hours"] = own[0] if own and len(hours) > 1 else (hours[0][1] if hours else None)
        a["closed"] = any(a["idx"] < i < nxt for i in closed)
    return dict(county=head, dept=dept, note=note, offices=addrs)


recs = [parse(h, b) for h, b in blocks(open(FILE, encoding="utf-8").read())]
counties = [r for r in recs if r["county"].endswith("County")]
assert len(counties) == 64, len(counties)
for r in recs:
    assert r["offices"], f"no address parsed: {r['county']}"
print(f"CDHS list: {len(counties)} counties + {len(recs) - len(counties)} tribal programs; "
      f"{sum(len(r['offices']) for r in recs)} offices")

# merge offices listed under more than one county (same street + city)
sites = {}
for r in recs:
    for o in r["offices"]:
        k = (o["street"].lower(), o["city"].lower())
        s = sites.setdefault(k, dict(o, depts=[], counties=[], notes=[]))
        s["depts"].append(r["dept"]); s["counties"].append(r["county"].replace(" County", ""))
        if r["note"]: s["notes"].append(r["note"])

feats, probs, skipped = [], [], []
multi = {}
for s in sites.values():
    multi[s["depts"][0]] = multi.get(s["depts"][0], 0) + 1
for s in sites.values():
    dept = s["depts"][0]
    if s["closed"]:
        skipped.append(f"{dept} - {s['city']} ({s['street']}): listed as TEMPORARILY CLOSED"); continue
    tribal = s["counties"][0].endswith("Tribe")
    county_word = s["counties"][0].split()[0] if not tribal else None
    same_city = sum(1 for t in sites.values() if t["depts"][0] == dept and t["city"] == s["city"])
    if len(s["counties"]) > 1:                       # one office listed for several counties
        name = f"{' and '.join(s['counties'])} Counties Department of Social Services (shared)"
    elif county_word and county_word not in dept:    # e.g. Hinsdale's office of the Gunnison department
        name = f"{s['counties'][0]} County office ({dept})"
    elif multi[dept] > 1:
        name = f"{dept} - " + (s["street"].split(",")[0] if same_city > 1 else f"{s['city']} office")
    else:
        name = dept
    rec = dict(name=name, address=s["street"], city=s["city"], zip=s["zip"], phone=s["phone"],
               services=TRIBAL if tribal else SERVICES, verified=VERIFIED)
    f, p = geocoded_feature(dict(rec, address=GEOCODE_AS.get(s["street"], s["street"])), CAT, SRC, URL)
    if f:
        f["properties"]["address"] = s["street"]
    else:                                            # address not found by any geocoder: town center, flagged
        lon, lat, _, _ = geocode(f"{s['city']}, Colorado")
        f = make_feature(lon, lat, category=CAT, source=SRC, source_url=URL,
                         geocode="APPROXIMATE - town center (street address did not geocode)", **rec)
        print(f"  town center used: {name} | {s['street']}, {s['city']}")
    f["properties"].update({k: v for k, v in dict(
        counties_served=", ".join(dict.fromkeys(s["counties"])), hours=s["hours"], building=s["building"],
        office_type="Tribal social services" if tribal else "County human services",
        status_note="; ".join(dict.fromkeys(s["notes"])) or None).items() if v})
    feats.append(f)
for x in skipped:
    print("  not mapped:", x)
write_layer("Human_Services_Departments.geojson", feats, probs)

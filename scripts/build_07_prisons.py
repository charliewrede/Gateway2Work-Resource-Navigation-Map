"""
Layer 7 - Prisons (state, private-contract and federal correctional facilities)

PROVENANCE SUMMARY (full write-up: Data/sources/07_Prisons.md)
  BASE (authoritative): HIFLD Prison Boundaries - "Prison_Points" (FEMA,
      item updated 2022-10-28). Every Colorado record with TYPE STATE or
      FEDERAL and STATUS OPEN is mapped, at its HIFLD point, with HIFLD's
      security level, capacity, phone and type - EXCEPT the records listed
      in EXCLUDE (each with its reason).
  UPDATES (only where a newer official source shows a change since HIFLD's
      2017-2019 records; each change is written to the feature's
      corrections_note):
    - CDOC "Facility Address List" (March 2025): current facility names and
      addresses; facilities not on it are treated as closed.
      Data/raw/cdoc_facility_address_list_2025-03.pdf
    - Federal Bureau of Prisons locations feed: current federal names, phones
      and web pages.  Data/raw/bop_locations.json
    - CoreCivic facility pages: private prisons holding CDOC inmates.
  Coordinates: HIFLD point (center of the facility footprint). Each is checked
      against a Census geocode of the street address where one can be matched.
"""
import json, math, os, re
from common import (arcgis_query, geocode, make_feature, write_layer, RAW,
                    HIFLD_URL, HIFLD_SRC, hifld_date, hifld_value)

CAT = "Prisons"
CDOC_PDF = "https://seams.org/wp-content/uploads/2025/03/Attachment-A-Facilty-Address-List.pdf"
BOP_FEED = "https://www.bop.gov/PublicInfo/execute/locations?todo=query&output=json"

hifld = arcgis_query(HIFLD_URL, where="STATE='CO'", raw_name="hifld_prison_points_CO.geojson")
print(f"HIFLD Colorado records: {len(hifld)}")

# HIFLD records left off this layer -----------------------------------------
EXCLUDE = {
    # closed since HIFLD's records (not on CDOC's March 2025 list or CoreCivic's Colorado list)
    "KIT CARSON CORRECTIONAL FACILITY": "closed (CoreCivic, 2016); not on CDOC 2025 list or CoreCivic's Colorado list",
    "CHEYENNE MOUNTAIN RE-ENTRY CENTER": "closed; not on CDOC 2025 list (GEO-operated re-entry center)",
    "COLORADO CORRECTIONAL CENTER": "closed; not on CDOC 2025 list",
    # in HIFLD but a different kind of facility - see the write-up
    "SOUTHERN UTE TRIBAL DETENTION CENTER": "tribal jail, not a prison (candidate for Layer 6 - Jails)",
    "AURORA DETENTION FACILITY": "ICE immigration detention center (GEO), not a criminal prison",
}
YOUTH = "YOUTH SERVICES CENTER"   # Division of Youth Services centers: juvenile, not prisons

# Newer official names/addresses (CDOC March 2025 list) --------------------
# HIFLD name -> (CDOC name, CDOC address, city, zip)
CDOC = {
 "ARKANSAS VALLEY CORRECTIONAL FACILITY": ("Arkansas Valley Correctional Facility", "12750 Hwy 96 at Lane 13", "Ordway", "81034"),
 "ARROWHEAD CORRECTIONAL CENTER": ("Arrowhead Correctional Center", "57500 East Highway 50 & Evans Road", "Canon City", "81212"),
 "BUENA VISTA CORRECTIONAL FACILITY": ("Buena Vista Correctional Complex", "15125 Hwy 24 & 285", "Buena Vista", "81211"),
 "CENTENNIAL CORRECTIONAL FACILITY": ("Centennial Correctional Facility", "57500 East Highway 50 & Evans Road", "Canon City", "81212"),
 "COLORADO STATE PENITENTIARY": ("Colorado State Penitentiary", "57500 East Highway 50 & Evans Road", "Canon City", "81212"),
 "COLORADO TERRITORIAL CORRECTIONAL FACILITY": ("Colorado Territorial Correctional Facility", "275 West Hwy 50", "Canon City", "81212"),
 "DELTA CORRECTIONAL CENTER": ("Delta Correctional Center", "11363 Lockhart Road", "Delta", "81416"),
 "DENVER RECEPTION AND DIAGNOSTIC CENTER": ("Denver Reception & Diagnostic Center", "10900 Smith Road", "Denver", "80239"),
 "DENVER WOMENS CORRECTIONAL FACILITY": ("Denver Women's Correctional Facility", "3600 Havana Street", "Denver", "80239"),
 "FOUR MILE CORRECTIONAL CENTER": ("Four Mile Correctional Center", "57500 East Highway 50 & Evans Road", "Canon City", "81212"),
 "FREMONT CORRECTIONAL FACILITY": ("Fremont Correctional Facility", "57500 East Highway 50 & Evans Road", "Canon City", "81212"),
 "LA VISTA CORRECTIONAL FACILITY": ("La Vista Correctional Facility", "1401 West 17th Street", "Pueblo", "81003"),
 "LIMON CORRECTIONAL FACILITY": ("Limon Correctional Facility", "49030 State Hwy 71", "Limon", "80826"),
 "RIFLE CORRECTIONAL CENTER": ("Rifle Correctional Center", "200 County Road 219", "Rifle", "81650"),
 "SAN CARLOS CORRECTIONAL FACILITY": ("San Carlos Correctional Facility", "1410 West 13th Street", "Pueblo", "81003"),
 "STERLING CORRECTIONAL FACILITY": ("Sterling Correctional Facility", "12101 Hwy 61", "Sterling", "80751"),
 "TRINIDAD CORRECTIONAL FACILITY": ("Trinidad Correctional Facility", "21000 Hwy 350 East", "Model", "81059"),
 "YOUTHFUL OFFENDER SYSTEM": ("Youthful Offender System", "1300 West 13th Street", "Pueblo", "81003"),
}
# Not on the CDOC address list but still operating (other newer sources)
OTHER = {
 "SKYLINE CORRECTIONAL CENTER": dict(
     name="The Beacon at Skyline Correctional Center", address="East Canon Complex",
     note="Reopened as 'The Beacon at Skyline' (Wikipedia 'Skyline Correctional Center'; Denver7, 2025). "
          "Not on CDOC's March 2025 address list (shares CTCF administration); reported proposed for closure in 2025."),
}
PRIVATE = {   # CoreCivic prisons holding CDOC inmates under contract
 "BENT COUNTY CORRECTIONAL FACILITY": ("11560 Road FF.75", "https://www.corecivic.com/facilities/bent-county-correctional-facility"),
 "CROWLEY COUNTY CORRECTIONAL FACILITY": ("6564 Highway 96", "https://www.corecivic.com/facilities/crowley-county-correctional-facility"),
}
STATUS_NOTES = {
 "RIFLE CORRECTIONAL CENTER": "Proposed for closure in 2025 budget talks; the Joint Budget Committee voted 2025-03-06 to keep Rifle and Delta open (KVNF). Evacuated Aug 2025 for the Lee Fire; inmates returned (CDOC press release). CDOC still lists it among its 19 state facilities.",
 "DELTA CORRECTIONAL CENTER": "Possible closure discussed in 2025; the Joint Budget Committee voted 2025-03-06 to keep Delta and Rifle open (KVNF, 2025-03-06). CDOC still lists it among its facilities.",
 "SKYLINE CORRECTIONAL CENTER": "Not on CDOC's Mar 2025 address list and proposed for closure in Jan 2025 budget talks; CDOC's facility page and Canon City facility list still show it (Dec 2026). Confirm status by phone.",
 "FCI ENGLEWOOD CAMP": "A Dec 2024 BOP notice listed the FCI Englewood satellite camp for deactivation. Confirm whether the camp still operates.",
}

# CDOC facility web pages (2026-12-10). cdoc.colorado.gov blocks automated
# tools, so these URLs were taken from web-search results that list the page
# itself; where no facility page turned up, the CDOC group page is used.
CDOC_WEB = "https://cdoc.colorado.gov/facilities/"
WEB = {
 "Arkansas Valley Correctional Facility": "arkansas-valley-correctional-facility",
 "Arrowhead Correctional Center": "canon-city/arrowhead-correctional-center",
 "Centennial Correctional Facility": "canon-city/centennial-correctional-facility",
 "Colorado State Penitentiary": "canon-city/colorado-state-penitentiary",
 "Colorado Territorial Correctional Facility": "canon-city/colorado-territorial-correctional-facility",
 "Four Mile Correctional Center": "canon-city/four-mile-correctional-center",
 "Fremont Correctional Facility": "canon-city/fremont-correctional-facility",
 "The Beacon at Skyline Correctional Center": "canon-city/skyline-correctional-center",
 "Denver Reception & Diagnostic Center": "denver-complex/denver-reception-diagnostic-center",
 "Denver Women's Correctional Facility": "denver-complex/denver-womens-correctional-facility",
 "La Vista Correctional Facility": "pueblo-campus/la-vista-correctional-facility",
 "San Carlos Correctional Facility": "pueblo-campus",          # campus page (no facility page found)
 "Youthful Offender System": "pueblo-campus",                  # campus page (no facility page found)
 "Limon Correctional Facility": "limon-correctional-facility",
 "Rifle Correctional Center": "rifle-correctional-center",
 "Trinidad Correctional Facility": "trinidad-correctional-facility",
 "Buena Vista Correctional Complex": "",                       # main Facilities page (no facility page found)
 "Delta Correctional Center": "",
 "Sterling Correctional Facility": "",
}

# Federal: BOP feed code for each HIFLD record (newer names, phones, pages)
bop = {b["code"]: b for b in json.load(open(os.path.join(RAW, "bop_locations.json"), encoding="latin1"))["Locations"]
       if b.get("state") == "CO"}
BOP = {"FCI ENGLEWOOD": "ENG", "FCI FLORENCE": "FLF", "USP FLORENCE ADMAX": "FLM", "USP FLORENCE HIGH": "FLP"}
FED_NAMES = {   # satellite units BOP lists under their parent institution
 "FCI ENGLEWOOD CAMP": ("FCI Englewood - Minimum Security Camp", "ENG"),
 "FCI ENGLEWOOD DETENTION CENTER": ("FCI Englewood - Detention Center", "ENG"),
 "FCI FLORENCE CAMP": ("FPC Florence (minimum-security camp)", "FLF"),
}


def km(a, b):
    return math.hypot((a[0] - b[0]) * 111.32 * math.cos(math.radians(a[1])), (a[1] - b[1]) * 110.57)


def title(s):
    if not s:
        return s
    t = s.title().replace("'S", "'s").replace("Us Highway", "US Highway")
    for w in ("Fci", "Usp", "Fpc", "Admax"):
        t = re.sub(rf"\b{w}\b", w.upper(), t)
    return re.sub(r"(\d)(St|Nd|Rd|Th)\b", lambda m: m.group(1) + m.group(2).lower(), t)


ABBR = [("highway", "hwy"), ("street", "st"), ("avenue", "ave"), ("road", "rd"), (" and ", " & "),
        ("united states", "us"), ("boulevard", "blvd"), (" south", ""), ("womens", "women's"),
        ("us hwy", "hwy"), (" - ", " ")]


def same(a, b):
    """True when two names/addresses differ only in formatting (case, punctuation, abbreviations)."""
    def norm(x):
        x = " " + (x or "").lower().replace(".", "").replace(",", "") + " "
        for long_, short in ABBR:
            x = x.replace(long_, short)
        return re.sub(r"\s+", " ", x).strip()
    return norm(a) == norm(b)


def phone(s):
    d = re.sub(r"\D", "", s or "")
    return f"{d[:3]}-{d[3:6]}-{d[6:10]}" if len(d) == 10 else s


feats, problems, excluded = [], [], []
for h in hifld:
    p = h["properties"]
    n = p["NAME"]
    if p["TYPE"] not in ("STATE", "FEDERAL"):
        continue
    if YOUTH in n:
        excluded.append(f"{n}: Division of Youth Services center (juvenile)"); continue
    if p["STATUS"] != "OPEN":
        excluded.append(f"{n}: HIFLD status {p['STATUS']}"); continue
    if n in EXCLUDE:
        excluded.append(f"{n}: {EXCLUDE[n]}"); continue

    # start from the HIFLD record
    rec = dict(name=title(n), address=title(p["ADDRESS"]), city=title(p["CITY"]), zip=p["ZIP"],
               phone=phone(hifld_value(p["TELEPHONE"])), website=None)
    changes, source, src_url = [], HIFLD_SRC, HIFLD_URL
    if p["TYPE"] == "STATE" and n in PRIVATE:
        operator = "CoreCivic (private) - houses CDOC inmates under contract"
        addr, url = PRIVATE[n]
        if not same(addr, p["ADDRESS"]):
            changes.append(f"address from CoreCivic page (HIFLD: {title(p['ADDRESS'])})")
        rec.update(address=addr, website=url)
        source += "; operator from CoreCivic facility page"
    elif p["TYPE"] == "STATE":
        operator = "Colorado Department of Corrections (state-operated)"
        if n in CDOC:
            cname, caddr, ccity, czip = CDOC[n]
            if not same(cname, rec["name"]):
                changes.append(f"name from CDOC 2025 list (HIFLD: {rec['name']})")
            if not same(caddr, p["ADDRESS"]):
                changes.append(f"address from CDOC 2025 list (HIFLD: {rec['address']})")
            rec.update(name=cname, address=caddr, city=ccity, zip=czip)
            source += "; name/address checked against CDOC Facility Address List (Mar 2025)"
        elif n in OTHER:
            o = OTHER[n]
            changes.append(f"name updated (HIFLD: {rec['name']}). {o['note']}")
            rec.update(name=o["name"], address=o["address"])
            source += "; current name from Wikipedia / Denver7 (2025)"
        else:
            problems.append(f"STATE record with no newer source - review: {n}")
    else:
        operator = "Federal Bureau of Prisons"
        code = BOP.get(n) or FED_NAMES.get(n, (None, None))[1]
        b = bop.get(code)
        if n in FED_NAMES:
            rec["name"] = FED_NAMES[n][0]
        elif b:
            if not same(b["nameTitle"].strip(), rec["name"]):
                changes.append(f"name from BOP (HIFLD: {rec['name']})")
            rec["name"] = b["nameTitle"].replace("  ", " ").strip()
        if b:
            rec.update(phone=phone(b.get("phoneNumber")) or rec["phone"],
                       website=("https://www.bop.gov" + b["url"]) if b.get("url", "").startswith("/") else b.get("url"))
            source += "; name, phone and web page from BOP locations feed"

    if operator.startswith("Colorado Department") and rec["name"] in WEB:
        rec["website"] = CDOC_WEB + WEB[rec["name"]]
    x, y = h["geometry"]["coordinates"][:2]
    check = None
    if rec["address"] and rec["address"][0].isdigit():
        glon, glat, gm, _ = geocode(f"{rec['address']}, {rec['city']}, CO {rec['zip']}")
        if glon is not None:
            d = km((x, y), (glon, glat))
            check = f"HIFLD point is {d:.1f} km from Census geocode of address"
            if d > 3:
                problems.append(f"{rec['name']}: HIFLD vs Census differ by {d:.1f} km - reviewed")
    feats.append(make_feature(x, y, category=CAT, operator=operator,
        facility_type=p["TYPE"].title(), security_level=title(hifld_value(p["SECURELVL"])),
        capacity=hifld_value(p["CAPACITY"]),
        source=source, source_url=src_url,
        geocode="HIFLD Prison Boundaries footprint centroid", verified=check,
        status_note=STATUS_NOTES.get(n), corrections_note="; ".join(changes) or None,
        hifld_name=n, hifld_source_date=hifld_date(p["SOURCEDATE"]),
        hifld_validated=hifld_date(p["VAL_DATE"]), **rec))

write_layer("Prisons.geojson", feats, problems)
print("\nHIFLD records not mapped:")
for e in excluded:
    print("  -", e)

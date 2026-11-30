"""
Layer 14 - Recovery Residences and Transitional Housing

PROVENANCE SUMMARY (full write-up: Data/sources/14_Recovery_Residences.md)
  NOTE: this layer is due for a major rebuild; this version (2026-11-30) keeps
  the 2026-11-13 Oxford House summary and adds the 3 sites from the retired
  Layer 12 (Halfway Houses and Transitional Housing).

  Part A - Oxford House recovery homes (PRIVACY-PROTECTED, CITY LEVEL)
    Source  : Oxford House vacancy directory, Colorado, queried by county
              (https://www.oxfordvacancies.com/?state=CO&county=...), 2026-11-13.
              Only aggregated counts per city were stored
              (Data/raw/oxford_house_CO_by_city.json); house names, street
              addresses and resident contact details were deliberately NOT saved.
    Points  : one point per city at the city center, showing houses and beds.
    Why not the state list : BHA's certified recovery residence list
              (bha.colorado.gov/certified-recovery-residences) blocks automated access.

  Part B - Reentry transitional housing programs (from former Layer 12, 2026-11-13)
    These are programs/facilities with published addresses, not private homes,
    so they are mapped at their street address.
    Federal halfway house : BOP Residential Reentry Center feed
              https://www.bop.gov/PublicInfo/execute/rrc?todo=query&output=json
              (Data/raw/bop_rrc.json); the only Colorado RRC. Coordinates from BOP.
    Bridge House Ready to Work (Boulder, Aurora) : WAGEES partner page
              https://wageesco.org/community-partners/bridge-house-ready-to-work-boulder/
"""
import json, os
from common import geocode, geocoded_feature, make_feature, write_layer, RAW

CAT = "Recovery Residences and Transitional Housing"
OUT = "Recovery_Residences.geojson"
feats, probs = [], []

# ---------------- Part A: Oxford Houses, aggregated to city ----------------
d = json.load(open(os.path.join(RAW, "oxford_house_CO_by_city.json")))
cities = dict(d["by_city"])
# The Douglas County query returned no rows; the statewide page showed one
# Castle Rock house (9 beds, men) - added from that first statewide pull.
cities.setdefault("Castle Rock", {"county": "Douglas", "houses": 1, "beds": 9, "types": {"Men": 1}})

for city, v in sorted(cities.items()):
    lon, lat, gm, _ = geocode(f"{city}, Colorado")
    feats.append(make_feature(lon, lat, name=f"Oxford Houses - {city} ({v['houses']} houses, {v['beds']} beds)",
        category=CAT, housing_type="Oxford House recovery homes (city summary)", city=city, county=v["county"],
        oxford_houses=v["houses"], beds=v["beds"],
        house_types=", ".join(f"{k}: {n}" for k, n in v["types"].items()),
        website="https://www.oxfordvacancies.com/?state=CO",
        services="Peer-run, self-supporting recovery homes (Oxford House model); apply online",
        source="Oxford House vacancy directory (aggregated to city)", source_url=d["source"],
        geocode="APPROXIMATE - city center (individual homes intentionally not mapped)"))
print("Oxford houses:", sum(v["houses"] for v in cities.values()), "beds:", sum(v["beds"] for v in cities.values()))

# ---------------- Part B: reentry transitional housing (former Layer 12) ----
rrc = json.load(open(os.path.join(RAW, "bop_rrc.json"), encoding="latin1"))["RRC"]
for r in rrc:
    if r["state"] != "CO":
        continue
    feats.append(make_feature(float(r["longitude"]), float(r["latitude"]), name=r["name"],
        category=CAT, housing_type="Federal Residential Reentry Center (BOP halfway house)",
        address=r["address"], city=r["city"].title(), zip=r["zipCode"], phone=r["phoneNum"], website=r.get("contractWebSite"),
        beds=f"{r['totalBeds']} ({r['maleBeds']} male, {r['femaleBeds']} female)", contract_expires=r["expirationDate"],
        source="Federal Bureau of Prisons RRC feed", source_url="https://www.bop.gov/PublicInfo/execute/rrc?todo=query&output=json",
        geocode="source (BOP)"))

W = "https://wageesco.org/community-partners/bridge-house-ready-to-work-boulder/"
for name, a, city, z in [("Bridge House Ready to Work - Boulder", "4747 Table Mesa Drive", "Boulder", "80305"),
                         ("Bridge House Ready to Work - Aurora", "3176 S Peoria Court", "Aurora", "80014")]:
    f, p = geocoded_feature(dict(name=name, address=a, city=city, zip=z, phone="303-575-4962",
                                 website="https://boulderbridgehouse.org/",
                                 services="Paid work + transitional housing program; WAGEES partner (Boulder, Aurora, Englewood)"),
                            CAT, "Colorado WAGEES Community Partners roster (wageesco.org, LCCL)", W)
    if p: probs.append(p); continue
    f["properties"]["housing_type"] = "Reentry transitional housing with employment (Ready to Work)"
    feats.append(f)

write_layer(OUT, feats, probs)

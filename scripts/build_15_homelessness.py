"""
Layer 15 - Homelessness and Housing Service Providers

PROVENANCE SUMMARY (full write-up: Data/sources/15_Homelessness.md)
  Main source : 2-1-1 Colorado resource search (Mile High United Way),
                https://search.211colorado.org/ - the search loads only in a browser, so
                project staff copied two sets of results on 2026-12-01, saved unchanged:
                  Data/raw/211_housing_homeless_search_2026-12-01.txt
                  Data/raw/211_housing_homeless_search_2_2026-12-01.txt
                Parsed by two11.py: one point per agency + street address, listing every
                2-1-1 program at that address (description, eligibility, area, hours, phone).
  PRIVACY     : domestic violence / sexual assault services and every "Confidential" or
                "No Physical Address" listing are dropped (two11.py) - never mapped.
  Elsewhere   : sober transitional housing (RecoveryWorks, Providence Network) goes to
                Layer 14 instead (TO_LAYER_14 below).
  Anchors     : regional providers from the 2026-11-13 version, addresses from their own
                websites (ANCHORS). Boulder Shelter for the Homeless and Homeward Alliance
                are now covered by their 2-1-1 listings (same addresses).
  Coords      : U.S. Census geocoder (OpenStreetMap fallback).
"""
import collections, re
import two11
from common import geocode, geocoded_feature, write_layer

CAT = "Homelessness and Housing Service Providers"
TO_LAYER_14 = {"RecoveryWorks", "Providence Network"}

# Regional anchors kept from the 2026-11-13 build (address from the provider's own site).
ANCHORS = [
 ("Denver Rescue Mission (headquarters)", "6100 Smith Road", "Denver", "80216", "https://denverrescuemission.org/", "Emergency shelter, recovery & workforce programs", "provider website"),
 ("Colorado Coalition for the Homeless", "2111 Champa Street", "Denver", "80205", "https://www.coloradocoalition.org/", "Supportive housing, health care, housing navigation", "provider website"),
 ("Catholic Charities of Denver (shelter services, HQ)", "6240 Smith Road", "Denver", "80216", "https://ccdenver.org/", "Samaritan House and other shelters", "provider website"),
 ("Springs Rescue Mission", "5 W Las Vegas Street", "Colorado Springs", "80903", "https://springsrescuemission.org/", "Emergency shelter, recovery, workforce development", "provider website"),
 ("Fort Collins Rescue Mission", "316 Jefferson Street", "Fort Collins", "80524", "https://denverrescuemission.org/", "Emergency shelter (Denver Rescue Mission affiliate)", "provider website"),
 ("Pueblo Rescue Mission", "728 W 4th Street", "Pueblo", "81003", None, "Emergency shelter", "third-party directory (shelterlist.com) - confirm"),
]

# Websites already documented in this project (2-1-1 copies show "View Website" without the link).
WEBSITES = {
 "All Roads Shelter": "https://www.bouldershelter.org/",
 "Homeward Alliance": "https://www.homewardalliance.org/",
 "Denver Rescue Mission": "https://denverrescuemission.org/",
 "Catholic Charities of Denver": "https://ccdenver.org/",
 "Manna": "https://www.mannasoupkitchen.org/",
 "Loaves and Fishes Ministries of Fremont County": "http://lfministries.org/",
 "Jefferson Center for Mental Health": "https://www.jcmh.org/",
 "Springs Rescue Mission": "https://springsrescuemission.org/",
 "Homeward Pikes Peak": "https://homewardpp.org/",
 "North Range Behavioral Health": "https://northrange.org/",
 "Don't Look Back Center": "https://thedontlookbackcenter.org/",
 # Added 2026-12-10: each agency's own site, accepted only when the page title
 # names the agency (or, where the site refuses automated requests, when a
 # nonprofit directory such as GuideStar lists the domain - marked "listed").
 "Advance Pathways": "https://www.advancepathways.org/",
 "Almost Home": "https://www.almosthomeonline.org/",
 "CASA of the 7th Judicial District": "https://www.casa7jd.org/",
 "Catholic Charities Larimer County": "https://ccdenver.org/northern/",
 "Catholic Charities Weld County": "https://ccdenver.org/northern/",
 "Catholic Charities of Central Colorado": "https://www.ccharitiescc.org/",
 "Christ's Body Ministries": "https://www.christsbody.org/",
 "City of Durango": "https://www.durangoco.gov/",
 "City of Greeley": "https://greeleyco.gov/",
 "City of Thornton": "https://www.thorntonco.gov/",
 "City of Wheat Ridge": "https://www.ci.wheatridge.co.us/",
 "Crossroads Ministry of Estes Park": "https://www.crossroadsep.org/",
 "Douglas County Department of Human Services": "https://www.douglasco.gov/human-services/",
 "Emergency Family Assistance Association": "https://efaa.org/",
 "Family Housing Network": "https://familyhousingnetwork.org/",
 "Family Life Services": "https://www.familylifeservices.org/",
 "Family Tree": "https://www.thefamilytree.org/",
 "Gathering Place": "https://www.tgpdenver.org/",
 "Giving Heart Englewood": "https://givingheartenglewood.com/",
 "Grand Valley Catholic Outreach": "https://catholicoutreach.org/",
 "Greeley Family House": "https://www.greeleyfamilyhouse.org/",
 "HOPE Homeless Outreach": "https://www.hopeforlongmont.org/",          # listed (GuideStar)
 "Haven of Hope": "https://www.thoh.org/",
 "Health Solutions": "https://health.solutions/",
 "Homeward Bound of the Grand Valley": "https://www.homewardboundgv.org/",
 "Hope House Canon City": "https://www.hopehousecanoncity.org/",
 "Hope House Colorado": "https://www.hopehousecolorado.org/",
 "Inn Between of Longmont": "https://www.theinnbetween.org/",
 "Ithaka Housing": "https://www.ithakahousing.org/",
 "Jesus on Colfax": "https://www.jesusoncolfax.org/",
 "Joseph Center": "https://www.josephcenter.org/",
 "La Puente": "https://www.lapuentehome.org/",
 "Mater Filius Colorado Springs": "https://materfiliuscs.org/",
 "Mercy Housing": "https://www.mercyhousing.org/",
 "Mile High Behavioral Healthcare": "https://www.mhbhc.org/",
 "Mile High Ministries": "https://www.milehighministries.org/",
 "Movement 5280": "https://www.movement5280.org/",
 "Oak Tree Youth Resources": "https://oaktreeyouthresources.org/",
 "Open Door Ministries": "https://www.odmdenver.org/",
 "Partners In Housing": "https://www.partnersinhousing.org/",
 "Posada of Pueblo": "https://www.posadapueblo.org/",
 "Pueblo Community Health Center Inc": "https://www.pueblochc.org/",
 "SafeSide Recovery": "https://www.safesiderecovery.com/",
 "Salvation Army Colorado Springs Corps": "https://www.salvationarmyusa.org/co/colorado-springs/yuma-street-corps/",
 "Salvation Army Denver Metro": "https://denvermetro.salvationarmy.org/",
 "Senior Support Services": "https://www.seniorsupportservices.org/",
 "St Francis Center": "https://www.sfcdenver.org/",
 "United Way of Weld County": "https://www.unitedway-weld.org/",
 "Urban Peak": "https://www.urbanpeak.org/",
 "Veterans Affairs Eastern Colorado Health Care System": "https://www.va.gov/eastern-colorado-health-care/",
 "Volunteers of America Colorado": "https://www.voacolorado.org/",
 "Volunteers of America Southwest Colorado": "https://www.voasw.org/",
 "Warren Village": "https://www.warrenvillage.org/",
 # No working site found (2026-12-10); Colorado Gives profile instead
 "Family HomeStead": "https://www.coloradogives.org/organization/FamilyHomeStead",
 "Haven House": "https://www.coloradogives.org/organization/HavenHouse",
}
# Anchors that are also 2-1-1 sites (same agency + street): one point, keeping the anchor's name
# (Layer 20 refers to these names).
MERGE = {("Springs Rescue Mission", "5 W Las Vegas St"): "Springs Rescue Mission",
         ("Catholic Charities of Denver", "6240 Smith Rd"): "Catholic Charities of Denver (shelter services, HQ)"}
NOTES = {
 "All Roads Shelter": "Same address as 'Boulder Shelter for the Homeless' in the 2026-11-13 version of this layer",
 "SafeSide Recovery": "2-1-1 lists SafeSide Recovery at 728 and 710 W 4th St, Pueblo - the address the Pueblo Rescue Mission point uses",
}


def phone(s):
    """'(720) 799-9506 (Samaritan House); (303) 742-0828 Ext 1116' -> '720-799-9506 (Samaritan House); 303-742-0828 Ext 1116'"""
    if not s:
        return None
    out = []
    for p in s.split(";"):
        m = re.match(r"\s*\(?(\d{3})\)?[\s.-]*(\d{3})-(\d{4})(.*)", p)
        out.append(f"{m.group(1)}-{m.group(2)}-{m.group(3)}{m.group(4).rstrip()}" if m else p.strip())
    return "; ".join(out)


def build(sites, category, extra=None):
    """2-1-1 sites -> features (used here and by Layer 14)."""
    per_agency = collections.Counter(g["agency"] for g in sites)
    feats, probs, names = [], [], collections.Counter()
    for g in sites:
        c = two11.combine(g)
        name = g["agency"] if per_agency[g["agency"]] == 1 else f"{g['agency']} - {c['titles'][0]}"
        names[name] += 1
        if names[name] > 1 or (per_agency[g["agency"]] > 1 and sum(1 for h in sites if h["agency"] == g["agency"]
                                                                 and two11.combine(h)["titles"][0] == c["titles"][0]) > 1):
            name += f" ({g['address'].split(',')[0]})"
        name = MERGE.get((g["agency"], g["address"].split(",")[0]), name)
        street = re.split(r",\s*(?:#|Ste|Suite|Bldg|1st Fl)", g["address"])[0]
        _, _, _, matched = geocode(f"{street}, {g['city']}, CO")
        z = re.search(r"\b(8\d{4})\b", matched or "")
        f, p = geocoded_feature(dict(name=name, address=g["address"], city=g["city"], zip=z.group(1) if z else None,
                                     phone=phone(c["phone"]), website=WEBSITES.get(g["agency"]),
                                     services=c["services"], verified=two11.VERIFIED),
                                category, two11.SOURCE, two11.URL)
        if p:
            probs.append(p); continue
        f["properties"].update({k: v for k, v in dict(
            agency=g["agency"], programs=" / ".join(c["titles"]), eligibility=c["eligibility"],
            area_served=c["area_served"], hours=c["hours"], corrections_note=NOTES.get(g["agency"]),
            **(extra or {})).items() if v})
        feats.append(f)
    return feats, probs


if __name__ == "__main__":
    recs = two11.listings()
    sites, skipped = two11.sites(recs)
    print(f"2-1-1 listings: {len(recs)}; mappable sites: {len(sites)}; not mapped: {len(skipped)}")
    for a, t, why in skipped:
        print(f"  not mapped - {why}: {a} | {t}")
    feats, probs = build([g for g in sites if g["agency"] not in TO_LAYER_14], CAT)

    for name, a, city, z, web, svc, asrc in ANCHORS:
        if name in MERGE.values():
            continue                       # covered by its 2-1-1 listing (MERGE)
        f, p = geocoded_feature(dict(name=name, address=a, city=city, zip=z, website=web, services=svc),
                                CAT, f"Address source: {asrc}", web or "https://www.shelterlist.com/state/colorado")
        if p: probs.append(p); continue
        if "confirm" in asrc:
            f["properties"]["status_note"] = "Address from third-party directory only; confirm."
        feats.append(f)
    write_layer("Homelessness_and_Housing_Services.geojson", feats, probs)

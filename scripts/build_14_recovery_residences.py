"""
Layer 14 - Recovery Residences and Transitional Housing

PROVENANCE SUMMARY (full write-up: Data/sources/14_Recovery_Residences.md)

  Part A - Certified recovery residence OPERATORS, mapped at their office
    Operator list : Ohio Recovery Housing - Colorado (ORH-C), "Certified Recovery
              Residence List", https://corecoveryhousing.org/certified-recovery-residences/
              (BHA contracts with ORH-C to certify recovery residences). The page
              loads only in a browser, so project staff copied it on 2026-12-01:
              Data/raw/orhc_certified_recovery_residences_2026-12-01.txt (unchanged).
              100 operators: name, contact email, phone, cities with residences.
    Offices   : each operator's own website, read 2026-12-01 (OFFICES below gives
              the page and how the site labels the address). An operator is mapped
              ONLY where its site presents an address as an office, headquarters or
              treatment facility. Individual recovery homes are never mapped (they are
              people's homes): if the only address an operator publishes is a house,
              the operator is listed but not mapped.
    Full list : Data/Recovery_Residence_Operators.csv - all 100 operators, with
              website, cities, and whether/why they are mapped.

  Part B - Reentry transitional housing programs (from former Layer 12, 2026-11-13)
    Federal halfway house : BOP Residential Reentry Center feed
              https://www.bop.gov/PublicInfo/execute/rrc?todo=query&output=json
              (Data/raw/bop_rrc.json); the only Colorado RRC. Coordinates from BOP.
    Bridge House Ready to Work (Boulder, Aurora) : WAGEES partner page
              https://wageesco.org/community-partners/bridge-house-ready-to-work-boulder/

  Part C - Sober transitional housing listed in 2-1-1 Colorado (RecoveryWorks, Providence
    Network), copied by project staff 2026-12-01 (Data/raw/211_housing_homeless_search*.txt),
    parsed by two11.py / build_15_homelessness.py (TO_LAYER_14). Program facilities with a
    published address, not private homes.

  Oxford House city summaries (2026-11-13 version) were removed 2026-12-01:
  Oxford House is not on the ORH-C certified list. Raw file kept:
  Data/raw/oxford_house_CO_by_city.json.
"""
import csv, json, os, re
from common import DATA, RAW, geocoded_feature, make_feature, write_layer

CAT = "Recovery Residences and Transitional Housing"
OUT = "Recovery_Residences.geojson"
LIST = os.path.join(RAW, "orhc_certified_recovery_residences_2026-12-01.txt")
SRC = "Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address)"
LIST_URL = "https://corecoveryhousing.org/certified-recovery-residences/"
VERIFIED = ("Operator on the ORH-C certified recovery residence list (copied by project staff 2026-12-01); "
            "office address from the operator's own website 2026-12-01")
TYPE = "Certified recovery residence operator (office)"
FREE_MAIL = {"gmail.com", "yahoo.com", "msn.com", "live.com", "pm.me"}

# Operators mapped at an office. name on list -> (address, city, zip, website, page the address is on,
#   how the site labels it, services in the site's own words)
OFFICES = {
 "Advantage Treatment Centers": ("12220 Hwy 61", "Sterling", "80751", "https://atreatmentcenters.com/",
    "https://atreatmentcenters.com/locations/", "Sterling location (corporate mailing address is P.O. Box 328, Sterling); also Alamosa, Lamar and other sites",
    "Treatment provider (IRT, outpatient groups, DUI classes, monitored sobriety); transitional living"),
 "Centennial Mental Health Center": ("211 W. Main Street, Ste. 1", "Sterling", "80751", "https://www.centennialmhc.org/",
    "https://www.centennialmhc.org/locations/administration/", "Administration Office (the certified residence is in Fort Morgan; Fort Morgan office: 821 E. Railroad Ave)",
    "Comprehensive mental health and substance use disorder services"),
 "Choice House": ("6901 Lookout Road", "Boulder", "80301", "https://choicehousecolorado.com/",
    "https://choicehousecolorado.com/contact/", "'Our Location' (treatment center)",
    "Drug and alcohol rehab center for men; structured sober living / transitional living phase"),
 "Crossroads Turning Points, Inc.": ("1530 West 17th Street", "Pueblo", "81003", "https://www.crossroadstp.org/",
    "https://www.crossroadstp.org/locations", "Corporate Office",
    "Southern Colorado substance use disorder treatment; sober living; specializes in helping women with children; MAT available"),
 "Flatirons Recovery": ("2770 Dagny Way, Suite 202", "Lafayette", "80026", "https://flatironsrecovery.com/",
    "https://flatironsrecovery.com/contact/", "Contact page 'Address'",
    "Holistic addiction and mental health treatment; sober living in Boulder County"),
 "Foundations 4 Life, LLC": ("2956 North Ave #6", "Grand Junction", "81504", "https://foundations4life.net/",
    "https://foundations4life.net/contact/", "Contact page 'Address'",
    "Mental health and substance use disorder recovery: counseling, groups, case management, peer recovery support"),
 "Hazelbrook Sober Living Homes": ("14109 E. Exposition Ave.", "Aurora", "80012", "https://hazelbrooksoberliving.com/",
    "https://hazelbrooksoberliving.com/contact/", "'Office location' (The REAL Center)",
    "Sober living homes for men and women, including people who are unhoused or exiting treatment; 90-day housing program"),
 "Homeward Pikes Peak": ("2010 E. Bijou St.", "Colorado Springs", "80909", "https://homewardpp.org/",
    "https://homewardpp.org/contact/", "'Office Location'",
    "Sober living homes for men and women, including housing that keeps pregnant and parenting moms with their babies; outpatient treatment"),
 "Hope COS": ("5440 N Union Blvd", "Colorado Springs", "80918", "https://hopecos.org/recovery-housing/",
    "https://hopecos.org/", "'Community Space' (site footer; no admin office listed)",
    "Recovery housing for people early in sobriety, with peer coaching, employment resources and treatment referrals"),
 "House of RAHAB Transitional Sober Living Homes": ("14211 E 4th Avenue, Building 3, Suite 305", "Aurora", "80011", "https://thedontlookbackcenter.org/",
    "https://wageesco.org/community-partners/tdlbc/", "Office of The Don't Look Back Center (same phone, 720-638-8397); tdlbc.org from the certifier's email no longer resolves",
    "Transitional sober living homes run by The Don't Look Back Center (gender-responsive reentry services)"),
 "Jefferson Center": ("7828 Vance Dr.", "Arvada", "80003", "https://www.jcmh.org/",
    "https://www.jcmh.org/locations/", "North Wadsworth Office (Arvada)",
    "Community mental health center: counseling, psychiatry, substance use services, withdrawal management, mobile MAT"),
 "Kings and Priest Ministry": ("1004 Grand Ave", "Glenwood Springs", "81601", "https://discoverycafe.org/",
    "https://discoverycafe.org/", "Discovery Cafe 'Location' (basement of Catholic church); the certified residence is in Rifle",
    "Discovery Cafe: free peer-to-peer recovery support, recovery groups, justice-involved reentry"),
 "Mile High Sober Living": ("1633 Fillmore Street #212", "Denver", "80206", "https://milehighrecoverycenter.com/programs/sober-living/",
    "https://milehighrecoverycenter.com/contact/", "'Visit us' (Mile High Recovery Center)",
    "Sober living homes across Denver with house manager and testing, paired with PHP/IOP; Colorado Medicaid accepted"),
 "North Range Behavioral Health": ("1300 N. 17th Avenue", "Greeley", "80631", "https://northrange.org/",
    "https://northrange.org/about-us/locations/", "Main Center (administration)",
    "Community behavioral health center: substance use treatment; residential options for current clients"),
 "Paragon Behavioral Health Connections": ("11290 West Alameda Ave., Suite 160", "Lakewood", "80226", "https://paragonbhc.org/",
    "https://paragonbhc.org/contact", "'Lakewood (main)'",
    "In-home, crisis, recovery and family behavioral health services"),
 "Purple Mountain Recovery Inc": ("3225 Austin Bluffs Pkwy, Suite 100", "Colorado Springs", "80918", "http://www.purplemountainrecovery.com/",
    "http://www.purplemountainrecovery.com/", "'Colorado Springs (Main)'",
    "LGBTQ recovery community nonprofit; sober living; licensed behavioral health entity"),
 "Red Rock Recovery Center Colorado": ("8805 W 14th Ave #200", "Lakewood", "80215", "https://redrockrecoverycenter.com/",
    "https://redrockrecoverycenter.com/", "Lakewood: 'PHP, IOP and Ascent sober living'",
    "Ascent sober living: structured men's and women's homes for clients in PHP or IOP; MAT for enrolled clients"),
 "Redpoint Properties": ("1831 Lefthand Cir, Suite H", "Longmont", "80501", "https://theredpointcenter.com/",
    "https://theredpointcenter.com/", "Longmont location of The Redpoint Center (the certifier's email domain); also 2520 S Grand Ave, Suite 212, Glenwood Springs",
    "Outpatient substance use and mental health treatment; structured, supportive sober living housing"),
 "Valiant Living": ("5600 S Quebec St, Ste B-126", "Greenwood Village", "80111", "https://valiantliving.com/",
    "https://valiantliving.com/", "'Men's Treatment Program' (site footer)",
    "Men's (26+) addiction and trauma treatment; IOP and recovery residence"),
}

# Not mapped: website found (or not) and why there is no office point.
R_HOUSE = "Only house addresses published (not mapped: private residences)"
R_CITY = "No street address published (city only)"
R_NONE = "No address published on website"
R_PO = "Only a PO Box published"
R_DEAD = "Website could not be reached 2026-12-01"
R_NOSITE = "No website (personal email on the certifier list)"
R_UNSURE = "Address published but not labeled as an office; may be a residence - held for review"
SITES = {
 "Abundance Foundation Inc.": ("https://www.abundancefoundationinc.org/", R_NONE),
 "Anchor Point Community LLC": ("https://anchorpointcommunity.com/", "Only home locations (cross streets) published"),
 "Canyon View Recovery LLC": ("https://canyonviewrecovery.com/", R_CITY),
 "Carla Vista CO, LLC": ("https://carlavistaco.com/", R_CITY),
 "Colorado Addiction Recovery Services": ("https://coloradoars.com/", R_CITY),
 "Colorado Clean Paths LLC": ("https://cleanpaths.org/", R_NONE),
 "Dogstar Revolution Recovery": ("https://www.dogstarrevolutionrecovery.com/", R_NONE),
 "Elevate Recovery": ("https://elevaterecoveryhomes.com/", "Only house names and neighborhoods published"),
 "Em's House Foundation": ("https://emshousefoundation.org/", R_NONE),
 "Embark Recovery Housing": (None, R_DEAD + " (pcacolorado.com returned 404)"),
 "Empower Recovery": ("https://empowerrecoveryhomes.com/", R_HOUSE),
 "Fidelity Behavioral Health LLC": ("https://fidelitybehavioralhealth.com/", R_NONE),
 "Foundations, Inc.": (None, R_DEAD + " (foundationsrecoverynetwork.org does not resolve)"),
 "Heart Mind Haven": ("https://heartmindhaven.org/", R_HOUSE),
 "Hope is Alive Ministries": ("https://hopeisalive.net/", "Headquarters is in Oklahoma City; no Colorado office published"),
 "Infinite Hope And Restoration Ministries": ("https://ihrministries.org/", R_PO),
 "Invent Recovery LLC": ("https://inventrecovery.com/", R_HOUSE),
 "Jet Recovery LLC": ("https://jetrecovery.org/", R_HOUSE),
 "Just Living Recovery": ("https://justlivingrecovery.org/", R_PO),
 "Lighthouse": ("https://lighthouseftc.org/", "Site lists a 'Main Office' on Evergreen Drive, Fort Collins, and also an 'Evergreen Men's House' - "
                "held for review in case the office is in a residence"),
 "Lighthouse Recovery Homes": ("https://lrrteam.com/", "Website is a 'launching soon' page"),
 "Lotus Lodge": ("https://lotuslodgesoberliving.com/", R_CITY),
 "Mary's Hope Sober Homes": (None, R_DEAD + " (nbr-services.com certificate error)"),
 "Monarch Competency LLC": ("https://monarchcompetency.com/", R_NONE),
 "Monarch Sober Living Homes": ("https://monarchsoberlivinghomes.com/", R_CITY),
 "New Hope Sober Living": ("https://newhopesoberliving.com/", R_NONE),
 "NME Recovery Residence, LLC": ("https://nmerecovery.com/", R_CITY),
 "Phoenix of Recovery Nexus, LLC": ("https://recoverynexus.com/", R_HOUSE),
 "Phoenix Sober Living": ("https://phxsoberliving.com/colorado", "Office is in Phoenix, Arizona; no Colorado office published"),
 "Pillar Stone Holdings LLC": ("https://www.pillarstone-recovery.org/", R_CITY),
 "Providence Properties Colorado LLC": (None, R_DEAD + " (providencesober.com, HTTP 522)"),
 "Purpose House Sober Living": ("https://purposehousesoberliving.com/", R_NONE),
 "Recovered Humans, LLC": ("https://recoveredhumans.com/", R_NONE),
 "Recovery Housing Initiative-Colorado": ("https://rhi-c.org/", "Website shows no content"),
 "Reentry Success Group, LLC": (None, R_DEAD + " (reentrysuccess.net certificate error)"),
 "Revenant Recovery LLC": ("https://revenantrecovery.org/", R_NONE),
 "Room to Grow Sober Living": ("https://roomtogrowco.org/", R_PO),
 "SafeSide Recovery": ("https://safesiderecovery.com/", R_NONE),
 "Sober Apartment Living": ("https://soberapartmentliving.org/", "Only address published is the apartment residence itself"),
 "Sober Living of The Rockies": ("https://slor.care/", "Website redirects to an Adobe Express page; not read"),
 "Solstice Sober Living LLC": ("https://solsticesl.com/", R_CITY),
 "Sophrosyne Sober Living": ("https://sophrosynesoberliving.com/", R_HOUSE),
 "Stride Sober Living": ("https://stridesoberliving.com/", R_UNSURE),
 "Summit Healing": ("https://summithealing.org/", R_CITY),
 "The Bridge House": ("https://safehavenbridge.org/", R_UNSURE),
 "The Promises Sober Living": ("https://promises-program.com/", R_NONE),
 "The Turning Point": (None, R_DEAD + " (turningpointsoberliving.org does not resolve)"),
 "Transcendence Sober Living LLC": (None, R_DEAD + " (trecoveryco.com does not resolve)"),
 "Transitions Sober Living": ("https://tslcolorado.com/", R_NONE),
 "Travis House": (None, R_DEAD + " (travishouse.org certificate error)"),
 "Unbreakable Ministries Recovery LLC/DBA Built To Recover Supportive Housing": ("https://unbreakableministries.life/", "Website is a 'coming soon' page"),
 "Unity Sober Living": ("https://unitysoberliving.org/", R_NONE),
 "YOLO Foundation": ("https://theyolofoundation.org/", "Website is a placeholder page"),
 "Zen Mountain Sober Living": ("https://www.zenmountainhouse.com/", R_CITY),
}


def phone(s):
    if not s:
        return None
    d = re.sub(r"\D", "", s)
    return f"{d[:3]}-{d[3:6]}-{d[6:10]}" if len(d) == 10 else s


FIX_CITY = {"ft. collins": "Fort Collins", "canyon city": "Cañon City", "puenlo": "Pueblo",
            "wheatridge": "Wheat Ridge", "engelwood": "Englewood"}


def city_list(s):
    """'Pueblo, Puenlo, colorado springs' -> 'Pueblo, Colorado Springs' (typos fixed, case and duplicates tidied)"""
    out = []
    for c in (s or "").split(","):
        c = c.strip()
        c = FIX_CITY.get(c.lower(), c.title() if (c.isupper() or c.islower()) else c)
        if c and c not in out:
            out.append(c)
    return ", ".join(out) or None


def parse_list(path):
    body = open(path, encoding="utf-8").read().split("-" * 70, 1)[1]
    ops = []
    for b in re.split(r"\n\s*\n", body):
        lines = [l.strip() for l in b.splitlines() if l.strip() and l.strip() != "Carr Logo"]
        if not lines:
            continue
        email = next((l for l in lines if "@" in l), None)
        ph = next((l for l in lines[1:] if "@" not in l and re.search(r"\d{3}\D*\d{4}", l)), None)
        rest = [l for l in lines[1:] if l not in (email, ph)]
        ops.append(dict(name=lines[0], email=email, phone=phone(ph), cities=city_list(rest[-1] if rest else None)))
    return ops


ops = parse_list(LIST)
assert len(ops) == 100, len(ops)
names = {o["name"] for o in ops}
for k in list(OFFICES) + list(SITES):
    assert k in names, f"not on the ORH-C list: {k}"

feats, probs, rows = [], [], []
for o in ops:
    dom = o["email"].split("@")[1].lower()
    if o["name"] in OFFICES:
        a, city, z, web, page, label, svc = OFFICES[o["name"]]
        f, p = geocoded_feature(dict(name=o["name"], address=a, city=city, zip=z, phone=o["phone"], website=web,
                                     services=svc, verified=VERIFIED), CAT, SRC, page)
        if p:
            probs.append(p); status = "Not mapped (address did not geocode)"
        else:
            f["properties"].update({k: v for k, v in dict(
                housing_type=TYPE, cities_with_residences=o["cities"], email=o["email"],
                office_note=label, certifier_list=LIST_URL).items() if v})
            feats.append(f); status = "Mapped"
        rows.append(dict(operator=o["name"], mapped=status, office_address=f"{a}, {city} {z}", address_label=label,
                         address_source=page, website=web, phone=o["phone"], email=o["email"], cities_with_residences=o["cities"]))
    else:
        web, why = SITES.get(o["name"], (None, R_NOSITE if dom in FREE_MAIL else "Not checked"))
        assert why != "Not checked", o["name"]
        rows.append(dict(operator=o["name"], mapped="Not mapped: " + why, office_address=None, address_label=None,
                         address_source=None, website=web, phone=o["phone"], email=o["email"], cities_with_residences=o["cities"]))
print(f"ORH-C operators: {len(ops)}; mapped at an office: {len(feats)}")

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

# ---------------- Part C: sober transitional housing from 2-1-1 ----------------
import two11
from build_15_homelessness import TO_LAYER_14, build as build_211
sites_211, _ = two11.sites(two11.listings())
f211, p211 = build_211([g for g in sites_211 if g["agency"] in TO_LAYER_14], CAT,
                       extra=dict(housing_type="Sober transitional housing (2-1-1 Colorado listing)"))
for g in f211:   # website checked 2026-12-10 (RecoveryWorks: none found)
    if g["properties"].get("agency") == "Providence Network" or g["properties"]["name"].startswith("Providence Network"):
        g["properties"]["website"] = "https://providencenetwork.org/"
feats += f211; probs += p211

write_layer(OUT, feats, probs)

# Full operator list (mapped or not), so every certified operator can be found by website/phone.
with open(os.path.join(DATA, "Recovery_Residence_Operators.csv"), "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(sorted(rows, key=lambda r: r["operator"].lower()))
print(f"Wrote Data/Recovery_Residence_Operators.csv ({len(rows)} operators)")

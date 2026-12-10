"""
Layer 3  - Workforce Development / Training Providers (WIOA Eligible Training Providers)
(Layer 17, Apprenticeship, was removed 2026-12-01: it was a copy of the apprenticeship
 providers in this file. Those providers keep "Offers Apprenticeship" and their
 apprenticeship program names here. Layer 17 is to be rebuilt from a registered
 apprenticeship source; see Data/sources/17_Apprenticeship.md.)

PROVENANCE SUMMARY (write-up: Data/sources/03_Workforce_Development_Providers.md)
  Source : U.S. Department of Labor, TrainingProviderResults.gov - national
           Eligible Training Provider (ETP) program file (ETA-9171 data,
           programs on state ETP lists as of June 30, 2024):
           https://www.trainingproviderresults.gov/data/DownloadPrograms.xlsx
           Colorado rows extracted by scripts/extract_etpl_colorado.py to
           Data/raw/etpl_CO.csv (reportingstate = CO and provider state = CO).
  Grouping: one point per provider + street address, with program counts.
  Coords : Census geocoder from the street address (the file's own lat/long
           are rounded to 2 decimals, ~1 km).
"""
import csv, collections, os, re
from common import geocoded_feature, write_layer, RAW

URL = "https://www.trainingproviderresults.gov/data/DownloadPrograms.xlsx"
rows = [r for r in csv.DictReader(open(os.path.join(RAW, "etpl_CO.csv")))
        if r["reportingstate"] == "CO" and r["state"] == "CO"]

def clean_addr(a):
    a = re.sub(r"\b(N/a|Null)\b", "", a, flags=re.I)
    a = re.sub(r"\s+\d+(college|cr\d+|curtis|ab pk)\b.*$", "", a, flags=re.I)   # stray tokens seen in file
    a = a.replace("Drrive", "Drive").replace("Suiter", "Suite")
    a = re.sub(r"\bAv\b", "Ave", a)
    a = re.sub(r"\s+Box\s+\d+\b", "", a, flags=re.I)              # "13300 W 6th Av Box 35"
    return re.sub(r"\s{2,}", " ", a).strip(" ,")

groups = collections.OrderedDict()
for r in rows:
    key = (r["d101_eligible_training_provider"].strip(), clean_addr(r["address"]).lower(), r["city"].strip().lower())
    g = groups.setdefault(key, {"r": r, "programs": [], "fields": collections.Counter(), "appr": False})
    g["programs"].append(r["d105_program_name"].strip())
    g["fields"][r["CIP_Title"].strip().rstrip(".")] += 1
    txt = (r["d105_program_name"] + " " + r["d101_eligible_training_provider"] + " " + r["d106_program_description"]).lower()
    if "apprentic" in txt:
        g["appr"] = True

# merge rows that are the same provider at the same place but spelled slightly differently
feats3, probs = [], []
seen = {}
for (prov, addr, city), g in groups.items():
    r = g["r"]
    k2 = (re.sub(r"[^a-z]", "", prov.lower())[:20], re.sub(r"[^0-9]", "", addr)[:6], city)
    if k2 in seen:
        f = seen[k2]
        f["properties"]["program_count"] += len(g["programs"])
        continue
    rec = dict(name=prov, address=clean_addr(r["address"]), city=r["city"].strip(), zip=r["zip"].strip()[:5],
               website=None if r["d107_program_url"] in ("", "Unknown") else r["d107_program_url"])
    f, p = geocoded_feature(rec, "Workforce Development / Training Providers",
                            "U.S. DOL TrainingProviderResults.gov - Colorado Eligible Training Provider List (as of 2024-06-30)", URL)
    if p: probs.append(p); continue
    top = ", ".join(n for n, _ in g["fields"].most_common(3))
    f["properties"].update(program_count=len(g["programs"]), main_fields=top,
                           entity_type=r["d104_entity_type"] or None,
                           apprenticeship_programs="Yes" if g["appr"] else "No")
    seen[k2] = f
    feats3.append(f)
    if g["appr"]:
        f["properties"]["apprenticeship_program_names"] = "; ".join(
            sorted({p for p in g["programs"] if "apprentic" in p.lower()})) or "(apprenticeship named in description)"

# ---------------- Data cleaning (2026-12-09) ----------------
# Current names for colleges renamed since they reported to the ETPL (original kept in etpl_name).
RENAME = {
 "Western Colorado Community College": "CMU Tech (formerly Western Colorado Community College)",
 "Trinidad State Junior College": "Trinidad State College",
 "Otero Junior College": "Otero College",
}
# Two ETPL locations share a name: label the campus.
CAMPUS_SUFFIX = {("Colorado Northwestern Community College", "Rangely"): " - Rangely",
                 ("Colorado Northwestern Community College", "Craig"): " - Craig"}
# Website for public colleges/universities with no usable ETPL link: from the federal IPEDS
# directory (Data/raw/ipeds_dir_CO_2024.json, field url_school).
IPEDS_NAME = {
 "Community College of Aurora": "Community College of Aurora", "Lamar Community College": "Lamar Community College",
 "Northeastern Junior College": "Northeastern Junior College", "Otero College": "Otero College",
 "Pickens Technical College": "Pickens Technical College", "Red Rocks Community College": "Red Rocks Community College",
 "Trinidad State College": "Trinidad State College", "Pueblo Community College": "Pueblo Community College",
 "Colorado State University - Pueblo": "Colorado State University Pueblo",
 "University of Colorado Colorado Springs": "University of Colorado Colorado Springs",
 "University of Denver - non-credit programs": "University of Denver",
 "CMU Tech (formerly Western Colorado Community College)": "Colorado Mesa University",
 "Paul Mitchell The School Denver": "Paul Mitchell the School-Denver",
}
# Status notes from the 2026-12-09 spot check (see Data/sources/03_Workforce_Development_Providers.md).
STATUS = {
 "Galvanize Inc. - Boulder": "Status unconfirmed: Galvanize consolidated its Colorado sites in 2023; a map listing shows this location closed. Call before referring.",
 "General Assembly": "Status unconfirmed: a map listing shows the Denver campus closed; GA also teaches online. Call before referring.",
 "Flatiron School": "Status unconfirmed: a map listing shows the Denver campus closed; Flatiron also teaches online. Call before referring.",
 "Flatiron School-Denver": "Status unconfirmed: a map listing shows the Denver campus closed; Flatiron also teaches online. Call before referring.",
 "Embry-Riddle Aeronautical University": "Located on Schriever Space Force Base (base access required).",
 "Colorado State University-Global Campus": "Online university; this is its administrative address.",
}
# Removed: closed according to news coverage (kept in Data/raw/etpl_CO.csv).
REMOVE = {"Galvanize Inc. - Denver Platte": "Galvanize closed its remaining Denver location in August 2023 (BusinessDen, 2023-08-16)"}
# Websites found by individual web searches on 2026-12-09 for providers the ETPL gave no usable
# link for; each site was loaded and checked to name the provider. Optional note shown in popup.
FOUND = {
 "160 Driving Academy": ("https://www.160drivingacademy.com/", None),
 "Behavioral Health Training": ("https://www.denverhealth.org/bhstraining",
    "Denver Health's Behavioral Health Services counselor training center (1155 Cherokee St)"),
 "Blackfox Training Institute LLC": ("https://www.blackfox.com/", None),
 "Colorado Center for Nursing Excellence": ("https://www.coloradonursingcenter.org/", None),
 "Colorado Institute of Massage Therapy": ("https://www.cimt.edu/", None),
 "Diagnostic Medical Sonography Program of Denver": ("https://www.uchealth.org/DMSprogram",
    "Now the Diagnostic Medical Sonography Program at UCHealth University of Colorado Hospital"),
 "Galvanize Inc. - Boulder": ("https://www.galvanize.com/", None),
 "Housed Working and Healthy": ("https://teamhwh.org/", None),
 "Mountain BOCES": ("https://www.mtnboces.org/", None),
 "Phoenix Strategies Inc.": ("https://phoenixstrategiescolorado.com/",
    "A map listing shows the Englewood office closed; the firm also lists a Colorado Springs address. Call first."),
 "Seven Cedars Live & Online Training": ("https://7cedarstraining.com/", None),
 "True Safety Services": ("https://www.truesafetyservices.com/", None),
 "United Training Academy - Aurora": ("https://www.newhorizons.com/",
    "United Training is now part of New Horizons (unitedtraining.com redirects there); Colorado location unconfirmed"),
 "United Training Academy - CS": ("https://www.newhorizons.com/",
    "United Training is now part of New Horizons (unitedtraining.com redirects there); Colorado location unconfirmed"),
}
# Same organization as another ETPL entry that gives a website.
SIBLING = {"ACI Learning Tech Academy - Centennial": "https://acilearning.com/"}
BAD_DOMAINS = {"www.colorado.gov", "colorado.gov"}   # retired colorado.gov/pacific pages, not the provider's site

ipeds = {x["inst_name"]: x.get("url_school") for x in
         __import__("json").load(open(os.path.join(RAW, "ipeds_dir_CO_2024.json")))["results"]}


def homepage(v):
    """ETPL program link -> provider homepage ('NULL', 'Network+', 'Galvanize Website' -> None)."""
    v = (v or "").strip()
    if not v or " " in v or "." not in v or v.upper() in ("NULL", "UNKNOWN", "N/A"):
        return None
    if not re.match(r"https?://", v, re.I):
        v = "https://" + v
    m = re.match(r"(https?://[^/?#]+)", v, re.I)
    host = m.group(1).split("//")[1].lower()
    return None if host in BAD_DOMAINS else m.group(1).replace("http://", "https://") + "/"


removed = []
for f in list(feats3):
    p = f["properties"]
    if p["name"] in REMOVE:
        removed.append(f"{p['name']}: {REMOVE[p['name']]}"); feats3.remove(f); continue
    orig = p["name"]
    p["name"] = RENAME.get(orig, orig) + CAMPUS_SUFFIX.get((orig, p.get("city")), "")
    if p["name"] != orig:
        p["etpl_name"] = orig
    raw = p.get("website")
    site = homepage(raw)
    if raw and site and re.sub(r"^https?://", "", raw.strip(), flags=re.I).rstrip("/").lower() != \
            re.sub(r"^https?://", "", site).rstrip("/").lower():
        p["program_url"] = raw if re.match(r"https?://", raw, re.I) else "https://" + raw
    if not site and p["name"] in SIBLING:          # same organization, another ETPL entry
        site = SIBLING[p["name"]]
    if not site and IPEDS_NAME.get(p["name"]) and ipeds.get(IPEDS_NAME[p["name"]]):
        u = ipeds[IPEDS_NAME[p["name"]]]
        site = (u if u.startswith("http") else "https://" + u)
        p["website_source"] = "IPEDS directory 2024"
    if not site and p["name"] in FOUND:
        site, note = FOUND[p["name"]]
        p["website_source"] = "Found by web search 2026-12-09 (site checked)"
        if note:
            p["status_note"] = note
    p["website"] = site
    if p["name"] in STATUS or orig in STATUS:
        p["status_note"] = STATUS.get(p["name"], STATUS.get(orig))
for r in removed:
    print("  removed:", r)

# The ETPL file was downloaded on 2026-11-13; keep that as the collection date on rebuilds.
for f in feats3:
    f["properties"]["retrieved"] = "2026-11-13"
write_layer("Workforce_Development_Training_Providers.geojson", feats3, probs)

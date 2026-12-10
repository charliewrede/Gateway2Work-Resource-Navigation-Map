"""
Layer 5 - Community Corrections (residential programs / "halfway houses"
regulated by the Colorado Division of Criminal Justice, Office of Community
Corrections)

PROVENANCE SUMMARY (full write-up: Data/sources/05_Community_Corrections.md)
  Source : DCJ Office of Community Corrections, "Community Corrections Boards,
           Program & Specialized Programs" page
           https://dcj.colorado.gov/dcj-offices/occ/corrections-boards-programs
           dcj.colorado.gov blocks automated tools (HTTP 403), so project staff
           copied the page on 2026-11-24. The copy is saved unchanged in
           Data/raw/dcj_occ_2026-11-24/ (3 files) and parsed here:
             1_boards_and_programs_1st_JD.txt        (1st JD - Gilpin and Jefferson)
             2_boards_and_programs_2nd_to_23rd_JD.txt (2nd JD - Denver through 23rd JD)
             3_specialized_programs.txt              (IRT, SOSTCC, RDDT)
           Every program on the list is mapped and no others. (Before 2026-11-24
           the layer was built from the 2017 DCJ list re-checked against operator
           sites; see git history.)
  Coords : U.S. Census geocoder (OpenStreetMap fallback); Garfield County from
           its HIFLD facility footprint (rural road address).
"""
import json, os, re
from common import RAW, geocoded_feature, write_layer, set_manual

CAT = "Community Corrections"
SRC = "Colorado Division of Criminal Justice, Office of Community Corrections - Community Corrections Boards, Program & Specialized Programs"
URL = "https://dcj.colorado.gov/dcj-offices/occ/corrections-boards-programs"
VERIFIED = "Official DCJ OCC list, copied from the DCJ page by project staff 2026-11-24; website and program details from each operator's own site, read 2026-12-09"
DIR = os.path.join(RAW, "dcj_occ_2026-11-24")

# Fixes to the copied text: program name -> (field, value used, note)
FIXES = {
    "Independence House Pecos": ("zip", "80211",
        "DCJ list gives ZIP 80218; 4101 Pecos St is in ZIP 80211 (80218 is Capitol Hill)."),
    "Mesa County Community Corrections": ("zip", "81501",
        "DCJ list gives ZIP 81502 (a PO-box ZIP); the building at 650 South Ave is in 81501."),
    "Garfield County Community Corrections": (None, None,
        "DCJ list gives the program at 0224 County Rd 333A and the board at 0244 County Road 333A; "
        "placed at the facility's HIFLD footprint."),
}
# Website and popup details from each operator's OWN site (or the county's page), read 2026-12-09.
# name -> dict(website, program_info, capacity, facility_phone, hours, note)
# facility_phone: the program's own number where it differs from the DCJ list's phone.
ATC = "Advantage Treatment Centers"
WEB = {
 "Advantage Treatment Center - Alamosa": dict(website="https://atreatmentcenters.com/alamosa-co/", capacity="Over 110 clients",
    program_info="Male and female IRT, diversion, transition, condition of parole or probation; employment coaching, behavioral health, outpatient groups. IRT referrals: irtreferrals@atreatmentcenters.com",
    note="Advantage's site gives 2017 Lava Lane; the DCJ list gives 2255 Lava Lane (map uses DCJ)"),
 "Advantage Treatment Center - Durango": dict(website="https://atreatmentcenters.com/durango/", capacity="54 clients (co-ed)",
    program_info="Community corrections (open 24 hours), outpatient substance use and mental health treatment, electronic monitoring, pretrial supervision",
    note="Advantage's site says this facility was renamed ATC-Hilltop Durango in April 2026"),
 "Advantage Treatment Center - Lamar": dict(website="https://atreatmentcenters.com/lamar-co/", capacity="35 male residential beds + 12 male IRT beds",
    program_info="Men; IRT, criminal conduct, substance use, DUI and anger management groups; FARM farm program; transitional housing (men and women) for graduates"),
 "Advantage Treatment Center - Montrose": dict(website="https://atreatmentcenters.com/montrose-co/", capacity="Over 70 clients",
    program_info="Diversion, transition, community return to custody, condition of parole or probation; employment readiness, case management, GED, in-house substance use treatment, electronic home monitoring"),
 "Advantage Treatment Center - Sterling": dict(website="https://atreatmentcenters.com/sterling-co/", capacity="106 male residential beds + 48 male IRT beds",
    program_info="Men; IRT, diversion, transition, condition of parole or probation; outpatient groups, FARM program; transitional housing for graduates"),
 "ComCor Inc./EMBRAVE": dict(website="https://embrave.org/facilities/", capacity="225 beds", facility_phone="719-473-3033",
    program_info="Probation, parole, diversion, transition, male IRT and male dual-diagnosis treatment (RDDT); psychiatric counseling, medical services, GED prep, vocational help, life skills",
    note="DCJ list phone 719-473-4460 is EMBRAVE's corporate office. EMBRAVE also runs a 135-bed facility at 3950 N Nevada Ave (female IRT, sex offender, federal probation) that is not a separate DCJ entry"),
 "CoreCivic - Adams Transitional Center": dict(website="https://www.corecivic.com/facilities/adams-transitional-center",
    program_info="Community corrections center (Adams and Larimer counties); programming: education, addiction treatment, faith, vocational trades, life skills"),
 "CoreCivic - Arapahoe Community Treatment Center": dict(website="https://www.corecivic.com/facilities/arapahoe-community-treatment-center",
    program_info="Community corrections center (state Department of Public Safety and Larimer County contracts)"),
 "CoreCivic - Centennial Community Transition Center": dict(website="https://www.corecivic.com/facilities/centennial-community-transition-center",
    program_info="Community corrections center (Arapahoe County contract)"),
 "CoreCivic - Commerce Transitional Center": dict(website="https://www.corecivic.com/facilities/commerce-transitional-center",
    program_info="Community corrections center (Adams County contract); programming: education, addiction treatment, faith, vocational trades, life skills"),
 "GEO - Arapahoe County Residential Center": dict(website="https://www.geogroup.com/",
    note="GEO does not publish a page for this facility; website is GEO's main site"),
 "GEO - Community Alternatives of El Paso County, Inc": dict(website="https://www.geogroup.com/",
    note="GEO does not publish a page for this facility; website is GEO's main site"),
 "Garfield County Community Corrections": dict(website="https://www.garfieldcountyco.gov/criminal-justice/community-corrections/",
    capacity="60 residential beds (men and women), plus work release", facility_phone="970-625-0334 ext. 4400",
    program_info="Sentencing alternative for felony convictions: direct court sentences and prison transitions; life skills, counseling, financial planning, employment search; non-residential step-down. Referral through the court or the screening committee"),
 "ICCS - Adams": dict(website="https://www.int-cjs.org/iccs-adams",
    program_info="Intervention Community Corrections Services (nonprofit): residential and non-residential supervision, substance use monitoring, education and job help",
    note="ICCS lists the address as 8031 I-76 Frontage Rd"),
 "Intervention Community Corrections Services - Jefferson": dict(website="https://www.int-cjs.org/iccskendall",
    program_info="ICCS Kendall (nonprofit): residential and non-residential supervision, substance use monitoring, education and job help. Out-client services 720-544-5547. Referrals approved by the Jefferson County Community Corrections Board"),
 "Intervention Community Corrections Services - West": dict(website="https://www.int-cjs.org/iccswest",
    program_info="ICCS West (nonprofit): residential and non-residential supervision, substance use monitoring, education and job help. Referrals approved by the Jefferson County Community Corrections Board"),
 "Intervention Community Corrections Services - Pueblo": dict(website="https://www.int-cjs.org/iccspueblo", facility_phone="719-569-3020",
    program_info="ICCS Pueblo (nonprofit): residential and non-residential supervision, substance use monitoring, education and job help",
    note="DCJ list phone is 719-569-3044; ICCS's site gives 719-569-3020"),
 "Intervention Community Corrections Services - Weld": dict(website="https://www.int-cjs.org/iccsweld",
    program_info="Weld County's residential community corrections provider: diversion, transition, parole, short-term stabilization; case manager for each client, job placement, education, counseling, life skills"),
 "IMPACT Center": dict(website="https://www.denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Department-of-Public-Safety/Community-Corrections/Residential-Programs/Community-Corrections-Facilities",
    capacity="Up to 48 men", program_info="Men sentenced directly to community corrections by the Denver courts (diversion); trauma-informed; help finding work. Placement approved by the Denver Community Corrections Board"),
 "Moore Center": dict(website="https://www.denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Department-of-Public-Safety/Community-Corrections/Residential-Programs/Community-Corrections-Facilities",
    capacity="90 beds (men)", facility_phone="720-913-8243",
    program_info="Men sentenced directly by the courts or transitioning from the Department of Corrections; help finding work",
    note="DCJ list phone 720-913-3825 is shared with IMPACT; Denver's page gives 720-913-8243"),
 "Project: Elevate": dict(website="https://www.denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Department-of-Public-Safety/Community-Corrections/Residential-Programs/Community-Corrections-Facilities",
    program_info="Denver community corrections facility for women",
    note="Its old website (projectelevate.org) is now for sale; listed on Denver's community corrections page"),
 "Independence House Pecos": dict(website="https://www.ind-house.com/pecos.html", capacity="75 beds (men)",
    program_info="Men: Department of Corrections transition and Denver County direct sentence; case management, mentoring, skill-building, treatment (at Independence House North Side, 4300 Kalamath St, 303-433-1306)"),
 "Joe Pelle Center - Boulder County": dict(website="https://bouldercounty.gov/safety/community-justice-services/alternative-sentencing-facility/alternative-sentencing-facility-mission/",
    facility_phone="303-441-1525",
    program_info="Minimum-security residential facility for Boulder County's alternative sentencing programs; substance use treatment, cognitive behavioral therapy, education, job training, life skills, peer mentoring"),
 "Larimer County Residential Facility": dict(website="https://www.larimer.gov/cja/comcor", facility_phone="970-498-7530 (main); men 970-498-7527; women 970-498-7570",
    program_info="Larimer County Community Corrections: men's and women's residential programs and treatment services",
    note="Larimer County lists the women's residential facility at 2307 Midpoint Dr, Door 4"),
 "Mesa County Community Corrections": dict(website="https://www.mesacounty.us/departments-and-services/criminal-justice-services/community-corrections/residential-community",
    capacity="About 160 residents on average",
    program_info="Usually 8-12 months residential before non-residential status; case management, substance testing, employment help, budgeting, treatment, life skills, support groups. Not open to the public"),
}
# Specialized-program listings use slightly different names than the program list.
ALIASES = {
    "Larimer County Community Corrections": "Larimer County Residential Facility",
    "Mesa County Community Corrections (MCCC)": "Mesa County Community Corrections",
    "ComCor, Inc./EMBRAVE": "ComCor Inc./EMBRAVE",
    "Advantage Treatment Center (ATC) - Sterling": "Advantage Treatment Center - Sterling",
    "Advantage Treatment Center (ATC) - Alamosa": "Advantage Treatment Center - Alamosa",
    "Advantage Treatment Center (ATC) - Lamar": "Advantage Treatment Center - Lamar",
    "GEO - Community Alternatives of El Paso County (CAE)": "GEO - Community Alternatives of El Paso County, Inc",
    "CoreCivic Arapahoe Community Treatment Center (ACTC)": "CoreCivic - Arapahoe Community Treatment Center",
    "Intervention Community Corrections Services - Adams": "ICCS - Adams",
}
SPECIAL = {"Intensive Residential Treatment (IRT)": "irt",
           "Sex Offender Supervision and Treatment in Community Corrections (SOSTCC)": "sostcc",
           "Residential Dual Diagnosis Treatment (RDDT)": "rddt"}


def clean(s):
    return re.sub(r"\s+", " ", s.replace(" ", " ")).strip()


def ordinal(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def split_address(a):
    """'1651 Kendall St., Lakewood, CO 80214' or '3260 Airport Rd Boulder, CO 80301'."""
    m = re.match(r"^(.*?),\s*([A-Za-z .]+),\s*CO\s+(\d{5})$", a)
    if m:
        return m.group(1).strip(), m.group(2).strip(), m.group(3)
    m = re.match(r"^(.*\b(?:Rd|St|Ave|Dr|Road|Street|Avenue|Drive)\.?)\s+([A-Z][A-Za-z ]+),\s*CO\s+(\d{5})$", a)
    if m:
        return m.group(1).strip(), m.group(2).strip(), m.group(3)
    raise ValueError("Can't split address: " + a)


# ------------------------------------------------------------ boards + programs
def parse_boards(text):
    """Yield one dict per program, with its district's board contact attached."""
    district, area = None, None
    board = dict(lines=[], phones=[], emails=[])
    mode, prog, out = "board", None, []
    for raw in text.splitlines():
        l = clean(raw)
        if not l:
            continue
        h = re.match(r"^(\d+)(?:st|nd|rd|th) Judicial District - (.*)$", l)
        if h:
            district, area = ordinal(int(h.group(1))), h.group(2)
            board, mode, prog = dict(lines=[], phones=[], emails=[]), "board", None
            continue
        if re.match(r"^(Referrals/)?Board Contact:?$", l):
            if l.startswith("Referrals"):
                board["referral"] = True
            mode = "board"; continue
        if re.match(r"^Programs?:?$", l):
            mode = "program"; continue
        if l.startswith("This Judicial District does not have a program"):
            continue
        if mode == "board":
            if l.lower().startswith("phone:"):
                ph = l.split(":", 1)[1].strip()
                board["phones"].append(("Referrals: " if board.get("referral") else "") + ph)
            elif l.lower().startswith("email:"):
                board["emails"].append(l.split(":", 1)[1].strip())
            elif "fax" not in l.lower():
                board["lines"].append(l)
            continue
        # program section: label lines attach to the current program, other lines start one
        m = re.match(r"^(Population Served|Phone|Address|Director|Email):\s*(.*)$", l)
        if m and prog is not None:
            prog[m.group(1).lower()] = m.group(2).strip()
        else:
            assert district, f"Program before any district heading: {l}"
            prog = dict(name=re.sub(r"(\S)- ", r"\1 - ", l), district=district, area=area, board=board)
            out.append(prog)
    return out


# ------------------------------------------------------------ specialized programs
def parse_special(text):
    """{program name: {"irt": "...", "sostcc": "...", "rddt": "..."}}"""
    res, section, cur = {}, None, None
    keys = ("Location", "Gender", "Length", "Substance Abuse", "Mental Health", "Medical",
            "Sex Offenders", "Violent Offenders", "SVP", "Outside Jurisdiction", "Additional Information")
    for raw in text.splitlines():
        l = clean(raw)
        if not l:
            continue
        if l in SPECIAL:
            section = SPECIAL[l]; continue
        m = re.match(r"^(%s)\s*[:\-]\s*(.*)$" % "|".join(map(re.escape, keys)), l)
        contact = re.match(r"^(.+?)\s*[|:]\s*(\d{3}-\d{3}-\d{4}.*)$", l)
        if m and cur is not None:
            cur["fields"][m.group(1)] = m.group(2).strip().rstrip("-").strip() or "-"
        elif contact and cur is not None:
            cur["contact"] = f"{contact.group(1).strip()}, {contact.group(2).strip()}"
        else:
            name = ALIASES.get(l, l)
            cur = dict(fields={}, contact=None)
            res.setdefault(name, {})[section] = cur
    return res


def summarize(entry):
    f = dict(entry["fields"])
    f.pop("Location", None)
    parts = [f"{k}: {v}" for k, v in f.items() if v and v != "-"]
    if entry["contact"]:
        parts.append("Contact: " + entry["contact"])
    return "; ".join(parts)


progs = (parse_boards(open(os.path.join(DIR, "1_boards_and_programs_1st_JD.txt"), encoding="utf-8").read())
         + parse_boards(open(os.path.join(DIR, "2_boards_and_programs_2nd_to_23rd_JD.txt"), encoding="utf-8").read()))
special = parse_special(open(os.path.join(DIR, "3_specialized_programs.txt"), encoding="utf-8").read())
unmatched = set(special) - {p["name"] for p in progs}
assert not unmatched, f"Specialized programs with no matching program: {unmatched}"

# Garfield County's rural road address can't be geocoded; HIFLD has the facility footprint.
_h = {f["properties"]["NAME"]: f["geometry"]["coordinates"] for f in
      json.load(open(os.path.join(RAW, "hifld_prison_points_CO.geojson")))["features"]}
_g = _h["GARFIELD COUNTY COMMUNITY CORRECTIONS FACILITY"]
set_manual("0224 County Rd. 333A, Rifle, CO 81650", _g[0], _g[1], "HIFLD Prison Boundaries footprint centroid")

feats, problems = [], []
for p in progs:
    street, city, zip_ = split_address(p["address"])
    fix_field, fix_value, fix_note = FIXES.get(p["name"], (None, None, None))
    rec = dict(name=p["name"], address=street, city=city,
               zip=fix_value if fix_field == "zip" else zip_,
               phone=p.get("phone"), verified=VERIFIED)
    f, prob = geocoded_feature(rec, CAT, SRC, URL)
    if prob:
        problems.append(prob); continue
    sp = special.get(p["name"], {})
    b = p["board"]
    extra = dict(
        population=p.get("population served"), director=p.get("director"), email=p.get("email"),
        judicial_district=p["district"], district_counties=p["area"],
        specialized_programs="; ".join(n for n, k in (("IRT", "irt"), ("SOSTCC", "sostcc"), ("RDDT", "rddt")) if k in sp) or None,
        irt=summarize(sp["irt"]) if "irt" in sp else None,
        sostcc=summarize(sp["sostcc"]) if "sostcc" in sp else None,
        rddt=summarize(sp["rddt"]) if "rddt" in sp else None,
        board_contact="; ".join(b["lines"]) or None, board_phone="; ".join(b["phones"]) or None,
        board_email="; ".join(b["emails"]) or None,
        corrections_note=fix_note)
    f["properties"].update({k: v for k, v in extra.items() if v})
    w = WEB.get(p["name"], {})
    pr = f["properties"]
    pr["website"] = w.get("website") or pr.get("website")
    pr.update({k: v for k, v in dict(program_info=w.get("program_info"), capacity=w.get("capacity"),
                                     program_phone=w.get("facility_phone")).items() if v})
    if w.get("note"):
        pr["status_note"] = w["note"]
    if p["name"] == "Garfield County Community Corrections":
        pr["address"] = "0244 County Rd. 333A"      # Garfield County's own page (2026-12-09)
        pr["corrections_note"] = ("DCJ list gives 0224 County Rd 333A for the program; Garfield County's own page "
                                  "gives 0244 County Road 333A (used). Placed at the facility's HIFLD footprint.")
    feats.append(f)

print(f"Parsed {len(progs)} programs; {len(special)} have specialized programs")
write_layer("Community_Corrections.geojson", feats, problems)

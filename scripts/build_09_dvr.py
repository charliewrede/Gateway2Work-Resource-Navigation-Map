"""
Layer 9 - DVR (Colorado Division of Vocational Rehabilitation) field offices

PROVENANCE SUMMARY (full write-up: Data/sources/09_DVR.md)
  Office list : DVR "Contact Us" page, "DVR Field Office Locations"
                https://dvr.colorado.gov/contact-us
                dvr.colorado.gov blocks automated tools, so project staff copied
                three DVR office lists on 2026-11-29, saved unchanged in
                Data/raw/dvr_2026-11-29/:
                  3_contact_us_field_offices.txt  <- used for the map (newest: gives
                                                     the new Canon City and Pueblo addresses)
                  1_office_list_a.txt              cross-check (older: those two "coming soon")
                  2_office_list_b.txt              cross-check (compared automatically below)
                Every field office on the Contact Us list is mapped and no others.
                The mailing address (707 17th St) is not mapped: the page says
                "Client services are not offered at this location."
  Coords      : U.S. Census geocoder (OpenStreetMap fallback).
"""
import os, re
from common import RAW, geocoded_feature, write_layer

CAT = "DVR Offices"
DIR = os.path.join(RAW, "dvr_2026-11-29")
SRC = "Colorado Division of Vocational Rehabilitation (DVR), Contact Us page - Field Office Locations"
URL = "https://dvr.colorado.gov/contact-us"
VERIFIED = "Official DVR field office list, copied from the DVR Contact Us page by project staff 2026-11-29"
WEBSITE = "https://dvr.colorado.gov/contact-us"   # lists every DVR field office (no per-office pages exist)
HOURS = "Monday-Friday, 8:00 a.m.-5:00 p.m. (DVR: hours for all locations)"
# Services, eligibility and waitlist: DVR describes these statewide (same at every
# field office). Read from web-search summaries of DVR's own pages on 2026-11-30
# (site blocks automated tools); each statement and its page is listed in
# Data/raw/dvr_2026-11-29/4_services_from_search_2026-11-30.md
SERVICES = ("Vocational counseling and guidance; an Individualized Plan for Employment (IPE) with a VR counselor; "
            "assistive technology for job accommodations; job placement and job retention; "
            "supported employment (intensive help for people who have never worked or have had trouble keeping work); "
            "benefits counseling on how working affects disability benefits")
ELIGIBILITY = ("Adults with a physical, mental or cognitive disability; a VR counselor reviews medical information "
               "to decide eligibility. You do not need to be on disability benefits.")
YOUTH = ("Pre-Employment Transition Services (Pre-ETS) from age 15: job exploration counseling, workplace readiness "
         "training, work-based learning, self-advocacy. Students with an IEP or 504 Plan may qualify. "
         "First appointment needs a Pre-ETS Referral Form or Applicant Information Form (DVR staff provide).")
WAITLIST = ("Waitlist active since Jan 28, 2026 (all categories closed): people already in an employment plan or "
            "receiving Pre-ETS keep services; new applicants are waitlisted, and those whose disability is a substantial "
            "barrier in 3+ areas (needing 2+ services over 5+ months) are served first. Confirm current status with the office.")
BLVS = ("For people who are blind, visually impaired or deaf-blind: counseling, vocational training, rehabilitation "
        "technology and engineering, assistive technology assessment and training. Personal Adjustment Training "
        "(Braille, screen readers, low-vision strategies, orientation and mobility) at home, locally or at the Denver Metro "
        "training center, for active DVR clients referred by their VR counselor; Pre-ETS training for students 15-21; "
        "Business Enterprise Program (legally blind people running food and vending businesses)")
BLVS_URL = "https://dvr.colorado.gov/dvr-programs-services/blind-and-low-vision-services"
SERVICES_SRC = ("DVR Adults, Programs and Services, Youth, Waitlist and Blind and Low Vision pages "
                "(read via web-search summaries 2026-11-30; see Data/raw/dvr_2026-11-29/4_services_from_search_2026-11-30.md)")

# Where the three DVR lists disagree, and what the map uses (shown as corrections_note)
NOTES = {
 "Cortez": "Contact Us page and list A give 20 W North St; list B gives 22 W North St. "
           "The Cortez Workforce Center (same phone, 970-565-3759) is at 22 W North St. Map uses 20 (Contact Us).",
 "Golden": "List A gives Suite 400; Contact Us page and list B give Suite 1400.",
 "Lamar": "List A shows 'La Junta / Lamar, new location coming soon' with phone 719-688-2761; "
          "list B shows a La Junta office at 1904 San Juan Ave, Room 109. Contact Us page lists Lamar only "
          "(includes La Junta), 719-688-2561.",
 "Salida": "List A gives Suites 214 and 216; Contact Us page and list B give Suite 124.",
 "Steamboat Springs": "Contact Us page gives ZIP 80488 (a PO-box ZIP); the building is in 80487, used for locating it. "
                      "List A gives mail PO Box 883284.",
 "Delta": "List B calls this office 'Montrose Satellite Office @ Delta Workforce Center'.",
 "Denver West": "List A spells the street 'Hampton'; it is W Hampden Ave.",
}
GEOCODE_ZIP = {"Steamboat Springs": "80487"}

CITY = re.compile(r"^(.+?)[,\s]+(?:Colorado|CO)\.?,?\s+(\d{5})$")
PHONE = re.compile(r"^\(?\d{3}\)?[\s.-]*\d{3}-\d{4}")


def clean(s):
    return re.sub(r"\s+", " ", s.replace("(opens in new window)", "")).strip()


def phone(s):
    d = re.sub(r"\D", "", s.split("Ext")[0])
    ext = re.search(r"Ext\.?\s*(\d+)", s, re.I)
    return f"{d[:3]}-{d[3:6]}-{d[6:10]}" + (f" ext. {ext.group(1)}" if ext else "")


def parse_contact_us(text):
    body = text.split("DVR Field Office Locations", 1)[1]
    offices, cur, mailing = [], None, 0
    for raw in body.splitlines():
        l = clean(raw)
        if not l:
            continue
        if mailing:                                   # lines after "Mailing Address"
            cur["mailing"].append(l); mailing -= 1; continue
        if l == "Mailing Address":
            mailing = 2; continue
        if l.startswith("(includes"):
            cur["area"] = l.strip("()").replace("includes ", ""); continue
        if re.match(r"^New location", l, re.I):
            cur["new"] = True; continue
        if l.startswith("Note:"):
            cur["note"] = l[5:].strip(); continue
        if l.startswith("Mail:"):
            cur["mailing"].append(l[5:].strip()); continue
        if "@" in l:
            label, _, addr = l.rpartition(":")
            label = label.replace("email", "").strip()
            cur["emails"].append(f"{addr.strip()}" + (f" ({label})" if label else "")); continue
        if PHONE.match(l) and cur and cur.get("city"):
            cur["phone"] = phone(l); continue
        m = CITY.match(l)
        if m and cur and not cur.get("city"):
            cur["city"], cur["zip"] = m.group(1).strip().rstrip(","), m.group(2); continue
        if re.match(r"^\d", l) and cur and not cur.get("city"):
            cur["street"].append(l.rstrip(", ")); continue
        cur = dict(name=l, street=[], emails=[], mailing=[])     # anything else starts an office
        offices.append(cur)
    return offices


def parse_list_b(text):
    """'X Office' / phone / 'street City Colorado zip' blocks -> {office: (street number, phone)}"""
    out, lines = {}, [clean(l) for l in text.splitlines() if clean(l)]
    for i, l in enumerate(lines):
        if l.endswith("Office") and i + 2 < len(lines):
            out[l.replace(" Office", "").replace("Cañon", "Canon")] = (lines[i + 2].split()[0], phone(lines[i + 1]))
    return out


offices = parse_contact_us(open(os.path.join(DIR, "3_contact_us_field_offices.txt"), encoding="utf-8").read())
list_b = parse_list_b(open(os.path.join(DIR, "2_office_list_b.txt"), encoding="utf-8").read())
print(f"Contact Us page: {len(offices)} field offices; list B: {len(list_b)}")

feats, probs = [], []
for o in offices:
    key = o["name"].replace(" Office", "").replace("Denver Metro BLVS", "Denver Metro BLVS")
    street = ", ".join(o["street"])
    # cross-check against list B (street number and phone)
    b = list_b.get(key)
    if b and (b[0] != street.split()[0] or b[1] != o.get("phone")) and key not in NOTES:
        probs.append(f"LIST B DIFFERS (no note): {key}: B={b}, Contact Us=({street.split()[0]}, {o.get('phone')})")
    blvs = "BLVS" in o["name"]
    name = "DVR Denver Metro Blind and Low Vision Services (BLVS) Office" if blvs else f"DVR {o['name']} Office"
    hours = HOURS + (". " + o["note"] if o.get("note") else "")
    rec = dict(name=name, address=street, city=o["city"].replace("Canon City", "Cañon City"),
               zip=o["zip"], phone=o.get("phone"), website=BLVS_URL if blvs else WEBSITE,
               services=SERVICES, verified=VERIFIED)
    f, p = geocoded_feature(dict(rec, zip=GEOCODE_ZIP.get(key, rec["zip"])), CAT, SRC, URL)
    if p:
        probs.append(p); continue
    f["properties"].update({k: v for k, v in dict(
        email="; ".join(o["emails"]) or None, area_served=o.get("area"), hours=hours,
        waitlist=WAITLIST, eligibility=ELIGIBILITY, youth_services=YOUTH,
        blind_low_vision_services=BLVS if blvs else None, services_source=SERVICES_SRC,
        mailing_address="; ".join(o["mailing"]) or None,
        status_note="New location (per DVR Contact Us page)" if o.get("new") else None,
        corrections_note=NOTES.get(key)).items() if v})
    feats.append(f)
write_layer("DVR_Offices.geojson", feats, probs)

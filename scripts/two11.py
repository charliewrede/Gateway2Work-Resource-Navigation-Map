"""
two11.py - read 2-1-1 Colorado search results copied by project staff (Data/raw/211_*.txt)
and turn them into one record per agency + street address.

Used by build_15_homelessness.py (Layer 15) and build_14_recovery_residences.py (Layer 14).

PRIVACY (project rule): listings with a "Confidential" / "No Physical Address" location and
all domestic violence / sexual assault services are dropped here, before any layer sees them.
"""
import glob, os, re
from common import RAW

SOURCE = "2-1-1 Colorado resource search (copied by project staff 2026-12-01)"
URL = "https://search.211colorado.org/"
VERIFIED = "Listed in 2-1-1 Colorado (copied by project staff 2026-12-01); address as listed by 2-1-1"
FILES = sorted(glob.glob(os.path.join(RAW, "211_housing_homeless_search*_2026-12-01.txt")))
DV = re.compile(r"domestic violence|sexual assault|sexual violence|sexual abuse|victim|survivor|safe house", re.I)
PHONE = re.compile(r"^\(?\d{3}\)?[\s.-]*\d{3}-\d{4}.*?(?=\s{2,}View Website|$)")
# Senior care, long-term care and medical lodging listings in the pastes: not homelessness/housing services.
NOT_HOUSING = re.compile(r"Assisted|Memory Care|Long-Term Care|Respite Care|Senior Care|Senior Living|Independent and"
                         r"|Indpendent and|Older Adult Program|Cancer|Lodging|Hospitalized|Military Members|Medical Housing|Brain Injur", re.I)
# Listed address is a sober-living house on a residential street: a private residence, never mapped.
PRIVATE_HOME = {"Murffs Coaching Corner"}
NOT_HOUSING_AGENCY = re.compile(r"Ronald McDonald|Fisher House|American Cancer Society", re.I)
CITY_FIX = {"Caсon City": "Cañon City", "Canon City": "Cañon City"}   # 2-1-1 text uses a Cyrillic 'с'


def _tidy(s):
    """'Services include:ShowersMealsHousing' -> 'Services include: Showers; Meals; Housing'"""
    s = re.sub(r":(?=\S)", ": ", s)
    return re.sub(r"(?<=[a-z\)])(?=[A-Z][a-z])", "; ", s).strip()


def parse_file(path):
    text = open(path, encoding="utf-8").read().split("-" * 70, 1)[1]
    text = text.replace("View Website", "View Website\n")          # some listings run together
    blocks = re.split(r"\n(?=[^\n]+\nAGENCY: )", text)
    out = []
    for b in blocks:
        lines = [l.rstrip() for l in b.splitlines()]
        try:
            i = next(k for k, l in enumerate(lines) if l.startswith("AGENCY: "))
        except StopIteration:
            continue                                                 # cut-off fragment, no agency
        title = lines[i - 1].split("I found a list of shelters:")[-1].strip()   # copier's note in paste 3
        rec = dict(title=title, agency=lines[i][8:].strip(), file=os.path.basename(path))
        rest = [l.strip() for l in lines[i + 1:] if l.strip()]
        loc = next((l for l in rest if l.startswith("LOCATION: ")), "")
        addr_line = next((l for l in rest if re.search(r",\s*CO\b", l) or l.startswith(("Confidential", "No Physical"))), "")
        rec["confidential"] = bool(re.search(r"Confidential|No Physical Address", loc + addr_line))
        parts = [p.strip() for p in re.sub(r"\s{2,}[\d.]+ miles$", "", addr_line).split(",")]
        if not rec["confidential"] and len(parts) >= 3 and parts[-1] == "CO":
            rec["address"], rec["city"] = ", ".join(parts[:-2]), CITY_FIX.get(parts[-2], parts[-2])
        k = rest.index(addr_line) + 1 if addr_line in rest else 0
        desc = []
        for l in rest[k:]:
            if l.startswith(("Eligibility:", "Hours:", "Want to update", "Print & Share", "Add to List")) or PHONE.match(l):
                break
            desc.append(l)
        rec["description"] = _tidy(" ".join(desc))
        el = next((l for l in rest if l.startswith("Eligibility:")), "")
        m = re.match(r"Eligibility:\s*(.*?)\s*(?:Area Served:\s*(.*))?$", el)
        rec["eligibility"] = _tidy(m.group(1)) if m and m.group(1) else None
        rec["area_served"] = m.group(2).strip() if m and m.group(2) else None
        hr = next((l for l in rest if l.startswith("Hours:")), "")
        rec["hours"] = hr[6:].strip() or None
        ph = next((PHONE.match(l).group(0).strip() for l in rest if PHONE.match(l)), None)
        rec["phone"] = ph
        rec["dv"] = bool(DV.search(rec["title"] + " " + rec["description"]))
        out.append(rec)
    return out


def listings():
    recs = [r for f in FILES for r in parse_file(f)]
    assert recs, "no 2-1-1 listings parsed"
    return recs


def sites(recs):
    """Mappable listings grouped by agency + street -> list of dicts; also returns what was skipped."""
    groups, skipped = {}, []
    for r in recs:
        if r["confidential"]:
            skipped.append((r["agency"], r["title"], "confidential / no physical address")); continue
        if r["agency"] in PRIVATE_HOME:
            skipped.append((r["agency"], r["title"], "sober-living home at a residential address (private residence, not mapped)")); continue
        if NOT_HOUSING.search(r["title"]) or NOT_HOUSING_AGENCY.search(r["agency"]):
            skipped.append((r["agency"], r["title"], "not a homelessness or housing service")); continue
        if r["dv"]:
            skipped.append((r["agency"], r["title"], "domestic violence / sexual assault service (not mapped)")); continue
        if not r.get("address"):
            skipped.append((r["agency"], r["title"], "address not parsed")); continue
        key = (r["agency"].lower(), re.sub(r"\W", "", r["address"].split(",")[0].lower()))
        g = groups.setdefault(key, dict(agency=r["agency"], address=r["address"], city=r["city"], items=[]))
        g["items"].append(r)
    return list(groups.values()), skipped


def combine(g):
    """One site -> popup fields (each listed service, with eligibility/hours of the first)."""
    titles = list(dict.fromkeys(i["title"] for i in g["items"]))
    first = g["items"][0]
    services = " | ".join(f"{i['title']}: {i['description']}" for i in
                          {i["title"]: i for i in g["items"]}.values())
    phones = list(dict.fromkeys(i["phone"] for i in g["items"] if i["phone"]))
    return dict(titles=titles, services=services, phone="; ".join(phones) or None,
                eligibility=first["eligibility"], area_served=first["area_served"], hours=first["hours"])

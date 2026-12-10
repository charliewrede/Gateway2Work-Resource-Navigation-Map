"""
Layer 10 - Reentry and Transitional Services
(Layer 12, Halfway Houses, was retired 2026-11-30; its 3 sites moved to Layer 14,
 scripts/build_14_recovery_residences.py.)

PROVENANCE SUMMARY (full write-up: Data/sources/10_Reentry.md)
  WAGEES network : official partner roster + each partner's page on wageesco.org
                   (Latino Coalition for Community Leadership, CDOC's WAGEES
                   grant intermediary). Raw: Data/raw/wagees_partners.html,
                   Data/raw/wagees/*.html. Addresses from the page text or the
                   page's embedded Google Maps link.
  Layer 10 maps WAGEES partners only (project decision 2026-11-30). Center for
                   Employment Opportunities (Denver, Colorado Springs) and CCJRC were
                   removed; see git history before that date.
"""
from common import geocoded_feature, write_layer

W = "https://wageesco.org/community-partners/"
WSRC = "Colorado WAGEES Community Partners roster (wageesco.org, LCCL)"

REENTRY = [
 # name, address, city, zip, phone, website, source_url, services, wagees
 ("Second Chance Center", "224 Potomac Street", "Aurora", "80011", "303-909-0813", "https://www.scccolorado.org/", W+"second-chance-center/",
  "Reentry case management, employment prep, housing (CREW transitional housing), record-sealing events; WAGEES partner (Aurora, Englewood, Westminster)", True),
 ("The Reentry Initiative", "402 Kimbark Street", "Longmont", "80501", "720-640-9513", "https://www.reentryinitiative.org/", W+"the-reentry-initiative/",
  "Reentry mentoring, employment and transitional support; WAGEES partner (Boulder, Longmont)", True),
 ("The Empowerment Program (women only)", "1600 York Street", "Denver", "80206", "303-320-1989", "https://www.empowermentprogram.org/", W+"the-empowerment-program/",
  "Gender-responsive reentry, housing, employment and health services for women; WAGEES partner", True),
 ("Life-Line Colorado", "1240 W Bayaud Avenue", "Denver", "80223", "720-328-5650", "https://life-linecolorado.org/", W+"life-line-colorado/",
  "Peer reentry mentoring and support; WAGEES partner (Denver, Englewood, Westminster)", True),
 ("Servicios de La Raza", "3131 W 14th Avenue", "Denver", "80204", "303-953-5918", "https://serviciosdelaraza.org/", W+"servicios-de-la-raza/",
  "Culturally responsive reentry and employment services; WAGEES partner", True),
 ("The Don't Look Back Center", "14211 E 4th Avenue, Building 3, Suite 305", "Aurora", "80011", "720-638-8397", "https://thedontlookbackcenter.org/", W+"tdlbc/",
  "Gender-responsive reentry services; WAGEES partner (Aurora)", True),
 ("Hazelbrook Community Center", "1120 N Circle Drive, Suite 120", "Colorado Springs", "80909", "719-748-7285", "https://hazelbrookcommunity.org", W+"hazelbrook/",
  "Reentry services; WAGEES partner (Colorado Springs, Englewood)", True),
 ("Elk Meadow Enduring Connections", "685 Citadel Drive East, Suite 510", "Colorado Springs", "80909", "719-452-0393", None, "https://wageesco.org/community-partners/elk-meadow-enduring-connections/",
  "Reentry services; WAGEES partner (Colorado Springs)", True),
 ("Homeward Alliance", "242 Conifer Street", "Fort Collins", "80524", "970-658-9878", "https://www.homewardalliance.org/", W+"homeward-alliance/",
  "Reentry and housing navigation; WAGEES partner (Larimer, Jackson)", True),
 ("The Rock Found", "1542 7th Avenue", "Greeley", "80631", "970-352-9571", "https://www.therockfound.org/", W+"the-rock-found/",
  "Reentry employment, transitional housing, community reintegration; WAGEES partner (Weld)", True),
 ("Cooperating Ministry of Logan County", "230 N 10th Avenue", "Sterling", "80751", "970-522-6405", "https://www.coopminlc.com/", "https://www.coopminlc.com/",
  "Reentry support; WAGEES partner (Sterling parole area)", True),
 ("Loaves & Fishes Ministries", "241 Justice Center Road", "Canon City", "81212", "719-275-0593", "http://lfministries.org/", W+"loaves-and-fishes/",
  "Reentry support; WAGEES partner (Canon City)", True),
 ("Manna Soup Kitchen", "1100 Avenida Del Sol", "Durango", "81301", "970-385-5095", "https://www.mannasoupkitchen.org/", W+"manna/",
  "Reentry and basic-needs support; WAGEES partner (Durango)", True),
 ("The Pinon Project", "210 E Main Street", "Cortez", "81321", "970-564-3811", "https://www.pinonproject.org/", W+"the-pinon-project/",
  "Reentry and family services; WAGEES partner (Cortez/Durango area)", True),
 ("Valley-Wide Health Systems (WAGEES reentry)", "711 Barnes Avenue", "La Junta", "81050", "719-384-5446", "https://valley-widehealth.org/", "https://wageesco.org/valley-wide",
  "Reentry services; WAGEES partner (La Junta parole area)", True),
 ("The Freedom Institute - Grand Junction (Western Slope WAGEES)", "930 Main Street", "Grand Junction", "81501", "970-778-5558", None, "https://wageesco.org/community-partners/freedom-institute-grand-junction/",
  "Reentry services; WAGEES partner (Grand Junction, Rifle, Craig by appointment)", True),
 ("The Freedom Institute - Montrose (Western Slope WAGEES)", "307 E Main Street", "Montrose", "81401", "970-787-5972", None, "https://wageesco.org/community-partners/freedom-institute-montrose/",
  "Reentry services; WAGEES partner (Montrose)", True),
]

feats, probs = [], []
for name, a, city, z, ph, web, url, svc, wag in REENTRY:
    assert wag, f"Layer 10 maps WAGEES partners only: {name}"
    src = WSRC
    # no website of its own found (searched 2026-12-10): link the WAGEES partner page
    f, p = geocoded_feature(dict(name=name, address=a, city=city, zip=z, phone=ph, website=web or url, services=svc),
                            "Reentry and Transitional Services", src, url)
    if p: probs.append(p); continue
    f["properties"]["wagees_partner"] = "Yes" if wag else "No"
    if "Valley-Wide" in name:
        f["properties"]["verified"] = "WAGEES page printed ZIP as 80150 (typo); corrected to La Junta's 81050"
    feats.append(f)
write_layer("Reentry_and_Transitional_Services.geojson", feats, probs)


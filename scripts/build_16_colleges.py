"""
Layer 16 - Community Colleges and Technical Schools

PROVENANCE SUMMARY (full write-up: Data/sources/16_Community_Colleges_and_Technical_Schools.md)
  Source : U.S. Dept. of Education, NCES IPEDS Institutional Characteristics
           (Directory) 2024, via the Urban Institute Education Data API
           https://educationdata.urban.org/api/v1/college-university/ipeds/directory/2024/?fips=8
           Raw: Data/raw/ipeds_dir_CO_2024.json
  Coords : IPEDS latitude/longitude (supplied by NCES).
  Added  : CMU Tech (formerly Western Colorado Community College) and San Juan
           Basin Technical College, which are not separate IPEDS institutions.
"""
import json, os
from common import fetch, make_feature, geocoded_feature, write_layer, RAW

CAT = "Community Colleges and Technical Schools"
API = "https://educationdata.urban.org/api/v1/college-university/ipeds/directory/2024/?fips=8"
rows = json.loads(fetch(API, "ipeds_dir_CO_2024.json"))["results"]

# Public institutions that are community/technical colleges but report as
# "4-year" in IPEDS because they now award a few bachelor's degrees.
PUBLIC_CC = {"Aims Community College", "Colorado Mountain College"}
SECTOR = {4: "Public 2-year", 5: "Private nonprofit 2-year", 6: "Private for-profit 2-year",
          7: "Public less-than-2-year", 8: "Private nonprofit less-than-2-year",
          9: "Private for-profit less-than-2-year"}

feats = []
for r in rows:
    if r.get("currently_active_ipeds") != 1:
        continue
    cccs = r.get("inst_system_name") == "Colorado Community College System"
    if r["sector"] in SECTOR:
        kind = SECTOR[r["sector"]]
        group = ("Public community/technical college" if r["sector"] in (4, 7)
                 else "Cosmetology/beauty school" if r["sector"] == 9 and any(w in r["inst_name"].lower() for w in ("beauty", "salon", "paul mitchell", "aveda", "hair", "cheeks", "tigi", "stacey james", "avalon"))
                 else "Private career/technical school")
    elif r["sector"] == 1 and (cccs or r["inst_name"] in PUBLIC_CC):
        kind, group = "Public (IPEDS 4-year; primarily associate/certificate)", "Public community/technical college"
    else:
        continue
    feats.append(make_feature(float(r["longitude"]), float(r["latitude"]),
        name=r["inst_name"], category=CAT, school_type=group, ipeds_sector=kind,
        system="Colorado Community College System" if cccs else None,
        address=r["address"], city=r["city"].replace("  ", " "), zip=str(r["zip"])[:5],
        county=(r.get("county_name") or "").replace(" County", "") or None,
        phone=r.get("phone_number"), website=r.get("url_school"),
        ipeds_unitid=r["unitid"],
        source="NCES IPEDS Directory 2024 (via Urban Institute Education Data API)",
        source_url=API, geocode="source (IPEDS)"))

ADD = [
 dict(name="CMU Tech (formerly Western Colorado Community College) - Bishop Campus", address="2508 Blichmann Avenue",
      city="Grand Junction", zip="81505", phone="970-255-2600", school_type="Public community/technical college",
      source="Colorado Mesa University contact page; CMU Tech campus map (renamed from WCCC Aug 1, 2023)",
      source_url="https://www.coloradomesa.edu/campus-info/contact.html", website="https://www.coloradomesa.edu/tech/index.html"),
 dict(name="San Juan Basin Technical College", address="33057 Highway 160", city="Mancos", zip="81328",
      phone="970-565-8457", school_type="Public community/technical college",
      source="U.S. Dept. of Education DAPIP accreditation database (via SkillPlum listing)",
      source_url="https://skillplum.com/school/san-juan-basin-technical-college-mancos-co",
      website="https://pueblocc.edu/Mancos",
      status_note="sjbtc.edu no longer loads (2026-12-10). Pueblo Community College Southwest now runs its Mancos campus at this same address (pueblocc.edu/Mancos, 970-564-6201); confirm whether SJBTC still operates separately."),
]
# Branch campuses (IPEDS lists only each college's main campus). From each
# college's own campus/locations page, read 2026-12-10. Online, high-school
# concurrent-enrollment and military-base-only sites are left out.
# (college, campus name, address, city, zip, phone, page)
BRANCHES = [
 ("Aims Community College", "Fort Lupton Campus", "260 College Avenue", "Fort Lupton", "80621", None, "https://catalog.aims.edu/content.php?catoid=47&navoid=5792"),
 ("Aims Community College", "Loveland Campus", "104 E 4th Street", "Loveland", "80537", None, "https://www.aims.edu/locations/loveland-campus"),
 ("Aims Community College", "Windsor Campus", "1130 Southgate Drive", "Windsor", "80550", None, "https://www.aims.edu/locations/windsor-campus"),
 ("Arapahoe Community College", "Sturm Collaboration Campus at Castle Rock", "4500 Limelight Avenue", "Castle Rock", "80109", "303-660-3160", "https://www.arapahoe.edu/about-acc/locations"),
 ("Arapahoe Community College", "ACC at DCSD Legacy Campus", "10035 S Peoria Street", "Lone Tree", "80134", "303-734-3853", "https://www.arapahoe.edu/about-acc/locations"),
 ("Community College of Aurora", "Centennial - Campus for Healthcare and First Responders", "12650 E Arapahoe Road, Suite 100", "Centennial", "80112", "303-360-4700", "https://www.ccaurora.edu/"),
 ("Community College of Aurora", "Lowry Studios", "9075 E Lowry Boulevard", "Denver", "80230", "303-360-4700", "https://www.ccaurora.edu/"),
 ("Community College of Denver", "Advanced Manufacturing Center", "2570 31st Street", "Denver", "80216", "303-289-1249", "https://www.ccd.edu/about/campus-information"),
 ("Community College of Denver", "Center for Health Sciences at Lowry", "1070 Alton Way", "Denver", "80230", "303-365-8300", "https://www.ccd.edu/about/campus-information"),
 ("Colorado Mountain College", "Leadville", "901 S Hwy 24", "Leadville", "80461", "719-486-2015", "https://coloradomtn.edu/campuses/leadville/"),
 ("Colorado Mountain College", "Spring Valley at Glenwood Springs", "3000 County Road 114", "Glenwood Springs", "81601", "970-945-7481", "https://coloradomtn.edu/campuses/spring-valley/"),
 ("Colorado Mountain College", "Steamboat Springs", "1275 Crawford Avenue", "Steamboat Springs", "80487", "970-870-4444", "https://coloradomtn.edu/campuses/steamboat-springs/"),
 ("Colorado Mountain College", "Aspen", "0255 Sage Way", "Aspen", "81611", "970-925-7740", "https://coloradomtn.edu/campuses/aspen/"),
 ("Colorado Mountain College", "Breckenridge", "107 Denison Placer Road", "Breckenridge", "80424", "970-453-6757", "https://coloradomtn.edu/campuses/breckenridge-dillon/"),
 ("Colorado Mountain College", "Dillon", "333 Fiedler Avenue", "Dillon", "80435", "970-468-5989", "https://coloradomtn.edu/campuses/breckenridge-dillon/"),
 ("Colorado Mountain College", "Carbondale", "690 Colorado Avenue", "Carbondale", "81623", "970-963-2172", "https://coloradomtn.edu/campuses/carbondale/"),
 ("Colorado Mountain College", "Glenwood Springs (Blake Avenue)", "1402 Blake Avenue", "Glenwood Springs", "81601", "970-945-7486", "https://coloradomtn.edu/campuses/glenwood-springs/"),
 ("Colorado Mountain College", "Rifle", "3695 Airport Road", "Rifle", "81650", "970-625-6900", "https://coloradomtn.edu/campuses/rifle/"),
 ("Colorado Mountain College", "Salida", "349 E 9th Street", "Salida", "81201", "719-530-7900", "https://coloradomtn.edu/campuses/salida/"),
 ("Colorado Mountain College", "Vail Valley at Edwards", "150 Miller Ranch Road", "Edwards", "81632", "970-569-2900", "https://coloradomtn.edu/campuses/vail-valley-edwards/"),
 ("Front Range Community College", "Boulder County Campus", "2190 Miller Drive", "Longmont", "80501", "303-678-3722", "https://www.frontrange.edu/campuses-online/index.html"),
 ("Front Range Community College", "Larimer Campus", "4616 S Shields Street", "Fort Collins", "80526", "970-226-2500", "https://www.frontrange.edu/campuses-online/index.html"),
 ("Northeastern Junior College", "Applied Technology Campus", "318 Hagan Street", "Sterling", "80751", "970-521-6739", "https://www.njc.edu/locations/applied-technology-campus"),
 ("Northeastern Junior College", "Yuma Campus", "910 S Main Street", "Yuma", "80759", "970-526-5121", "https://www.njc.edu/locations/yuma-campus"),
 ("Pikes Peak State College", "Rampart Range Campus", "2070 Interquest Parkway", "Colorado Springs", "80921", "719-502-2000", "https://www.pikespeak.edu/about/locations-maps.php"),
 ("Pikes Peak State College", "Downtown Campus", "100 W Pikes Peak Avenue", "Colorado Springs", "80903", "719-502-2000", "https://www.pikespeak.edu/about/locations-maps.php"),
 ("Pikes Peak State College", "Center for Healthcare Education & Simulation", "1850 Cypress Semi Drive", "Colorado Springs", "80921", "719-502-2000", "https://www.pikespeak.edu/about/locations-maps.php"),
 ("Pueblo Community College", "Fremont Campus", "51320 W Highway 50", "Canon City", "81212", "719-296-6101", "https://www.pueblocc.edu/locations"),
 ("Pueblo Community College", "Durango Site (Southwest)", "701 Camino del Rio", "Durango", "81301", "970-385-2020", "https://www.pueblocc.edu/locations"),
 ("Pueblo Community College", "Teaching & Learning Center (Nursing and Allied Health)", "1000 Minnequa Avenue", "Pueblo", "81004", "719-549-3200", "https://www.pueblocc.edu/locations"),
 ("Red Rocks Community College", "Arvada Campus", "10280 W 55th Avenue", "Arvada", "80002", "303-914-6010", "https://www.rrcc.edu/about/campuses"),
 ("Trinidad State College", "Valley Campus", "1011 Main Street", "Alamosa", "81101", "719-589-7000", "https://www.trinidadstate.edu/locations/index.html"),
 ("Colorado Northwestern Community College", "Craig Campus", "2801 W 9th Street", "Craig", "81625", "800-562-1105", "https://www.cncc.edu/about/locations.php"),
]

probs = []
for r in ADD:
    st = r.pop("school_type")
    f, p = geocoded_feature(r, CAT, r["source"], r["source_url"])
    if p: probs.append(p); continue
    f["properties"]["school_type"] = st
    if r.get("status_note"): f["properties"]["status_note"] = r["status_note"]
    feats.append(f)

# Three campuses the street geocoders cannot match: placed at the campus as
# mapped in OpenStreetMap (named campus feature, checked 2026-12-10).
from common import set_manual
set_manual("3000 County Road 114, Glenwood Springs, CO 81601", -107.2351480, 39.4701131, "OSM: Colorado Mountain College, 3000 Swoop's Loop (Spring Valley)")
set_manual("107 Denison Placer Road, Breckenridge, CO 80424", -106.0510817, 39.5139569, "OSM: Colorado Mountain College Breckenridge building")
set_manual("51320 W Highway 50, Canon City, CO 81212", -105.2557206, 38.4419587, "OSM: Pueblo Community College (Fremont Campus)")
main = {f["properties"]["name"]: f["properties"] for f in feats}
for f in feats:
    f["properties"]["campus_type"] = "Main campus (IPEDS)"
for college, campus, a, city, z, ph, page in BRANCHES:
    parent = next((v for k, v in main.items() if k.startswith(college)), None)
    if parent is None:
        probs.append(f"BRANCH PARENT NOT FOUND: {college}"); continue
    f, p = geocoded_feature(dict(name=f"{college} - {campus}", address=a, city=city, zip=z, phone=ph, website=page),
                            CAT, f"{college} campus/locations page (college's own website)", page)
    if p: probs.append(p); continue
    f["properties"].update(school_type=parent.get("school_type"), campus_type="Branch campus (college website)",
                           system=parent.get("system"))
    feats.append(f)
write_layer("Community_Colleges_and_Technical_Schools.geojson", feats, probs)
import collections
print(collections.Counter(f["properties"]["school_type"] for f in feats))

"""
Layer 8 - IPS (Individual Placement and Support) Supported-Employment Agencies

PROVENANCE SUMMARY (full write-up: Data/sources/08_IPS.md)
  Provider list : Colorado Behavioral Health Administration (BHA), IPS page,
                  "Colorado IPS Providers" section
                  https://bha.colorado.gov/behavioral-health/ips (page last updated 2026-10-28)
                  bha.colorado.gov blocks automated tools, so project staff copied
                  the page on 2026-11-29; saved unchanged as
                  Data/raw/bha_ips_page_2026-11-29.txt and parsed here.
                  Every provider on the list is mapped and no others.
  Addresses     : the BHA list has none. Each agency is placed at the site in
                  ADDRESSES below (main office from Layer 23 / provider website,
                  or the agency's SAMHSA FindTreatment record in the town BHA names).
"""
import os, re
from common import RAW, geocoded_feature, write_layer

CAT = "IPS Agencies"
RAW_FILE = os.path.join(RAW, "bha_ips_page_2026-11-29.txt")
SRC = "Colorado Behavioral Health Administration (BHA), Individual Placement and Support page - Colorado IPS Providers"
URL = "https://bha.colorado.gov/behavioral-health/ips"
VERIFIED = "Official BHA IPS provider list, copied from the BHA page by project staff 2026-11-29"
SERVICES = "IPS supported employment (rapid job search, competitive jobs, integrated with treatment)"

# BHA name -> (map name, address, city, zip, phone, address source, correction note)
ADDRESSES = {
 "AllHealth Network (AHN)": ("AllHealth Network (AHN) - IPS", "5500 S Sycamore Street", "Littleton", "80120", "303-730-8858",
     "SAMHSA FindTreatment record", None),
 "Axis Health System": ("Axis Health System - IPS", "1125 Three Springs Boulevard", "Durango", "81301", "970-259-2162",
     "main office (Layer 23)", None),
 "Behavioral Health Group (BHG) Longmont": ("Behavioral Health Group (BHG) Longmont - IPS", "850 23rd Avenue", "Longmont", "80501", "303-245-0123",
     "SAMHSA FindTreatment record (BHG Longmont Treatment Center)", None),
 "Centennial Mental Health": ("Centennial Mental Health Center - IPS", "211 W Main Street, Suite 1", "Sterling", "80751", "970-522-4549",
     "main office (Layer 23; centennialmhc.org)", None),
 "Colorado Coalition for the Homeless": ("Colorado Coalition for the Homeless - IPS", "2111 Champa Street", "Denver", "80205", None,
     "organization headquarters (GuideStar profile)", None),
 "Community Reach Center": ("Community Reach Center - IPS", "8989 Huron Street", "Thornton", "80260", "303-853-3500",
     "main office (Layer 23)", None),
 "Crossroads Turning Point": ("Crossroads' Turning Points - IPS", "509 E 13th Street", "Pueblo", "81001", "719-546-6666",
     "SAMHSA FindTreatment record",
     "BHA list spells it 'Crossroads Turning Point'; the agency's name is Crossroads' Turning Points."),
 "Diversus Health Mental Health": ("Diversus Health - IPS", "115 S Parkside Drive", "Colorado Springs", "80910", "719-572-6100",
     "main office (Layer 23)", None),
 "Jefferson Center for Mental Health": ("Jefferson Center for Mental Health - IPS", "4851 Independence Street", "Wheat Ridge", "80033", "303-425-0300",
     "main office (Layer 23)", None),
 "North Range Behavioral Health": ("North Range Behavioral Health - IPS", "1260 H Street", "Greeley", "80631", "970-347-2120",
     "North Range locations page: IPS is offered at the Island Grove Center/H Street Building",
     "Moved 2026-12-10 from the 1306 11th Ave main office to 1260 H St, the site North Range's own locations page names for IPS."),
 "Summit Stone Health Partners": ("SummitStone Health Partners - IPS", "1217 Riverside Avenue", "Fort Collins", "80524", "970-494-4200",
     "main office (Layer 23)",
     "BHA list spells it 'Summit Stone'; the agency's name is SummitStone Health Partners."),
}

# Agency web pages and program details (each agency's own site, read 2026-12-10)
WEB = {
 "AllHealth Network (AHN)": ("https://www.allhealthnetwork.org/news-updates/ips-at-allhealth-network-supporting-clients-on-the-path-to-employment/",
    "IPS run to fidelity: resume help, mock interviews, job development and placement. Clients must already be in AllHealth treatment beyond medication management alone."),
 "Axis Health System": ("https://www.axishealthsystem.org/treatment-services/community-services/supported-employment-educational-services/",
    "IPS supported employment and education: a dedicated employment specialist, employer matching and follow-along check-ins. Call 970-252-3200 and ask for a Supported Employment Specialist."),
 "Behavioral Health Group (BHG) Longmont": ("https://www.bhgrecovery.com/locations/longmont-co/",
    "Opioid treatment program (methadone, buprenorphine, naltrexone). BHG's site does not describe its IPS program; ask the Longmont clinic."),
 "Centennial Mental Health": ("https://www.centennialmhc.org/", "Community mental health center for 10 northeast Colorado counties. Its site does not describe IPS; ask any office."),
 "Colorado Coalition for the Homeless": ("https://employmentservices.coloradocoalition.org/",
    "Employment Services program of the Coalition; health centers at Stout Street, West End and 48th Avenue."),
 "Community Reach Center": ("https://www.communityreachcenter.org/", "Adams County community mental health center. Its site does not describe IPS; ask any outpatient office."),
 "Crossroads Turning Point": ("https://www.crossroadstp.org/", "Substance use treatment in Pueblo and southern Colorado. Its site does not describe IPS; ask the 13th Street campus."),
 "Diversus Health Mental Health": ("https://diversushealth.org/", "Pikes Peak region community mental health center (formerly AspenPointe). Its site does not list IPS or clinic addresses; call 844-493-8255."),
 "Jefferson Center for Mental Health": ("https://www.jcmh.org/supporting-mental-health-through-vocational-services/",
    "Vocational services free to anyone in Jefferson Center treatment; refer through your therapist or by phone (303-425-0300)."),
 "North Range Behavioral Health": ("https://northrange.org/network-of-services/adult-services/",
    "Supported Employment through IPS for people with mental illness and/or substance use disorders, at the Island Grove Center/H Street Building. Frontier House clubhouse (1407 8th Ave) also offers vocational and educational help."),
 "Summit Stone Health Partners": ("https://www.summitstone.org/", "Larimer County mental health center. Its site does not describe IPS; Spirit Crossing Clubhouse offers employment assistance (970-786-2002)."),
}

# Other outpatient locations of each IPS agency, from each agency's own
# locations page (2026-12-10). These are NOT confirmed IPS sites: clients ask
# there. Left out: pharmacies, kiosks, crisis/detox and residential units,
# administrative offices, and BHG clinics other than Longmont (BHA lists only
# BHG Longmont). (agency key, site name, address, city, zip, phone, page)
LOCS = [
 ("AllHealth Network (AHN)", "Dransfeldt (Parker)", "10350 Dransfeldt Road", "Parker", "", "303-730-8858", "https://www.allhealthnetwork.org/locations/"),
 ("AllHealth Network (AHN)", "Crown Point Plaza (Parker)", "9235 Crown Crest Boulevard, Suite 250", "Parker", "", "303-730-8858", "https://www.allhealthnetwork.org/locations/"),
 ("AllHealth Network (AHN)", "Southwood (Littleton)", "61 W Davies Avenue", "Littleton", "", "303-730-8858", "https://www.allhealthnetwork.org/locations/"),
 ("AllHealth Network (AHN)", "Wellness Center (Littleton)", "5554 S Prince Street", "Littleton", "", "303-730-8858", "https://www.allhealthnetwork.org/locations/"),
 ("AllHealth Network (AHN)", "Highlands Ranch", "200 Plaza Drive, Suite 200", "Highlands Ranch", "", "303-730-8858", "https://www.allhealthnetwork.org/locations/"),
 ("AllHealth Network (AHN)", "DTC", "155 Inverness Drive W, Suite 100", "Englewood", "", "303-730-8858", "https://www.allhealthnetwork.org/locations/"),
 ("AllHealth Network (AHN)", "Centennial (Arapahoe Medical Center)", "13111 E Briarwood Avenue, Suite 260", "Centennial", "", "303-730-8858", "https://www.allhealthnetwork.org/locations/"),
 ("AllHealth Network (AHN)", "Castle Rock", "2356 Meadows Boulevard, Suite 230B", "Castle Rock", "", "303-730-8858", "https://www.allhealthnetwork.org/locations/"),
 ("Axis Health System", "Delta", "107 W 11th Street", "Delta", "81416", "970-252-3200", "https://www.axishealthsystem.org/locations/mental-health-delta/"),
 ("Axis Health System", "Gunnison", "710 N Taylor Street", "Gunnison", "81230", "970-252-3200", "https://www.axishealthsystem.org/locations/mental-health-gunnison/"),
 ("Axis Health System", "Montrose Behavioral Health", "605 Miami Road", "Montrose", "81401", "970-252-3200", "https://www.axishealthsystem.org/locations/montrose/behavioral-health/"),
 ("Axis Health System", "Cortez Integrated Healthcare", "691 E Empire Street", "Cortez", "81321", "970-565-7946", "https://www.axishealthsystem.org/locations/cortez/cortez-integrated-healthcare/"),
 ("Axis Health System", "Dove Creek Integrated Healthcare", "495 4th Street", "Dove Creek", "81324", "970-677-2291", "https://www.axishealthsystem.org/locations/dove-creek/dove-creek-integrated-healthcare/"),
 ("Axis Health System", "Durango Integrated Healthcare", "150 Mercury Village Drive", "Durango", "81303", "970-335-2422", "https://www.axishealthsystem.org/locations/durango/durango-integrated/"),
 ("Axis Health System", "Pagosa Springs Integrated Healthcare", "52 Village Drive", "Pagosa Springs", "81147", "970-264-2104", "https://www.axishealthsystem.org/pagosa-springs-integrated-healthcare/"),
 ("Centennial Mental Health", "Akron", "871 E 1st Street", "Akron", "80720", "970-345-2254", "https://www.centennialmhc.org/locations/akron/"),
 ("Centennial Mental Health", "Burlington", "1291 Circle Drive", "Burlington", "80807", "719-346-8183", "https://www.centennialmhc.org/locations/burlington/"),
 ("Centennial Mental Health", "Cheyenne Wells (by appointment)", "80 E 1st Street N", "Cheyenne Wells", "80810", "719-346-8183", "https://www.centennialmhc.org/locations/cheyenne-wells/"),
 ("Centennial Mental Health", "Elizabeth", "650 E Walnut Street", "Elizabeth", "80107", "303-646-4519", "https://www.centennialmhc.org/locations/elizabeth/"),
 ("Centennial Mental Health", "Fort Morgan", "821 E Railroad Avenue", "Fort Morgan", "80701", "970-867-4924", "https://www.centennialmhc.org/locations/fortmorgan/"),
 ("Centennial Mental Health", "Holyoke", "115 N Campbell Avenue", "Holyoke", "80734", "970-854-2114", "https://www.centennialmhc.org/locations/holyoke/"),
 ("Centennial Mental Health", "Julesburg", "118 W 3rd Street", "Julesburg", "80737", "970-474-3769", "https://www.centennialmhc.org/locations/julesburg/"),
 ("Centennial Mental Health", "Limon", "606 Main Street", "Limon", "80828", "719-775-2313", "https://www.centennialmhc.org/locations/limon/"),
 ("Centennial Mental Health", "Yuma", "215 S Ash Street", "Yuma", "80759", "970-848-5412", "https://www.centennialmhc.org/locations/yuma/"),
 ("Centennial Mental Health", "Wray", "365 W 2nd Street", "Wray", "80758", "970-332-3133", "https://www.centennialmhc.org/locations/wray/"),
 ("Colorado Coalition for the Homeless", "Stout Street Health Center", "2130 Stout Street", "Denver", "80205", "303-293-2220", "https://www.coloradocoalition.org/healthlocations"),
 ("Colorado Coalition for the Homeless", "West End Health Center", "5050 W Colfax Avenue", "Denver", "80204", "303-293-2220", "https://www.coloradocoalition.org/healthlocations"),
 ("Colorado Coalition for the Homeless", "48th Avenue Health Center (inside Denver Rescue Mission)", "4600 E 48th Avenue", "Denver", "80216", "303-293-2220", "https://www.coloradocoalition.org/healthlocations"),
 ("Community Reach Center", "Commerce City (opening soon)", "18335 E 103rd Avenue, Suite 201", "Commerce City", "80022", "303-853-3500", "https://www.communityreachcenter.org/locations/"),
 ("Community Reach Center", "Brighton", "1850 E Egbert Street, Suite 200", "Brighton", "80601", "303-487-7240", "https://www.communityreachcenter.org/locations/"),
 ("Community Reach Center", "Northglenn", "11285 Highline Drive", "Northglenn", "80233", "303-853-3500", "https://www.communityreachcenter.org/locations/"),
 ("Community Reach Center", "Westminster", "3621 W 73rd Avenue", "Westminster", "80030", "303-853-3500", "https://www.communityreachcenter.org/locations/"),
 ("Crossroads Turning Point", "Bonforte Blvd (outpatient)", "1615 Bonforte Boulevard", "Pueblo", "81001", "719-404-1992", "https://www.crossroadstp.org/locations"),
 ("Crossroads Turning Point", "PIVOT (justice-involved treatment)", "121 E Northern Avenue", "Pueblo", "81006", "719-696-9345", "https://www.crossroadstp.org/locations"),
 ("Crossroads Turning Point", "Walsenburg", "615 Russell Avenue", "Walsenburg", "81089", "719-738-2076", "https://www.crossroadstp.org/locations"),
 ("Crossroads Turning Point", "Trinidad", "1004 Carbon Place", "Trinidad", "81082", "719-846-4481", "https://www.crossroadstp.org/locations"),
 ("Crossroads Turning Point", "Lamar (outpatient, DUI)", "3501 S Main Street", "Lamar", "81052", "719-336-2600", "https://www.crossroadstp.org/locations"),
 ("Crossroads Turning Point", "Alamosa Campus (outpatient)", "2265 Lava Lane", "Alamosa", "81101", "719-589-5176", "https://www.crossroadstp.org/locations"),
 ("Crossroads Turning Point", "Monte Vista (by appointment)", "739 1st Avenue", "Monte Vista", "81144", "719-852-3955", "https://www.crossroadstp.org/locations"),
 ("Crossroads Turning Point", "Maxwell Street (outpatient)", "1026 Maxwell Street", "Colorado Springs", "80906", "719-419-7959", "https://www.crossroadstp.org/locations"),
 ("Jefferson Center for Mental Health", "Alameda Office", "5801 W Alameda Avenue", "Lakewood", "80226", "303-425-0300", "https://www.jcmh.org/locations/"),
 ("Jefferson Center for Mental Health", "Clear Creek County Health and Wellness Center (by appointment)", "1969 Miner Street", "Idaho Springs", "80452", "303-425-0300", "https://www.jcmh.org/locations/"),
 ("Jefferson Center for Mental Health", "Evergreen Office", "31207 Keats Way, Suite 202", "Evergreen", "80439", "303-425-0300", "https://www.jcmh.org/locations/"),
 ("Jefferson Center for Mental Health", "Gilpin County Public Health Building (by appointment)", "15193 Highway 119", "Black Hawk", "80422", "303-425-0300", "https://www.jcmh.org/locations/"),
 ("Jefferson Center for Mental Health", "North Wadsworth Office", "7828 Vance Drive", "Arvada", "80003", "303-425-0300", "https://www.jcmh.org/locations/"),
 ("Jefferson Center for Mental Health", "Union Square Health Plaza", "12055 W 2nd Place", "Lakewood", "80228", "303-425-0300", "https://www.jcmh.org/locations/"),
 ("Jefferson Center for Mental Health", "West Colfax Office", "9485 W Colfax Avenue", "Lakewood", "80215", "303-425-0300", "https://www.jcmh.org/locations/"),
 ("North Range Behavioral Health", "Frontier House (clubhouse; vocational and educational services)", "1407 8th Avenue", "Greeley", "80631", "970-347-2128", "https://northrange.org/about-us/locations/"),
 ("North Range Behavioral Health", "Dale Peterson Building (adult intensive services)", "1306 11th Avenue", "Greeley", "80631", "970-347-2120", "https://northrange.org/about-us/locations/"),
 ("North Range Behavioral Health", "Main Center", "1300 N 17th Avenue", "Greeley", "80631", "970-347-2120", "https://northrange.org/about-us/locations/"),
 ("North Range Behavioral Health", "Counseling Center at Carbon Valley", "5901 Majestic Street", "Frederick", "80504", "970-347-2126", "https://northrange.org/about-us/locations/"),
 ("North Range Behavioral Health", "Counseling Center at Fort Lupton", "145 1st Street", "Fort Lupton", "80621", "970-347-2129", "https://northrange.org/about-us/locations/"),
 ("North Range Behavioral Health", "Counseling Center at West Greeley", "7251 W 20th Street, Building C", "Greeley", "80634", "970-347-2123", "https://northrange.org/about-us/locations/"),
 ("North Range Behavioral Health", "Counseling Center at Windsor", "1170 W Ash Street, Suite 100", "Windsor", "80550", "970-347-2320", "https://northrange.org/about-us/locations/"),
 ("Summit Stone Health Partners", "Fort Collins - Bristlecone", "114 Bristlecone Drive", "Fort Collins", "80524", "970-494-4200", "https://www.summitstone.org/all-locations/"),
 ("Summit Stone Health Partners", "Fort Collins - Centre", "700 Centre Avenue", "Fort Collins", "80526", "970-494-4200", "https://www.summitstone.org/all-locations/"),
 ("Summit Stone Health Partners", "Loveland - Wilson", "1250 N Wilson Avenue", "Loveland", "80537", "970-494-4200", "https://www.summitstone.org/all-locations/"),
 ("Summit Stone Health Partners", "Loveland - Orchards", "221 E 29th Street, Suite 101", "Loveland", "80538", "970-494-4200", "https://www.summitstone.org/all-locations/"),
 ("Summit Stone Health Partners", "Estes Park", "1950 Red Tail Hawk Drive", "Estes Park", "80517", "970-586-9105", "https://www.summitstone.org/all-locations/"),
]

# --- parse the "Colorado IPS Providers" list: "Name: serves ..." lines
text = open(RAW_FILE, encoding="utf-8").read()
section = text.split("Colorado IPS Providers", 1)[1].split("Another key feature", 1)[0]
providers = [(m.group(1).strip(), m.group(2).strip())
             for m in re.finditer(r"^(.+?)\s*:\s*serves\s+(.+)$", section, re.M)]
print(f"BHA list: {len(providers)} providers")
missing = [n for n, _ in providers if n not in ADDRESSES]
assert not missing, f"No address for BHA provider(s): {missing}"

feats, probs = [], []
for bha_name, area in providers:
    name, addr, city, z, ph, asrc, note = ADDRESSES[bha_name]
    f, p = geocoded_feature(dict(name=name, address=addr, city=city, zip=z, phone=ph,
                                 services=SERVICES, verified=VERIFIED),
                            CAT, f"{SRC}; address: {asrc}", URL)
    if p:
        probs.append(p); continue
    f["properties"].update({k: v for k, v in dict(
        area_served=re.sub(r"^the ", "", area), bha_name=bha_name if note else None, corrections_note=note).items() if v})
    w = WEB.get(bha_name)
    if w:
        f["properties"].update(website=w[0], program_info=w[1])
    f["properties"]["site_type"] = "IPS provider (BHA list)"
    feats.append(f)
    for key, site, addr2, city2, z2, ph2, page in LOCS:
        if key != bha_name:
            continue
        g, p = geocoded_feature(dict(name=f"{name.replace(' - IPS', '')} - {site}", address=addr2, city=city2, zip=z2,
                                     phone=ph2, website=page),
                                CAT, f"{name.replace(' - IPS', '')} locations page (agency's own site)", page)
        if p:
            probs.append(p); continue
        g["properties"].update(site_type="Other location of an IPS agency (ask about IPS)", area_served=re.sub(r"^the ", "", area),
                               program_info="Outpatient site of a BHA-listed IPS agency. The agency's site does not say IPS is offered here; ask staff to be referred to the IPS team.")
        feats.append(g)
write_layer("IPS_Agencies.geojson", feats, probs)

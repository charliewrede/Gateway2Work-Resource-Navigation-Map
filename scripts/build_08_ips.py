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
 "North Range Behavioral Health": ("North Range Behavioral Health - IPS", "1306 11th Avenue", "Greeley", "80631", "970-347-2120",
     "main office (Layer 23)", None),
 "Summit Stone Health Partners": ("SummitStone Health Partners - IPS", "1217 Riverside Avenue", "Fort Collins", "80524", "970-494-4200",
     "main office (Layer 23)",
     "BHA list spells it 'Summit Stone'; the agency's name is SummitStone Health Partners."),
}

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
    feats.append(f)
write_layer("IPS_Agencies.geojson", feats, probs)

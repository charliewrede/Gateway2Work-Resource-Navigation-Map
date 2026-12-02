"""
Layer 20 - Community-Based and Faith-Based Organizations
(Layer 25 moved to build_25_social_enterprises.py on 2026-12-02.)

PROVENANCE SUMMARY (write-up: Data/sources/20_Community_and_Faith_Based.md)
  L20 : NOT new research - a role-based selection of already-verified features
        from other layers (WAGEES partners, shelters) whose organizations are
        community- or faith-based. Categories are not mutually exclusive (per
        the TSRG framework), so the same organization can appear in two layers.
"""
import json, os
from common import DATA, geocoded_feature, write_layer

# ---------------------------------------------------------------- Layer 20
PICK = {  # organization name -> (type, from layer file)
 "Loaves & Fishes Ministries": ("Faith-based", "Reentry_and_Transitional_Services.geojson"),
 "Cooperating Ministry of Logan County": ("Faith-based", "Reentry_and_Transitional_Services.geojson"),
 "Manna Soup Kitchen": ("Community-based (meals, reentry)", "Reentry_and_Transitional_Services.geojson"),
 "Servicios de La Raza": ("Community-based (Latino services)", "Reentry_and_Transitional_Services.geojson"),
 "The Pinon Project": ("Community-based (family resource center)", "Reentry_and_Transitional_Services.geojson"),
 "Hazelbrook Community Center": ("Community-based", "Reentry_and_Transitional_Services.geojson"),
 "Life-Line Colorado": ("Community-based (peer mentoring)", "Reentry_and_Transitional_Services.geojson"),
 "The Empowerment Program (women only)": ("Community-based (women)", "Reentry_and_Transitional_Services.geojson"),
 "Denver Rescue Mission (headquarters)": ("Faith-based", "Homelessness_and_Housing_Services.geojson"),
 "Springs Rescue Mission": ("Faith-based", "Homelessness_and_Housing_Services.geojson"),
 "Fort Collins Rescue Mission": ("Faith-based", "Homelessness_and_Housing_Services.geojson"),
 "Catholic Charities of Denver (shelter services, HQ)": ("Faith-based", "Homelessness_and_Housing_Services.geojson"),
 "Pueblo Rescue Mission": ("Faith-based", "Homelessness_and_Housing_Services.geojson"),
}
out = []
for fname in sorted({v[1] for v in PICK.values()}):
    for f in json.load(open(os.path.join(DATA, fname)))["features"]:
        n = f["properties"]["name"]
        if n in PICK:
            g = json.loads(json.dumps(f))
            g["properties"]["category"] = "Community-Based and Faith-Based Organizations"
            g["properties"]["org_type"] = PICK[n][0]
            g["properties"]["also_in_layer"] = fname.replace(".geojson", "").replace("_", " ")
            out.append(g)
missing = sorted(set(PICK) - {f["properties"]["name"] for f in out})
write_layer("Community_and_Faith_Based_Organizations.geojson", out, [f"not found in source layer: {m}" for m in missing])

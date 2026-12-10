# Layer 3 — Competitors / Workforce Development Providers

**Output:** `Data/Workforce_Development_Training_Providers.geojson` (95 provider locations) · **Build scripts:** `scripts/extract_etpl_colorado.py`, `scripts/build_03_etpl.py` · **Built:** 2026-11-13

## 1. Is there a statewide dataset?
**Yes:** Colorado's **WIOA Eligible Training Provider List (ETPL)**. These are the training providers approved to receive WIOA Individual Training Account funds through workforce centers. The CWDC's ETPL platform is on a blocked colorado.gov host, but the U.S. Department of Labor publishes every state's ETPL in one national file:
- **TrainingProviderResults.gov program file**: https://www.trainingproviderresults.gov/data/DownloadPrograms.xlsx (36 MB; programs on state lists **as of June 30, 2024**; form ETA-9171 data; dictionary in `Data/raw/etpl_data_dictionary.pdf`).
- `scripts/extract_etpl_colorado.py` streams the 77,086-row file using only built-in Python and keeps rows where **reportingstate = CO and provider state = CO**. Result: 1,625 programs → `Data/raw/etpl_CO.csv`.
- DOL lists Colorado among "states with known data quality concerns" for this file, which is consistent with the problems below.

## 2. Processing
- Programs grouped into **one point per provider + street address**, with `program_count`, top-3 fields of study (`main_fields`, from CIP titles), `entity_type`, and whether any program is an apprenticeship.
- **Address cleanup:** removed placeholder tokens "N/a" and "Null"; fixed the file's typos ("Drrive", "Suiter", "Av"); removed stray tokens such as "100college" and "Box 35".
- **Out-of-state rows wrongly marked CO were left off.** Heavy Equipment College of Oklahoma, Penn Foster (Scranton PA), SnapIT (Overland Park KS), Mountain States Line Constructors (West Jordan UT), University of West Florida, and San Juan College (Farmington NM) are online or out-of-state providers, so the Colorado bounding-box check rejected them.
- **Not placed (no geocodable address):** Morgan CC (Hwy 34, Wray), Colorado Firecamp (County Road 240), US Truck Driving School Fountain (Wigwam Rd), CU Boulder ("43 UCB" campus mail code), Sage Truck Driving Schools Grand Junction, UCH Memorial Hospital EMS. The colleges among these are in Layer 16.

## 3. Coordinates
Census geocoder (93) and OpenStreetMap (2–3). The file's own lat/long are rounded to 2 decimals (~1 km) and weren't used.

## 3b. Spot check and data cleaning (2026-12-09)
- **Websites cleaned:**
  - The ETPL "program URL" field held junk ("NULL", "Network+", "Galvanize Website", "Paramedic to Nursing") or deep links to one program page. `website` is now the provider's **homepage**, and any program link is kept in `program_url`.
  - Retired colorado.gov/pacific links were dropped.
  - Public colleges and universities with no usable link got their website from the federal IPEDS directory (`website_source` = "IPEDS directory 2024").
  - **Website search (2026-12-09):** each provider still without a website was searched individually. A site was accepted only if it loaded and named the provider (`website_source` = "Found by web search 2026-12-09 (site checked)"). 14 were found:
    - 160 Driving Academy, Blackfox Training Institute, Colorado Center for Nursing Excellence, Colorado Institute of Massage Therapy, Galvanize (Boulder), Housed Working & Healthy (teamhwh.org), Mountain BOCES, Seven Cedars, True Safety Services
    - **Behavioral Health Training:** Denver Health's counselor training center at 1155 Cherokee St
    - **Diagnostic Medical Sonography Program of Denver:** now UCHealth University of Colorado Hospital's program
    - **Phoenix Strategies:** a map listing shows its Englewood office closed, so it's flagged "call first"
    - **United Training Academy (2):** unitedtraining.com now redirects to New Horizons; the Colorado locations are unconfirmed
  - **No website found (10):**
    - Assist To Succeed – Pueblo (the BBB lists a different address, 332 S Orchard Springs Dr)
    - Career Coders LLC
    - Colorado Trucking College LLC
    - Cuttin Up Beauty Academy
    - Foundation Billing and Medical Coding LLC
    - National School of Dental Assisting – Broomfield (listings also call it "Colorado School of Dental Assisting", at another Broomfield address)
    - Next Step (nextstep.com is now an unrelated AI course platform)
    - NuAge Para-Medical Esthetics & Laser College
    - TechNation careers (a refugee and immigrant tech apprenticeship nonprofit; no site found)
    - Western Slope Plumbers & Pipefitters Joint Apprenticeship (UA Local 145, 3168 Pipe Ct, 970-245-2012 per directories; no official site)
- **Current names** (original kept in `etpl_name`): Western Colorado Community College → **CMU Tech**; Trinidad State Junior College → **Trinidad State College**; Otero Junior College → **Otero College**. The two Colorado Northwestern CC entries are now labeled **Rangely** and **Craig**.
- **Removed:** Galvanize Inc. – Denver Platte. Galvanize closed its remaining Denver location in August 2023 (BusinessDen).
- **Flagged "status unconfirmed"** (map listings show these closed, but no official confirmation was found): Galvanize Boulder, General Assembly Denver, Flatiron School Denver (2 entries).
- **Context notes added:** Embry-Riddle is on Schriever Space Force Base (base access required); CSU Global is an online university mapped at its administrative address.
- **Why spot checking matters here:** DOL lists Colorado among states with known data-quality concerns for this file, and it is as of June 2024.
- **Manual checks recommended:**
  1. **CDHE's closed-schools list** (https://cdhe.colorado.gov/sites/highered/files/10.10.2024%20School%20Closures.pdf) blocks automated tools. Open it and compare it with the private schools on this layer.
  2. **The current Colorado ETPL** (CWDC, colorado.gov) is newer than the June 2024 federal file. A copy of it would let the layer be refreshed.

## 4. Scope note (important for "Competitors")
The ETPL covers **training** providers. The PDF also means nonprofit **employment, coaching and placement** providers, which aren't on the ETPL. Those are in:
- Layer 10 (Reentry: CEO, Second Chance Center, WAGEES partners).
- Layer 25 (Social enterprises).
- Layer 8 (IPS).

Placement-focused nonprofits are now in **Layer 26 (Nonprofit Workforce Development Programs)**, added 2026-12-09: CrossPurpose, CWEE, Mi Casa, Work Options and others. Goodwill and Bayaud are in Layer 25.

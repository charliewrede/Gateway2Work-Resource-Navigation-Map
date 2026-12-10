# Layer 26 — Nonprofit Workforce Development Programs (added 2026-12-09)

**Output:** `Data/Nonprofit_Workforce_Development_Programs.geojson` (23 locations, 18 organizations) · **Build script:** `scripts/build_26_nonprofit_workforce.py` · **Built:** 2026-12-09

## 1. Purpose and scope
This layer was added at the project's request. It isn't part of TSRG's 25-category framework. It maps **nonprofits whose main work is job training, career coaching or job placement** for adults and young adults facing barriers. CrossPurpose is the model: a free, months-long career program for people in poverty. Layer 3 lists providers approved for workforce funding (WIOA); most of these nonprofits are not on that list.

**Not repeated here**, because they are already on other layers:
- **Layer 25:** Goodwill, Bayaud, Women's Bean Project, Mile High WorkShop and CEO.
- **Layer 10:** WAGEES partners, including Second Chance Center.
- **Layer 3:** Spring Institute and The Master's Apprentice.

## 2. How organizations were found and checked
- **Finding them:** web searches (news coverage, ColoradoGives, the Second Chance Business Coalition and the Denver Public Library's job guide).
- **Checking them:** each organization's **own website** was read on 2026-12-09. Address, phone, programs, eligibility, cost and how to apply come from the page in each point's `source_url`, quoted or closely paraphrased. Nothing came from third-party directories.
- **Every feature has** `verified` = "Address and program details from the organization's own website, read 2026-12-09".

## 3. Included
| Type | Organizations (locations) |
|---|---|
| Career training and coaching | **CrossPurpose** (Denver, Englewood, Arvada, Aurora), **CWEE** (Denver), **Mi Casa Resource Center** (Career Pathways), **Work Options** (culinary training), **Lower the Barrier Colorado** (flagger and forklift certifications), **ActivateWork / Per Scholas** (tech training), **Thrive** (online job-search coaching), **Jewish Family Service** (employment services, including disability employment), **GRID Alternatives** (solar installation training) |
| Refugee employment | **IRC in Denver**, **Lutheran Family Services Rocky Mountains**, **African Community Center of Denver** |
| Veterans | **Mt. Carmel Veterans Service Center** (Colorado Springs) |
| Paid young-adult corps ("earn and learn") | **Mile High Youth Corps** (Denver, Colorado Springs), **Rocky Mountain Youth Corps** (Steamboat Springs), **Southwest Conservation Corps** (Durango, Salida), **Western Colorado Conservation Corps** (Grand Junction), **Groundwork Colorado GRIT** (Denver) |

**Popup fields:** programs, services, who is eligible, cost (free, paid or stipend), how to apply, who it serves, phone and website.

**Notes:**
- **Thrive's** program is online; the mapped address is its mailing address, and the popup says so.
- **Lutheran Family Services** is mapped at its Denver main office; its other offices are named in the popup.
- **Lower the Barrier's** classes are paid ($100–$200). The popup gives the prices.

## 4. Checked but not included (needs a person to confirm)
| Organization | Why not included | What to do |
|---|---|---|
| **CommunityWorks** (formerly DenverWorks; same IRS number). Reported offices in Denver, Aurora, Colorado Springs (1652 S Circle Dr) and Pueblo. | Its website (commwrks.org) now shows unrelated spam, so nothing could be confirmed. | Call or check ColoradoGives to confirm it still operates and get current addresses |
| **Fenix Workforce Foundation** | fenixworkforce.org returns "page not found" | Confirm it still exists |
| **Urban League of Metropolitan Denver** (workforce program) | No official website found; directories give two different addresses | Call or find its current site |
| **Careers in Construction Colorado** | A high-school construction program, not an adult workforce center | Could go in a youth or education layer if wanted |
| **Year Up** | No Colorado location on yearup.org | None |
| **Groundwork Colorado** phone number | Not on the pages read | Add from its contact page |

## 5. Coordinates
All 23 locations matched the Census geocoder at the exact address.

## 6. Updating
The organizations and their details are listed in `ORGS` in the build script, with the page each came from. Re-check each organization's website yearly, especially program costs, stipends and dates, which change often. Then run `python3 scripts/run_all.py`.

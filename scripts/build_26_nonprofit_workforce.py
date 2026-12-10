"""
Layer 26 - Nonprofit Workforce Development Programs (added 2026-12-09)

PROVENANCE SUMMARY (full write-up: Data/sources/26_Nonprofit_Workforce.md)
  Nonprofits whose main work is job training, career coaching or placement for adults or young
  adults facing barriers (like CrossPurpose). Found through web searches (news, ColoradoGives,
  Second Chance Business Coalition, Denver Public Library job guide), then each organization's
  OWN website was read on 2026-12-09: address, phone, programs, eligibility, cost and how to
  apply below come from the page named in `source_url` (quoted or closely paraphrased).
  Not repeated here (already on other layers): Goodwill, Bayaud, Women's Bean Project, Mile High
  WorkShop, CEO (Layer 25); WAGEES partners incl. Second Chance Center (Layer 10); Spring
  Institute, The Master's Apprentice (Layer 3).
  Coords : U.S. Census geocoder (OpenStreetMap fallback).
"""
from common import geocoded_feature, write_layer

CAT = "Nonprofit Workforce Development Programs"
VERIFIED = "Address and program details from the organization's own website, read 2026-12-09"

# name, address, city, zip, phone, website, source_url (page the details come from),
# dict(program, services, eligibility, cost, how_to_apply, population, status_note)
ORGS = [
 # ---- CrossPurpose: four locations listed on its site ----
 *[(f"CrossPurpose - {loc}", a, c, z, "720-724-9544", "https://www.crosspurpose.org/", "https://crosspurpose.org/apply/",
    dict(program="Launch (6-8 week online program with one-to-one coaching); Leader (6-month in-person career and community development program); Legacy (multi-year career advancement for Leader graduates)",
         services="Job training and certifications in healthcare, trades, transportation, culinary, sales and office administration; coaching; career-level job connections; optional counseling and recovery support",
         eligibility="Unemployed or underemployed adults; no work experience needed, but must be willing and able to work after training",
         cost="Free", how_to_apply="Apply online at crosspurpose.org/apply; Admissions will contact you. Leader classes start on set dates through the year.",
         population="Adults facing poverty and unemployment"))
   for loc, a, c, z in [("Denver", "3050 Richard Allen Ct.", "Denver", "80205"),
                        ("South Metro", "3855 S Broadway", "Englewood", "80113"),
                        ("North Metro", "8330 W 80th Ave, Suite 9", "Arvada", "80005"),
                        ("Aurora", "1671 Altura Blvd", "Aurora", "80011")]],
 ("Center for Work Education and Employment (CWEE)", "1175 Osage St., Suite 300", "Denver", "80204", "303-892-8444",
  "https://www.cwee.org/", "https://www.cwee.org/career-seekers/career-preparation/",
  dict(program="Foundational, Wellness, and Employment & Education programs",
       services="Career-readiness training, digital skills, resumes, mock interviews, job search support, job shadows and internships with 150+ employer partners; help with housing stability, childcare and transportation; trauma-informed wellness support",
       eligibility="Low-income, career-seeking parents", population="Low-income parents")),
 ("Mi Casa Resource Center - Career Pathways", "345 S Grove St", "Denver", "80219", "303-573-1302",
  "https://micasaresourcecenter.org/", "https://micasaresourcecenter.org/careerpathways/",
  dict(program="Career Pathways: Banking Essentials, Healthcare Administration, Human Resources (7-12 weeks each); Google Career Certificates (3-6 months); HVAC Training (6 weeks); High School Diploma",
       services="Career readiness, industry-specific training, one-on-one career coaching",
       eligibility="Banking and Healthcare: high school diploma or GED. HVAC: Social Security Number or work authorization. Google certificates: no experience needed.",
       cost="Banking, Healthcare and Google certificates $75; HVAC free with up to $1,350 stipend",
       how_to_apply="Fill out the interest form on the website or call admissions at 303-539-5698; staff call back within 2-3 business days")),
 ("Work Options - Culinary Job Training", "1895 Quebec St", "Denver", "80220", "720-668-0532",
  "https://www.workoptions.org/", "https://workoptions.org/job-training/",
  dict(program="Culinary Job Training (4-6 weeks), then a paid apprenticeship for selected graduates",
       services="Culinary skills (knife skills, food safety, kitchen math), case management, life skills, job readiness and job search",
       eligibility="People from historically excluded backgrounds facing barriers to work", cost="Free",
       how_to_apply="Attend an information session Thursdays at 10:00 a.m. at 1895 Quebec St (Mosaic Community Campus), then apply in person or online")),
 ("Lower the Barrier Colorado (LOVE Center training site)", "12005 E. 45th Ave.", "Denver", "80239", "720-939-2811",
  "https://lowerthebarrierco.org/", "https://lowerthebarrierco.org/list",
  dict(program="CDOT Flagger certification (4 hours); Forklift Operator certification; Workforce Ready Intensive",
       services="Short certification classes and individualized employment preparation; transitional housing and advocacy",
       eligibility="People returning from incarceration, low-income residents, youth and others facing barriers",
       cost="Paid classes: Flagger $100, Forklift $150, Workforce Ready Intensive $200, Forklift + Flagger $200",
       how_to_apply="Register through the class calendar on the website")),
 ("ActivateWork / Per Scholas Denver (tech training)", "1777 S Harrison St, Suite 350", "Denver", "80210", "303-861-0255",
  "https://www.activatework.org/", "https://www.activatework.org/learn/tuition-free-tech-training/",
  dict(program="Full-time tech training (IT Support, Cybersecurity, Data Analytics, Business Intelligence), 12-17 weeks, with Per Scholas",
       services="Industry certifications (e.g. CompTIA A+ or Security+), one-on-one career coaching, job search and interview help, free upskilling for life",
       eligibility="18+, high school diploma or GED (or working toward one), authorized to work in the U.S., live within commuting distance of Denver; Per Scholas also has income requirements",
       cost="Tuition-free (no stipend)", how_to_apply="Start with the eligibility form at perscholas.org/eligibility; admission is competitive")),
 ("Thrive (Transformation at Work)", "3435 S. Inca St., Suite C", "Englewood", "80110", "720-764-2226",
  "https://www.thrivecolorado.org/", "https://thrivecolorado.org/jobseekers/",
  dict(program="THRIVE Program: 5-week live online job-search coaching (join anytime)",
       services="Job search strategies, resumes, interviewing; alumni community; financial incentives at milestones",
       eligibility="Unemployed job seekers, including people with criminal histories, housing instability or single parenthood; serves Denver, Broomfield, Boulder, Aurora and Jefferson County",
       cost="Free", how_to_apply="Apply online at thrivecolorado.org",
       status_note="Program is online; the address is Thrive's mailing address")),
 ("Jewish Family Service of Colorado - Employment Services", "3201 South Tamarac Dr.", "Denver", "80231", "303-597-5000",
  "https://www.jewishfamilyservice.org/", "https://www.jewishfamilyservice.org/employment/for-job-seekers",
  dict(program="Disability Employment Services; Disability Benefits Counseling; Computer Basics; Job Success in the US; support for laid-off nonprofit professionals",
       services="Job placement, on-the-job training and work experience for people with intellectual and developmental disabilities; benefits counseling for SSI/SSDI recipients who want to work; workshops and coaching",
       how_to_apply="Call 303-597-5000 or email through the website")),
 ("GRID Alternatives Colorado - Solar Installation Training", "4845 Oakland Street", "Denver", "80239", "303-968-1326",
  "https://gridalternatives.org/", "https://gridalternatives.org/workforce-development/",
  dict(program="Installation Basics Training (IBT): 5-week, 160-hour hands-on solar installation program (training line 303-481-4381)",
       services="Solar installation skills with OSHA 10, First Aid and CPR certifications, for entry- to mid-level solar construction jobs")),
 ("International Rescue Committee (IRC) in Denver - Employment Services", "1873 S. Bellaire St., 5th Floor", "Denver", "80222", "720-328-6655",
  "https://www.rescue.org/united-states/denver-co", "https://www.rescue.org/united-states/denver-co",
  dict(program="Employment and job readiness services; Financial Capability program",
       services="Help preparing for Colorado's job market and finding work, from entry-level to advanced placements",
       eligibility="Refugees, asylees, survivors of trafficking and torture, and immigrants seeking citizenship", population="Refugees and immigrants")),
 ("Lutheran Family Services Rocky Mountains - Refugee & Asylee Services", "1035 Osage Street, Suite 700", "Denver", "80204", "303-922-3433",
  "https://www.lfsrm.org/", "https://www.lfsrm.org/Refugee-Asylee",
  dict(program="Refugee & Asylee resettlement services, including employment",
       services="Employment help as part of resettlement (with housing, English and cultural orientation)",
       eligibility="Refugees, asylees, trafficking survivors, Special Immigrant Visa holders and humanitarian parolees", population="Refugees and immigrants",
       status_note="Main office; LFSRM also has offices in Colorado Springs, Greeley/Evans and Fort Collins")),
 ("African Community Center of Denver - Employment Services", "925 South Niagara Street, Suite 200", "Denver", "80224", "303-399-4500",
  "https://www.acc-den.org/", "https://www.acc-den.org/employment-services",
  dict(program="Employment Services: employment specialists, job developers, Cultural Orientation and Job Club",
       services="Matches refugees' skills with jobs and works with employers",
       eligibility="Refugee community members, for 5 years after arrival", population="Refugees")),
 ("Mt. Carmel Veterans Service Center - Transition & Employment", "530 Communication Cir.", "Colorado Springs", "80905", "719-772-7000",
  "https://www.veteranscenter.org/", "https://www.veteranscenter.org/transition-and-employment/",
  dict(program="Peer Navigator-Veterans Integration Program; Veterans Service to Career Program; Military Community Career Development Program (incl. DoD SkillBridge); MilSpouse Career Program",
       services="Career coaching, civilian and federal resumes, mock interviews, networking, workshops, quarterly job fairs",
       eligibility="Transitioning service members (1 year before to 2 years after separation), veterans of any era, military spouses, and children of military families ages 18-26",
       cost="Free", how_to_apply="Request services on the website or call 719-772-7000 (Mon-Fri, 8am-5pm)", population="Veterans and military families")),
 # ---- Paid young-adult corps ("earn and learn") ----
 ("Mile High Youth Corps - Headquarters", "1801 Federal Blvd.", "Denver", "80204", "303-433-1206",
  "https://www.milehighyouthcorps.org/", "https://www.milehighyouthcorps.org/about-mhyc/get-in-touch/",
  dict(program="Land Conservation crews (sawyer, hand, fire); YouthBuild Construction (earn a GED while building); Energy & Water crews",
       services="Paid AmeriCorps crew work with certifications (wildland fire Red Card, chainsaw, pesticide application, trail training)",
       eligibility="Young adults ages 18-24; no experience required", cost="Paid: biweekly stipend plus AmeriCorps Education Award; 2-12 month terms",
       how_to_apply="Apply at milehighyouthcorps.org/apply-now", population="Young adults 18-24")),
 ("Mile High Youth Corps - Southern Front Range Office", "417 E. Vermijo Avenue", "Colorado Springs", "80903", "719-630-7421",
  "https://www.milehighyouthcorps.org/", "https://www.milehighyouthcorps.org/about-mhyc/get-in-touch/",
  dict(program="Land Conservation crews and other AmeriCorps career pathways",
       services="Paid AmeriCorps crew work with job certifications",
       eligibility="Young adults ages 18-24; no experience required", cost="Paid: biweekly stipend plus AmeriCorps Education Award",
       how_to_apply="Apply at milehighyouthcorps.org/apply-now", population="Young adults 18-24")),
 ("Rocky Mountain Youth Corps - Conservation Corps 18+", "991 Captain Jack Drive", "Steamboat Springs", "80487", "970-879-2135",
  "https://www.rockymountainyouthcorps.org/", "https://www.rockymountainyouthcorps.org/conservation-corps-18",
  dict(program="Conservation Corps 18+: conservation, chainsaw and hybrid crews (summer and fall seasons)",
       services="Paid crew work in trail building, fencing, invasive species and chainsaw work; sawyer and CPR/First Aid certifications",
       eligibility="Ages 18+; little or no experience is fine", cost="Paid: weekly stipend plus AmeriCorps Education Award",
       how_to_apply="Apply through rockymountainyouthcorps.org/cc-applications", population="Young adults 18+")),
 ("Southwest Conservation Corps - Four Corners Office", "701 Camino del Rio, Suite 101", "Durango", "81301", "970-259-8607",
  "https://sccorps.org/", "https://sccorps.org/crew-positions",
  dict(program="Adult Conservation Crews (ages 18-25); Youth Conservation Crews (high school, $14.42/hour); individual placements",
       services="Paid conservation crew work on public lands", eligibility="Adult crews ages 18-25; youth crews ages 14-18 in the Four Corners region",
       how_to_apply="Apply through the crew positions page at sccorps.org", population="Young adults and youth")),
 ("Southwest Conservation Corps - Los Valles Office", "701 E. Hwy 50", "Salida", "81201", "970-259-8607",
  "https://sccorps.org/", "https://sccorps.org/crew-positions",
  dict(program="Adult Conservation Crews (ages 18-25); Youth Conservation Crews (high school)",
       services="Paid conservation crew work on public lands",
       eligibility="Adult crews ages 18-25; youth crews ages 14-18 in Park, Chaffee, Saguache, Mineral, Rio Grande, Alamosa, Costilla and Conejos counties",
       how_to_apply="Apply through the crew positions page at sccorps.org", population="Young adults and youth")),
 ("Western Colorado Conservation Corps (Mesa County Partners)", "2818 1/2 North Ave.", "Grand Junction", "81501", "970-241-1027",
  "https://www.wcccpartners.org/", "https://www.wcccpartners.org/join-wccc",
  dict(program="AmeriCorps conservation crews; paid BLM and Forest Service internships",
       services="Paid crew work on public lands in Mesa, Delta, Montrose and Gunnison counties",
       eligibility="Young adults ages 16-30, or veterans up to age 35", cost="Paid: weekly stipend plus AmeriCorps Education Award",
       how_to_apply="See positions at wcccpartners.org/positions-available", population="Young adults 16-30 and veterans")),
 ("Groundwork Colorado (Groundwork Denver) - GRIT Program", "3280 N. Downing Street, Unit E", "Denver", "80205", "303-455-5600",   # phone: groundworkcolorado.org/contact (2026-12-10)
  "https://groundworkcolorado.org/", "https://groundworkcolorado.org/programs/youth/",
  dict(program="GRIT: 2-month environmental career program (spring and fall cohorts); Green Teams for teens",
       services="Environmental career exploration, tree and rain-garden training, water conservation, certifications and a year of job support",
       eligibility="Ideal for ages 18-29 (Green Teams ages 14-17)", how_to_apply="See current youth job openings at groundworkcolorado.org",
       population="Young adults 18-29")),
]

feats, probs = [], []
for name, a, city, z, phone, web, src_url, extra in ORGS:
    f, p = geocoded_feature(dict(name=name, address=a, city=city, zip=z, phone=phone, website=web,
                                 services=extra.get("services"), verified=VERIFIED),
                            CAT, "Organization's own website", src_url)
    if p:
        probs.append(p); continue
    f["properties"].update({k: v for k, v in dict(
        program=extra.get("program"), eligibility=extra.get("eligibility"), program_cost=extra.get("cost"),
        how_to_apply=extra.get("how_to_apply"), population_served=extra.get("population"),
        status_note=extra.get("status_note"), org_type="Nonprofit").items() if v})
    feats.append(f)
write_layer("Nonprofit_Workforce_Development_Programs.geojson", feats, probs)

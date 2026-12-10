# Source links, layer by layer

Every source and link behind the map points, in framework order (layers 1-25, plus project-added layer 26).
Generated from the GeoJSON by `scripts/make_source_links.py`; do not edit by hand.
For how each source was found, checked and corrected, open the layer's write-up.
**Totals:** 1440 points, 234 distinct source/link pairs across 23 built layers.


## 1. Recovery-Friendly Employers
Write-up: [sources/01_Recovery_Friendly_Employers.md](sources/01_Recovery_Friendly_Employers.md)

`Recovery_Friendly_Employers.geojson` - 151 points, 1 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | Colorado Recovery Friendly Workplace Initiative - participating companies list | [https://corecoveryfriendlyworkplace.org/participating-colorado-companies/](https://corecoveryfriendlyworkplace.org/participating-colorado-companies/) | 151 | (all points in this group) |

## 2. Workforce Centers
Write-up: [sources/02_Workforce_Centers.md](sources/02_Workforce_Centers.md)

`Workforce_Centers.geojson` - 44 points, 1 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | Colorado Department of Labor and Employment (CDLE), Workforce Centers contact list | [https://cdle.colorado.gov/jobs-training/workforce-centers](https://cdle.colorado.gov/jobs-training/workforce-centers) | 44 | (all points in this group) |

## 3. Workforce Development Training Providers
Write-up: [sources/03_Workforce_Development_Providers.md](sources/03_Workforce_Development_Providers.md)

`Workforce_Development_Training_Providers.geojson` - 95 points, 1 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | U.S. DOL TrainingProviderResults.gov - Colorado Eligible Training Provider List (as of 2024-06-30) | [https://www.trainingproviderresults.gov/data/DownloadPrograms.xlsx](https://www.trainingproviderresults.gov/data/DownloadPrograms.xlsx) | 95 | (all points in this group) |

## 4. Substance Use and Mental Health Treatment
Write-up: [sources/04_Treatment_and_Mental_Health.md](sources/04_Treatment_and_Mental_Health.md)

`Substance_Use_and_Mental_Health_Treatment.geojson` - 350 points, 1 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | SAMHSA FindTreatment.gov (official export API) | [https://findtreatment.gov/locator/exportsAsJson/v2?sAddr=%2239.7392,-104.9903%22&limitType=0&limitValue=24&pageSize=2000&page=1&sort=0](https://findtreatment.gov/locator/exportsAsJson/v2?sAddr=%2239.7392,-104.9903%22&limitType=0&limitValue=24&pageSize=2000&page=1&sort=0) | 350 | (all points in this group) |

## 5. Community Corrections
Write-up: [sources/05_Community_Corrections.md](sources/05_Community_Corrections.md)

`Community_Corrections.geojson` - 25 points, 1 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | Colorado Division of Criminal Justice, Office of Community Corrections - Community Corrections Boards, Program & Specialized Programs | [https://dcj.colorado.gov/dcj-offices/occ/corrections-boards-programs](https://dcj.colorado.gov/dcj-offices/occ/corrections-boards-programs) | 25 | (all points in this group) |

## 6. Jails
Write-up: [sources/06_Jails.md](sources/06_Jails.md)

`Jails.geojson` - 54 points, 4 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | HIFLD Prison Boundaries (Prison_Points, FEMA; item updated 2022-10-28); operating status checked against DCJ jail-data county list | [https://services.arcgis.com/XG15cJAlne2vxtgt/ArcGIS/rest/services/Prison_Points/FeatureServer/0](https://services.arcgis.com/XG15cJAlne2vxtgt/ArcGIS/rest/services/Prison_Points/FeatureServer/0) | 51 | (all points in this group) |
| 2 | Bent County Sheriff's Office official site (contact page); DCJ 2020 report Appendix C lists Bent as reporting jail | [https://bentsheriff.gov/contact-us/](https://bentsheriff.gov/contact-us/) | 1 | Bent County Jail (Sheriff's Office) |
| 3 | Jackson County official site, Sheriff - Jail page; DCJ 2020 report Appendix C lists Jackson as reporting jail | [https://jacksoncounty.colorado.gov/sheriff-jail](https://jacksoncounty.colorado.gov/sheriff-jail) | 1 | Jackson County Jail (Sheriff's Office) |
| 4 | Pagosa Springs SUN, 'Archuleta County jail now operating' (2020-11-25); address from county jail-site resolution (Pagosa SUN) | [https://www.pagosasun.com/stories/archuleta-county-jail-now-operating,14769](https://www.pagosasun.com/stories/archuleta-county-jail-now-operating,14769) | 1 | Archuleta County Detention Center |

## 7. Prisons
Write-up: [sources/07_Prisons.md](sources/07_Prisons.md)

`Prisons.geojson` - 28 points, 4 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | HIFLD Prison Boundaries (Prison_Points, FEMA; item updated 2022-10-28); name/address checked against CDOC Facility Address List (Mar 2025) | [https://services.arcgis.com/XG15cJAlne2vxtgt/ArcGIS/rest/services/Prison_Points/FeatureServer/0](https://services.arcgis.com/XG15cJAlne2vxtgt/ArcGIS/rest/services/Prison_Points/FeatureServer/0) | 18 | (all points in this group) |
| 2 | HIFLD Prison Boundaries (Prison_Points, FEMA; item updated 2022-10-28); name, phone and web page from BOP locations feed | [https://services.arcgis.com/XG15cJAlne2vxtgt/ArcGIS/rest/services/Prison_Points/FeatureServer/0](https://services.arcgis.com/XG15cJAlne2vxtgt/ArcGIS/rest/services/Prison_Points/FeatureServer/0) | 7 | (all points in this group) |
| 3 | HIFLD Prison Boundaries (Prison_Points, FEMA; item updated 2022-10-28); operator from CoreCivic facility page | [https://services.arcgis.com/XG15cJAlne2vxtgt/ArcGIS/rest/services/Prison_Points/FeatureServer/0](https://services.arcgis.com/XG15cJAlne2vxtgt/ArcGIS/rest/services/Prison_Points/FeatureServer/0) | 2 | Bent County Correctional Facility; Crowley County Correctional Facility |
| 4 | HIFLD Prison Boundaries (Prison_Points, FEMA; item updated 2022-10-28); current name from Wikipedia / Denver7 (2025) | [https://services.arcgis.com/XG15cJAlne2vxtgt/ArcGIS/rest/services/Prison_Points/FeatureServer/0](https://services.arcgis.com/XG15cJAlne2vxtgt/ArcGIS/rest/services/Prison_Points/FeatureServer/0) | 1 | The Beacon at Skyline Correctional Center |

## 8. IPS Agencies
Write-up: [sources/08_IPS.md](sources/08_IPS.md)

`IPS_Agencies.geojson` - 70 points, 30 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | AllHealth Network (AHN) locations page (agency's own site) | [https://www.allhealthnetwork.org/locations/](https://www.allhealthnetwork.org/locations/) | 8 | (all points in this group) |
| 2 | Crossroads' Turning Points locations page (agency's own site) | [https://www.crossroadstp.org/locations](https://www.crossroadstp.org/locations) | 8 | (all points in this group) |
| 3 | Jefferson Center for Mental Health locations page (agency's own site) | [https://www.jcmh.org/locations/](https://www.jcmh.org/locations/) | 7 | (all points in this group) |
| 4 | North Range Behavioral Health locations page (agency's own site) | [https://northrange.org/about-us/locations/](https://northrange.org/about-us/locations/) | 7 | (all points in this group) |
| 5 | Colorado Behavioral Health Administration (BHA), Individual Placement and Support page - Colorado IPS Providers; address: main office (Layer 23) | [https://bha.colorado.gov/behavioral-health/ips](https://bha.colorado.gov/behavioral-health/ips) | 5 | (all points in this group) |
| 6 | SummitStone Health Partners locations page (agency's own site) | [https://www.summitstone.org/all-locations/](https://www.summitstone.org/all-locations/) | 5 | (all points in this group) |
| 7 | Community Reach Center locations page (agency's own site) | [https://www.communityreachcenter.org/locations/](https://www.communityreachcenter.org/locations/) | 4 | (all points in this group) |
| 8 | Colorado Coalition for the Homeless locations page (agency's own site) | [https://www.coloradocoalition.org/healthlocations](https://www.coloradocoalition.org/healthlocations) | 3 | Colorado Coalition for the Homeless - 48th Avenue Health Center (inside Denver Rescue Mission); Colorado Coalition for the Homeless - Stout Street Health Center; Colorado Coalition for the Homeless - West End Health Center |
| 9 | Colorado Behavioral Health Administration (BHA), Individual Placement and Support page - Colorado IPS Providers; address: SAMHSA FindTreatment record | [https://bha.colorado.gov/behavioral-health/ips](https://bha.colorado.gov/behavioral-health/ips) | 2 | AllHealth Network (AHN) - IPS; Crossroads' Turning Points - IPS |
| 10 | Axis Health System locations page (agency's own site) | [https://www.axishealthsystem.org/locations/cortez/cortez-integrated-healthcare/](https://www.axishealthsystem.org/locations/cortez/cortez-integrated-healthcare/) | 1 | Axis Health System - Cortez Integrated Healthcare |
| 11 | Axis Health System locations page (agency's own site) | [https://www.axishealthsystem.org/locations/mental-health-delta/](https://www.axishealthsystem.org/locations/mental-health-delta/) | 1 | Axis Health System - Delta |
| 12 | Axis Health System locations page (agency's own site) | [https://www.axishealthsystem.org/locations/dove-creek/dove-creek-integrated-healthcare/](https://www.axishealthsystem.org/locations/dove-creek/dove-creek-integrated-healthcare/) | 1 | Axis Health System - Dove Creek Integrated Healthcare |
| 13 | Axis Health System locations page (agency's own site) | [https://www.axishealthsystem.org/locations/durango/durango-integrated/](https://www.axishealthsystem.org/locations/durango/durango-integrated/) | 1 | Axis Health System - Durango Integrated Healthcare |
| 14 | Axis Health System locations page (agency's own site) | [https://www.axishealthsystem.org/locations/mental-health-gunnison/](https://www.axishealthsystem.org/locations/mental-health-gunnison/) | 1 | Axis Health System - Gunnison |
| 15 | Axis Health System locations page (agency's own site) | [https://www.axishealthsystem.org/locations/montrose/behavioral-health/](https://www.axishealthsystem.org/locations/montrose/behavioral-health/) | 1 | Axis Health System - Montrose Behavioral Health |
| 16 | Axis Health System locations page (agency's own site) | [https://www.axishealthsystem.org/pagosa-springs-integrated-healthcare/](https://www.axishealthsystem.org/pagosa-springs-integrated-healthcare/) | 1 | Axis Health System - Pagosa Springs Integrated Healthcare |
| 17 | Centennial Mental Health Center locations page (agency's own site) | [https://www.centennialmhc.org/locations/akron/](https://www.centennialmhc.org/locations/akron/) | 1 | Centennial Mental Health Center - Akron |
| 18 | Centennial Mental Health Center locations page (agency's own site) | [https://www.centennialmhc.org/locations/burlington/](https://www.centennialmhc.org/locations/burlington/) | 1 | Centennial Mental Health Center - Burlington |
| 19 | Centennial Mental Health Center locations page (agency's own site) | [https://www.centennialmhc.org/locations/cheyenne-wells/](https://www.centennialmhc.org/locations/cheyenne-wells/) | 1 | Centennial Mental Health Center - Cheyenne Wells (by appointment) |
| 20 | Centennial Mental Health Center locations page (agency's own site) | [https://www.centennialmhc.org/locations/elizabeth/](https://www.centennialmhc.org/locations/elizabeth/) | 1 | Centennial Mental Health Center - Elizabeth |
| 21 | Centennial Mental Health Center locations page (agency's own site) | [https://www.centennialmhc.org/locations/fortmorgan/](https://www.centennialmhc.org/locations/fortmorgan/) | 1 | Centennial Mental Health Center - Fort Morgan |
| 22 | Centennial Mental Health Center locations page (agency's own site) | [https://www.centennialmhc.org/locations/holyoke/](https://www.centennialmhc.org/locations/holyoke/) | 1 | Centennial Mental Health Center - Holyoke |
| 23 | Centennial Mental Health Center locations page (agency's own site) | [https://www.centennialmhc.org/locations/julesburg/](https://www.centennialmhc.org/locations/julesburg/) | 1 | Centennial Mental Health Center - Julesburg |
| 24 | Centennial Mental Health Center locations page (agency's own site) | [https://www.centennialmhc.org/locations/limon/](https://www.centennialmhc.org/locations/limon/) | 1 | Centennial Mental Health Center - Limon |
| 25 | Centennial Mental Health Center locations page (agency's own site) | [https://www.centennialmhc.org/locations/wray/](https://www.centennialmhc.org/locations/wray/) | 1 | Centennial Mental Health Center - Wray |
| 26 | Centennial Mental Health Center locations page (agency's own site) | [https://www.centennialmhc.org/locations/yuma/](https://www.centennialmhc.org/locations/yuma/) | 1 | Centennial Mental Health Center - Yuma |
| 27 | Colorado Behavioral Health Administration (BHA), Individual Placement and Support page - Colorado IPS Providers; address: North Range locations page: IPS is offered at the Island Grove Center/H Street Building | [https://bha.colorado.gov/behavioral-health/ips](https://bha.colorado.gov/behavioral-health/ips) | 1 | North Range Behavioral Health - IPS |
| 28 | Colorado Behavioral Health Administration (BHA), Individual Placement and Support page - Colorado IPS Providers; address: SAMHSA FindTreatment record (BHG Longmont Treatment Center) | [https://bha.colorado.gov/behavioral-health/ips](https://bha.colorado.gov/behavioral-health/ips) | 1 | Behavioral Health Group (BHG) Longmont - IPS |
| 29 | Colorado Behavioral Health Administration (BHA), Individual Placement and Support page - Colorado IPS Providers; address: main office (Layer 23; centennialmhc.org) | [https://bha.colorado.gov/behavioral-health/ips](https://bha.colorado.gov/behavioral-health/ips) | 1 | Centennial Mental Health Center - IPS |
| 30 | Colorado Behavioral Health Administration (BHA), Individual Placement and Support page - Colorado IPS Providers; address: organization headquarters (GuideStar profile) | [https://bha.colorado.gov/behavioral-health/ips](https://bha.colorado.gov/behavioral-health/ips) | 1 | Colorado Coalition for the Homeless - IPS |

## 9. DVR Offices
Write-up: [sources/09_DVR.md](sources/09_DVR.md)

`DVR_Offices.geojson` - 27 points, 1 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | Colorado Division of Vocational Rehabilitation (DVR), Contact Us page - Field Office Locations | [https://dvr.colorado.gov/contact-us](https://dvr.colorado.gov/contact-us) | 27 | (all points in this group) |

## 10. Reentry and Transitional Services
Write-up: [sources/10_Reentry.md](sources/10_Reentry.md)

`Reentry_and_Transitional_Services.geojson` - 17 points, 17 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://www.coopminlc.com/](https://www.coopminlc.com/) | 1 | Cooperating Ministry of Logan County |
| 2 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/elk-meadow-enduring-connections/](https://wageesco.org/community-partners/elk-meadow-enduring-connections/) | 1 | Elk Meadow Enduring Connections |
| 3 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/hazelbrook/](https://wageesco.org/community-partners/hazelbrook/) | 1 | Hazelbrook Community Center |
| 4 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/homeward-alliance/](https://wageesco.org/community-partners/homeward-alliance/) | 1 | Homeward Alliance |
| 5 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/life-line-colorado/](https://wageesco.org/community-partners/life-line-colorado/) | 1 | Life-Line Colorado |
| 6 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/loaves-and-fishes/](https://wageesco.org/community-partners/loaves-and-fishes/) | 1 | Loaves & Fishes Ministries |
| 7 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/manna/](https://wageesco.org/community-partners/manna/) | 1 | Manna Soup Kitchen |
| 8 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/second-chance-center/](https://wageesco.org/community-partners/second-chance-center/) | 1 | Second Chance Center |
| 9 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/servicios-de-la-raza/](https://wageesco.org/community-partners/servicios-de-la-raza/) | 1 | Servicios de La Raza |
| 10 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/tdlbc/](https://wageesco.org/community-partners/tdlbc/) | 1 | The Don't Look Back Center |
| 11 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/the-empowerment-program/](https://wageesco.org/community-partners/the-empowerment-program/) | 1 | The Empowerment Program (women only) |
| 12 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/freedom-institute-grand-junction/](https://wageesco.org/community-partners/freedom-institute-grand-junction/) | 1 | The Freedom Institute - Grand Junction (Western Slope WAGEES) |
| 13 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/freedom-institute-montrose/](https://wageesco.org/community-partners/freedom-institute-montrose/) | 1 | The Freedom Institute - Montrose (Western Slope WAGEES) |
| 14 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/the-pinon-project/](https://wageesco.org/community-partners/the-pinon-project/) | 1 | The Pinon Project |
| 15 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/the-reentry-initiative/](https://wageesco.org/community-partners/the-reentry-initiative/) | 1 | The Reentry Initiative |
| 16 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/the-rock-found/](https://wageesco.org/community-partners/the-rock-found/) | 1 | The Rock Found |
| 17 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/valley-wide](https://wageesco.org/valley-wide) | 1 | Valley-Wide Health Systems (WAGEES reentry) |

## 11. Probation and Parole Offices
Write-up: [sources/11_Probation_and_Parole.md](sources/11_Probation_and_Parole.md)

`Probation_and_Parole_Offices.geojson` - 86 points, 54 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | CDOC Division of Adult Parole, Parole Offices page | [https://cdoc.colorado.gov/parole-and-re-entry-services/general-information/parole-offices](https://cdoc.colorado.gov/parole-and-re-entry-services/general-information/parole-offices) | 18 | (all points in this group) |
| 2 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/adams-county/adams-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/adams-county/adams-county-probation) | 4 | (all points in this group) |
| 3 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/arapahoe-county/arapahoe-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/arapahoe-county/arapahoe-county-probation) | 4 | (all points in this group) |
| 4 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/larimer-county/larimer-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/larimer-county/larimer-county-probation) | 3 | Larimer County Probation; Larimer County Probation - Loveland Office; Larimer County Probation - Midpoint Office |
| 5 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/boulder-county/boulder-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/boulder-county/boulder-county-probation) | 2 | Boulder County Combined Court - Longmont (Probation); Boulder County Probation |
| 6 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/douglas-county/douglas-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/douglas-county/douglas-county-probation) | 2 | Douglas County Probation; Douglas County Probation - Lansing Office |
| 7 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/eagle-county/eagle-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/eagle-county/eagle-county-probation) | 2 | Eagle County - El Jebel Probation Office; Eagle County Probation |
| 8 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/weld-county/weld-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/weld-county/weld-county-probation) | 2 | Fort Lupton Probation Office; Weld County Probation |
| 9 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/garfield-county/garfield-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/garfield-county/garfield-county-probation) | 2 | Garfield County Probation; Rifle Probation Department |
| 10 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/rio-grande-county/rio-grande-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/rio-grande-county/rio-grande-county-probation) | 2 | Monte Vista Probation Office; Rio Grande County Probation |
| 11 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/park-county/park-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/park-county/park-county-probation) | 2 | Park County Probation; Park County Probation Office - Bailey |
| 12 | Colorado Judicial Branch, Denver Adult Probation location listing | [https://www.coloradojudicial.gov/location/denver-adult-probation](https://www.coloradojudicial.gov/location/denver-adult-probation) | 1 | Denver Adult Probation |
| 13 | Colorado Judicial Branch, La Junta Office - Otero County - Main Office location page | [https://www.coloradojudicial.gov/location/la-junta-office-otero-county-main-office](https://www.coloradojudicial.gov/location/la-junta-office-otero-county-main-office) | 1 | La Junta Probation Office - Otero County (Main Office) |
| 14 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/alamosa-county/alamosa-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/alamosa-county/alamosa-county-probation) | 1 | Alamosa County Probation |
| 15 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/location/archuleta-county-probation](https://www.coloradojudicial.gov/location/archuleta-county-probation) | 1 | Archuleta County Probation |
| 16 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/bent-county/bent-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/bent-county/bent-county-probation) | 1 | Bent County Probation |
| 17 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/chaffee-county/chaffee-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/chaffee-county/chaffee-county-probation) | 1 | Chaffee County Probation |
| 18 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/location/clear-creek-probation](https://www.coloradojudicial.gov/location/clear-creek-probation) | 1 | Clear Creek Probation |
| 19 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/location/conejos-county-probation](https://www.coloradojudicial.gov/location/conejos-county-probation) | 1 | Conejos County Probation |
| 20 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/costilla-county/costilla-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/costilla-county/costilla-county-probation) | 1 | Costilla County Probation |
| 21 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/crowley-county/crowley-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/crowley-county/crowley-county-probation) | 1 | Crowley County Probation |
| 22 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/custer-county/custer-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/custer-county/custer-county-probation) | 1 | Custer County Probation |
| 23 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/delta-county/delta-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/delta-county/delta-county-probation) | 1 | Delta County Probation |
| 24 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/dolores-county/dolores-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/dolores-county/dolores-county-probation) | 1 | Dolores County Probation |
| 25 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/location/el-paso-county-probation](https://www.coloradojudicial.gov/location/el-paso-county-probation) | 1 | El Paso County Probation |
| 26 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/elbert-county/elbert-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/elbert-county/elbert-county-probation) | 1 | Elbert County Probation |
| 27 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/fremont-county/fremont-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/fremont-county/fremont-county-probation) | 1 | Fremont County Probation |
| 28 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/gilpin-county/gilpin-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/gilpin-county/gilpin-county-probation) | 1 | Gilpin County Probation |
| 29 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/grand-county/grand-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/grand-county/grand-county-probation) | 1 | Grand County Probation |
| 30 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/gunnison-county/gunnison-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/gunnison-county/gunnison-county-probation) | 1 | Gunnison County Probation |
| 31 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/huerfano-county/huerfano-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/huerfano-county/huerfano-county-probation) | 1 | Huerfano County Probation |
| 32 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/jefferson-county/jefferson-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/jefferson-county/jefferson-county-probation) | 1 | Jefferson County Probation |
| 33 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/kit-carson-county/kit-carson-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/kit-carson-county/kit-carson-county-probation) | 1 | Kit Carson County Probation |
| 34 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/location/la-plata-probation](https://www.coloradojudicial.gov/location/la-plata-probation) | 1 | La Plata Probation |
| 35 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/location/lake-county-probation](https://www.coloradojudicial.gov/location/lake-county-probation) | 1 | Lake County Probation |
| 36 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/las-animas-county/las-animas-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/las-animas-county/las-animas-county-probation) | 1 | Las Animas County Probation |
| 37 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/lincoln-county/lincoln-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/lincoln-county/lincoln-county-probation) | 1 | Lincoln County Probation |
| 38 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/logan-county/logan-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/logan-county/logan-county-probation) | 1 | Logan County Probation |
| 39 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/location/mesa-county-probation](https://www.coloradojudicial.gov/location/mesa-county-probation) | 1 | Mesa County Probation |
| 40 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/moffat-county/moffat-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/moffat-county/moffat-county-probation) | 1 | Moffat County Probation |
| 41 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/location/montezuma-county-probation](https://www.coloradojudicial.gov/location/montezuma-county-probation) | 1 | Montezuma County Probation |
| 42 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/montrose-county/montrose-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/montrose-county/montrose-county-probation) | 1 | Montrose County Probation |
| 43 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/morgan-county/morgan-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/morgan-county/morgan-county-probation) | 1 | Morgan County Probation |
| 44 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/phillips-county/phillips-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/phillips-county/phillips-county-probation) | 1 | Phillips County Probation |
| 45 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/pitkin-county/pitkin-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/pitkin-county/pitkin-county-probation) | 1 | Pitkin County Probation |
| 46 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/prowers-county/prowers-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/prowers-county/prowers-county-probation) | 1 | Prowers County Probation |
| 47 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/pueblo-county/pueblo-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/pueblo-county/pueblo-county-probation) | 1 | Pueblo County Probation |
| 48 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/rio-blanco-county/rio-blanco-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/rio-blanco-county/rio-blanco-county-probation) | 1 | Rio Blanco County Probation |
| 49 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/routt-county/routt-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/routt-county/routt-county-probation) | 1 | Routt County Probation |
| 50 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/san-miguel-county/san-miguel-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/san-miguel-county/san-miguel-county-probation) | 1 | San Miguel County Probation |
| 51 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/location/summit-county-probation](https://www.coloradojudicial.gov/location/summit-county-probation) | 1 | Summit County Probation |
| 52 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/location/teller-county-probation](https://www.coloradojudicial.gov/location/teller-county-probation) | 1 | Teller County Probation |
| 53 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/washington-county/washington-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/washington-county/washington-county-probation) | 1 | Washington County Probation |
| 54 | Colorado Judicial Branch, county probation location page | [https://www.coloradojudicial.gov/courts/trial-courts/yuma-county/yuma-county-probation](https://www.coloradojudicial.gov/courts/trial-courts/yuma-county/yuma-county-probation) | 1 | Yuma County Probation |

## 12. Halfway Houses and Transitional Housing (retired 2026-11-30, merged into 14)
Write-up: [sources/12_Halfway_Houses.md](sources/12_Halfway_Houses.md)

**Retired** - its sites are now in Layer 14 (see the write-up).

## 13. Recovery Community Organizations
Write-up: [sources/13_Recovery_Community_Organizations.md](sources/13_Recovery_Community_Organizations.md)

`Recovery_Community_Organizations.geojson` - 4 points, 3 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | Organization website; ARCO / CAPRSS / CARS directories | [https://advocatesforrecovery.org/](https://advocatesforrecovery.org/) | 2 | Advocates for Recovery Colorado (headquarters); Advocates for Recovery Colorado - Aurora hub |
| 2 | Organization website; ARCO / CAPRSS / CARS directories | [https://freerecoverycommunity.org/](https://freerecoverycommunity.org/) | 1 | Free Recovery Community (Free Cafe) |
| 3 | Organization website; ARCO / CAPRSS / CARS directories | [https://caprss.org/accredited-organizations/](https://caprss.org/accredited-organizations/) | 1 | Serenity Recovery Connection |

## 14. Recovery Residences and Transitional Housing
Write-up: [sources/14_Recovery_Residences.md](sources/14_Recovery_Residences.md)

`Recovery_Residences.geojson` - 24 points, 22 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | 2-1-1 Colorado resource search (copied by project staff 2026-12-01) | [https://search.211colorado.org/](https://search.211colorado.org/) | 2 | Providence Network; RecoveryWorks |
| 2 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/bridge-house-ready-to-work-boulder/](https://wageesco.org/community-partners/bridge-house-ready-to-work-boulder/) | 2 | Bridge House Ready to Work - Aurora; Bridge House Ready to Work - Boulder |
| 3 | Federal Bureau of Prisons RRC feed | [https://www.bop.gov/PublicInfo/execute/rrc?todo=query&output=json](https://www.bop.gov/PublicInfo/execute/rrc?todo=query&output=json) | 1 | RRK Enterprise dba Independence House |
| 4 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://atreatmentcenters.com/locations/](https://atreatmentcenters.com/locations/) | 1 | Advantage Treatment Centers |
| 5 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://www.centennialmhc.org/locations/administration/](https://www.centennialmhc.org/locations/administration/) | 1 | Centennial Mental Health Center |
| 6 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://choicehousecolorado.com/contact/](https://choicehousecolorado.com/contact/) | 1 | Choice House |
| 7 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://www.crossroadstp.org/locations](https://www.crossroadstp.org/locations) | 1 | Crossroads Turning Points, Inc. |
| 8 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://flatironsrecovery.com/contact/](https://flatironsrecovery.com/contact/) | 1 | Flatirons Recovery |
| 9 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://foundations4life.net/contact/](https://foundations4life.net/contact/) | 1 | Foundations 4 Life, LLC |
| 10 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://hazelbrooksoberliving.com/contact/](https://hazelbrooksoberliving.com/contact/) | 1 | Hazelbrook Sober Living Homes |
| 11 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://homewardpp.org/contact/](https://homewardpp.org/contact/) | 1 | Homeward Pikes Peak |
| 12 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://hopecos.org/](https://hopecos.org/) | 1 | Hope COS |
| 13 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://wageesco.org/community-partners/tdlbc/](https://wageesco.org/community-partners/tdlbc/) | 1 | House of RAHAB Transitional Sober Living Homes |
| 14 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://www.jcmh.org/locations/](https://www.jcmh.org/locations/) | 1 | Jefferson Center |
| 15 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://discoverycafe.org/](https://discoverycafe.org/) | 1 | Kings and Priest Ministry |
| 16 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://milehighrecoverycenter.com/contact/](https://milehighrecoverycenter.com/contact/) | 1 | Mile High Sober Living |
| 17 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://northrange.org/about-us/locations/](https://northrange.org/about-us/locations/) | 1 | North Range Behavioral Health |
| 18 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://paragonbhc.org/contact](https://paragonbhc.org/contact) | 1 | Paragon Behavioral Health Connections |
| 19 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [http://www.purplemountainrecovery.com/](http://www.purplemountainrecovery.com/) | 1 | Purple Mountain Recovery Inc |
| 20 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://redrockrecoverycenter.com/](https://redrockrecoverycenter.com/) | 1 | Red Rock Recovery Center Colorado |
| 21 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://theredpointcenter.com/](https://theredpointcenter.com/) | 1 | Redpoint Properties |
| 22 | Ohio Recovery Housing - Colorado, Certified Recovery Residence List (operator); operator website (office address) | [https://valiantliving.com/](https://valiantliving.com/) | 1 | Valiant Living |

## 15. Homelessness and Housing Services
Write-up: [sources/15_Homelessness.md](sources/15_Homelessness.md)

`Homelessness_and_Housing_Services.geojson` - 93 points, 4 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | 2-1-1 Colorado resource search (copied by project staff 2026-12-01) | [https://search.211colorado.org/](https://search.211colorado.org/) | 89 | (all points in this group) |
| 2 | Address source: provider website | [https://denverrescuemission.org/](https://denverrescuemission.org/) | 2 | Denver Rescue Mission (headquarters); Fort Collins Rescue Mission |
| 3 | Address source: provider website | [https://www.coloradocoalition.org/](https://www.coloradocoalition.org/) | 1 | Colorado Coalition for the Homeless |
| 4 | Address source: third-party directory (shelterlist.com) - confirm | [https://www.shelterlist.com/state/colorado](https://www.shelterlist.com/state/colorado) | 1 | Pueblo Rescue Mission |

## 16. Community Colleges and Technical Schools
Write-up: [sources/16_Community_Colleges_and_Technical_Schools.md](sources/16_Community_Colleges_and_Technical_Schools.md)

`Community_Colleges_and_Technical_Schools.geojson` - 85 points, 27 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | NCES IPEDS Directory 2024 (via Urban Institute Education Data API) | [https://educationdata.urban.org/api/v1/college-university/ipeds/directory/2024/?fips=8](https://educationdata.urban.org/api/v1/college-university/ipeds/directory/2024/?fips=8) | 50 | (all points in this group) |
| 2 | Pikes Peak State College campus/locations page (college's own website) | [https://www.pikespeak.edu/about/locations-maps.php](https://www.pikespeak.edu/about/locations-maps.php) | 3 | Pikes Peak State College - Center for Healthcare Education & Simulation; Pikes Peak State College - Downtown Campus; Pikes Peak State College - Rampart Range Campus |
| 3 | Pueblo Community College campus/locations page (college's own website) | [https://www.pueblocc.edu/locations](https://www.pueblocc.edu/locations) | 3 | Pueblo Community College - Durango Site (Southwest); Pueblo Community College - Fremont Campus; Pueblo Community College - Teaching & Learning Center (Nursing and Allied Health) |
| 4 | Arapahoe Community College campus/locations page (college's own website) | [https://www.arapahoe.edu/about-acc/locations](https://www.arapahoe.edu/about-acc/locations) | 2 | Arapahoe Community College - ACC at DCSD Legacy Campus; Arapahoe Community College - Sturm Collaboration Campus at Castle Rock |
| 5 | Colorado Mountain College campus/locations page (college's own website) | [https://coloradomtn.edu/campuses/breckenridge-dillon/](https://coloradomtn.edu/campuses/breckenridge-dillon/) | 2 | Colorado Mountain College - Breckenridge; Colorado Mountain College - Dillon |
| 6 | Community College of Aurora campus/locations page (college's own website) | [https://www.ccaurora.edu/](https://www.ccaurora.edu/) | 2 | Community College of Aurora - Centennial - Campus for Healthcare and First Responders; Community College of Aurora - Lowry Studios |
| 7 | Community College of Denver campus/locations page (college's own website) | [https://www.ccd.edu/about/campus-information](https://www.ccd.edu/about/campus-information) | 2 | Community College of Denver - Advanced Manufacturing Center; Community College of Denver - Center for Health Sciences at Lowry |
| 8 | Front Range Community College campus/locations page (college's own website) | [https://www.frontrange.edu/campuses-online/index.html](https://www.frontrange.edu/campuses-online/index.html) | 2 | Front Range Community College - Boulder County Campus; Front Range Community College - Larimer Campus |
| 9 | Aims Community College campus/locations page (college's own website) | [https://catalog.aims.edu/content.php?catoid=47&navoid=5792](https://catalog.aims.edu/content.php?catoid=47&navoid=5792) | 1 | Aims Community College - Fort Lupton Campus |
| 10 | Aims Community College campus/locations page (college's own website) | [https://www.aims.edu/locations/loveland-campus](https://www.aims.edu/locations/loveland-campus) | 1 | Aims Community College - Loveland Campus |
| 11 | Aims Community College campus/locations page (college's own website) | [https://www.aims.edu/locations/windsor-campus](https://www.aims.edu/locations/windsor-campus) | 1 | Aims Community College - Windsor Campus |
| 12 | Colorado Mesa University contact page; CMU Tech campus map (renamed from WCCC Aug 1, 2023) | [https://www.coloradomesa.edu/campus-info/contact.html](https://www.coloradomesa.edu/campus-info/contact.html) | 1 | CMU Tech (formerly Western Colorado Community College) - Bishop Campus |
| 13 | Colorado Mountain College campus/locations page (college's own website) | [https://coloradomtn.edu/campuses/aspen/](https://coloradomtn.edu/campuses/aspen/) | 1 | Colorado Mountain College - Aspen |
| 14 | Colorado Mountain College campus/locations page (college's own website) | [https://coloradomtn.edu/campuses/carbondale/](https://coloradomtn.edu/campuses/carbondale/) | 1 | Colorado Mountain College - Carbondale |
| 15 | Colorado Mountain College campus/locations page (college's own website) | [https://coloradomtn.edu/campuses/glenwood-springs/](https://coloradomtn.edu/campuses/glenwood-springs/) | 1 | Colorado Mountain College - Glenwood Springs (Blake Avenue) |
| 16 | Colorado Mountain College campus/locations page (college's own website) | [https://coloradomtn.edu/campuses/leadville/](https://coloradomtn.edu/campuses/leadville/) | 1 | Colorado Mountain College - Leadville |
| 17 | Colorado Mountain College campus/locations page (college's own website) | [https://coloradomtn.edu/campuses/rifle/](https://coloradomtn.edu/campuses/rifle/) | 1 | Colorado Mountain College - Rifle |
| 18 | Colorado Mountain College campus/locations page (college's own website) | [https://coloradomtn.edu/campuses/salida/](https://coloradomtn.edu/campuses/salida/) | 1 | Colorado Mountain College - Salida |
| 19 | Colorado Mountain College campus/locations page (college's own website) | [https://coloradomtn.edu/campuses/spring-valley/](https://coloradomtn.edu/campuses/spring-valley/) | 1 | Colorado Mountain College - Spring Valley at Glenwood Springs |
| 20 | Colorado Mountain College campus/locations page (college's own website) | [https://coloradomtn.edu/campuses/steamboat-springs/](https://coloradomtn.edu/campuses/steamboat-springs/) | 1 | Colorado Mountain College - Steamboat Springs |
| 21 | Colorado Mountain College campus/locations page (college's own website) | [https://coloradomtn.edu/campuses/vail-valley-edwards/](https://coloradomtn.edu/campuses/vail-valley-edwards/) | 1 | Colorado Mountain College - Vail Valley at Edwards |
| 22 | Colorado Northwestern Community College campus/locations page (college's own website) | [https://www.cncc.edu/about/locations.php](https://www.cncc.edu/about/locations.php) | 1 | Colorado Northwestern Community College - Craig Campus |
| 23 | Northeastern Junior College campus/locations page (college's own website) | [https://www.njc.edu/locations/applied-technology-campus](https://www.njc.edu/locations/applied-technology-campus) | 1 | Northeastern Junior College - Applied Technology Campus |
| 24 | Northeastern Junior College campus/locations page (college's own website) | [https://www.njc.edu/locations/yuma-campus](https://www.njc.edu/locations/yuma-campus) | 1 | Northeastern Junior College - Yuma Campus |
| 25 | Red Rocks Community College campus/locations page (college's own website) | [https://www.rrcc.edu/about/campuses](https://www.rrcc.edu/about/campuses) | 1 | Red Rocks Community College - Arvada Campus |
| 26 | Trinidad State College campus/locations page (college's own website) | [https://www.trinidadstate.edu/locations/index.html](https://www.trinidadstate.edu/locations/index.html) | 1 | Trinidad State College - Valley Campus |
| 27 | U.S. Dept. of Education DAPIP accreditation database (via SkillPlum listing) | [https://skillplum.com/school/san-juan-basin-technical-college-mancos-co](https://skillplum.com/school/san-juan-basin-technical-college-mancos-co) | 1 | San Juan Basin Technical College |

## 17. Apprenticeship Programs (removed 2026-12-01, to be rebuilt)
Write-up: [sources/17_Apprenticeship.md](sources/17_Apprenticeship.md)

**Removed** - to be rebuilt from a registered apprenticeship source (see the write-up).

## 18. Adult Education and GED Programs
Write-up: [sources/18_Adult_Education.md](sources/18_Adult_Education.md)

`Adult_Education_and_GED_Programs.geojson` - 36 points, 4 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | Colorado Department of Education, Adult Education Initiatives 'Find a Program' map | [https://ed.cde.state.co.us/cdeadult/grantees/grantees-current-grantees](https://ed.cde.state.co.us/cdeadult/grantees/grantees-current-grantees) | 33 | (all points in this group) |
| 2 | CDE 2024-28 AEFLA grantee list; address from Aurora Mental Health & Recovery program page | [https://auroramhr.org/?p=17271](https://auroramhr.org/?p=17271) | 1 | Asian Pacific Development Center (adult education, now via Aurora Mental Health & Recovery) |
| 3 | CDE 2024-28 AEFLA grantee list; address from CDE adult ed program directory (2015) | [https://www.cde.state.co.us/sites/default/files/docs/cdeadult/CO%20Adult%20Ed%20Programs_9%2025%2015%20(2).pdf](https://www.cde.state.co.us/sites/default/files/docs/cdeadult/CO%20Adult%20Ed%20Programs_9%2025%2015%20(2).pdf) | 1 | Community Educational Outreach |
| 4 | CDE 2025-29 AELA grantee list; address from larimer.gov/ewd | [https://www.larimer.gov/ewd](https://www.larimer.gov/ewd) | 1 | Larimer County Economic & Workforce Development (adult education) |

## 19. Human Services Departments
Write-up: [sources/19_Human_Services.md](sources/19_Human_Services.md)

`Human_Services_Departments.geojson` - 79 points, 1 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | Colorado Department of Human Services, Contact your county human services department | [https://cdhs.colorado.gov/contact-your-county-human-services-department](https://cdhs.colorado.gov/contact-your-county-human-services-department) | 79 | (all points in this group) |

## 20. Community and Faith-Based Organizations
Write-up: [sources/20_Community_and_Faith_Based.md](sources/20_Community_and_Faith_Based.md)

`Community_and_Faith_Based_Organizations.geojson` - 13 points, 11 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | 2-1-1 Colorado resource search (copied by project staff 2026-12-01) | [https://search.211colorado.org/](https://search.211colorado.org/) | 2 | Catholic Charities of Denver (shelter services, HQ); Springs Rescue Mission |
| 2 | Address source: provider website | [https://denverrescuemission.org/](https://denverrescuemission.org/) | 2 | Denver Rescue Mission (headquarters); Fort Collins Rescue Mission |
| 3 | Address source: third-party directory (shelterlist.com) - confirm | [https://www.shelterlist.com/state/colorado](https://www.shelterlist.com/state/colorado) | 1 | Pueblo Rescue Mission |
| 4 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://www.coopminlc.com/](https://www.coopminlc.com/) | 1 | Cooperating Ministry of Logan County |
| 5 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/hazelbrook/](https://wageesco.org/community-partners/hazelbrook/) | 1 | Hazelbrook Community Center |
| 6 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/life-line-colorado/](https://wageesco.org/community-partners/life-line-colorado/) | 1 | Life-Line Colorado |
| 7 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/loaves-and-fishes/](https://wageesco.org/community-partners/loaves-and-fishes/) | 1 | Loaves & Fishes Ministries |
| 8 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/manna/](https://wageesco.org/community-partners/manna/) | 1 | Manna Soup Kitchen |
| 9 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/servicios-de-la-raza/](https://wageesco.org/community-partners/servicios-de-la-raza/) | 1 | Servicios de La Raza |
| 10 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/the-empowerment-program/](https://wageesco.org/community-partners/the-empowerment-program/) | 1 | The Empowerment Program (women only) |
| 11 | Colorado WAGEES Community Partners roster (wageesco.org, LCCL) | [https://wageesco.org/community-partners/the-pinon-project/](https://wageesco.org/community-partners/the-pinon-project/) | 1 | The Pinon Project |

## 21. Staffing Agencies / Second-Chance Employers (removed 2026-12-01, covered by L1, L25, L10, L2)
Write-up: [sources/21_Staffing_and_Second_Chance_REMOVED.md](sources/21_Staffing_and_Second_Chance_REMOVED.md)

**Removed** - covered by other layers (see the write-up).

## 22. Legal Aid and Record Sealing
Write-up: [sources/22_Legal_Aid.md](sources/22_Legal_Aid.md)

`Legal_Aid_and_Record_Sealing.geojson` - 12 points, 1 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | Colorado Legal Services 'Get Help' office list | [https://www.coloradolegalservices.org/get-help/](https://www.coloradolegalservices.org/get-help/) | 12 | (all points in this group) |

## 23. Community Mental Health Providers
Write-up: [sources/23_Community_Mental_Health.md](sources/23_Community_Mental_Health.md)

`Community_Mental_Health_Providers.geojson` - 17 points, 4 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | CBHC provider-by-county list; main-office address from provider website | [https://www.cbhc.org/find-services/behavioral-health-providers/](https://www.cbhc.org/find-services/behavioral-health-providers/) | 14 | (all points in this group) |
| 2 | CBHC provider-by-county list; main-office address from NPI registry + directory listings (acquired by Health Solutions) | [https://www.cbhc.org/find-services/behavioral-health-providers/](https://www.cbhc.org/find-services/behavioral-health-providers/) | 1 | Health Solutions West (formerly Mind Springs Health) |
| 3 | CBHC provider-by-county list; main-office address from NPI registry practice address - CONFIRM (other listings: 185 Suttle St, 281 Sawyer Dr) | [https://www.cbhc.org/find-services/behavioral-health-providers/](https://www.cbhc.org/find-services/behavioral-health-providers/) | 1 | Axis Health System (not a CBHC member) |
| 4 | CBHC provider-by-county list; main-office address from WAGEES partner page | [https://www.cbhc.org/find-services/behavioral-health-providers/](https://www.cbhc.org/find-services/behavioral-health-providers/) | 1 | Servicios de La Raza (behavioral health) |

## 24. Veterans Services (all VA facilities)
Write-up: [sources/24_Veterans.md](sources/24_Veterans.md)

`Veterans_Employment_and_Reentry.geojson` - 41 points, 16 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | U.S. Department of Veterans Affairs, VA Eastern Colorado Health Care locations page | [https://www.va.gov/eastern-colorado-health-care/locations/](https://www.va.gov/eastern-colorado-health-care/locations/) | 19 | (all points in this group) |
| 2 | U.S. Department of Veterans Affairs, VA Western Colorado Health Care locations page | [https://www.va.gov/western-colorado-health-care/locations/](https://www.va.gov/western-colorado-health-care/locations/) | 5 | (all points in this group) |
| 3 | U.S. Department of Veterans Affairs, VA Cheyenne Health Care locations page | [https://www.va.gov/cheyenne-health-care/locations/](https://www.va.gov/cheyenne-health-care/locations/) | 4 | (all points in this group) |
| 4 | U.S. Department of Veterans Affairs, Boulder Vet Center page | [https://www.va.gov/boulder-vet-center/](https://www.va.gov/boulder-vet-center/) | 1 | Boulder Vet Center |
| 5 | U.S. Department of Veterans Affairs, Colorado Springs Vet Center page | [https://www.va.gov/colorado-springs-vet-center/](https://www.va.gov/colorado-springs-vet-center/) | 1 | Colorado Springs Vet Center |
| 6 | U.S. Department of Veterans Affairs, Denver VA Regional Benefit Office page | [https://www.va.gov/denver-va-regional-benefit-office/](https://www.va.gov/denver-va-regional-benefit-office/) | 1 | Denver VA Regional Benefit Office |
| 7 | U.S. Department of Veterans Affairs, Denver Vet Center page | [https://www.va.gov/denver-vet-center/](https://www.va.gov/denver-vet-center/) | 1 | Denver Vet Center |
| 8 | U.S. Department of Veterans Affairs, Fort Collins Vet Center page | [https://www.va.gov/fort-collins-vet-center/](https://www.va.gov/fort-collins-vet-center/) | 1 | Fort Collins Vet Center |
| 9 | U.S. Department of Veterans Affairs, Grand Junction Vet Center page | [https://www.va.gov/grand-junction-vet-center/](https://www.va.gov/grand-junction-vet-center/) | 1 | Grand Junction Vet Center |
| 10 | U.S. Department of Veterans Affairs, National Cemetery Administration, Fort Logan National Cemetery page | [https://www.cem.va.gov/cems/nchp/ftlogan.asp](https://www.cem.va.gov/cems/nchp/ftlogan.asp) | 1 | Fort Logan National Cemetery |
| 11 | U.S. Department of Veterans Affairs, National Cemetery Administration, Fort Lyon National Cemetery page | [https://www.cem.va.gov/cems/nchp/ftlyon.asp](https://www.cem.va.gov/cems/nchp/ftlyon.asp) | 1 | Fort Lyon National Cemetery |
| 12 | U.S. Department of Veterans Affairs, National Cemetery Administration, Pikes Peak National Cemetery page | [https://www.cem.va.gov/cems/nchp/pikespeak.asp](https://www.cem.va.gov/cems/nchp/pikespeak.asp) | 1 | Pikes Peak National Cemetery |
| 13 | U.S. Department of Veterans Affairs, Pueblo Vet Center page | [https://www.va.gov/pueblo-vet-center/](https://www.va.gov/pueblo-vet-center/) | 1 | Pueblo Vet Center |
| 14 | U.S. Department of Veterans Affairs, VA Community Living Center Locations list; address from VA VAST | [https://www.va.gov/Geriatrics/docs/VA_Community_Living_Center_Locations.pdf](https://www.va.gov/Geriatrics/docs/VA_Community_Living_Center_Locations.pdf) | 1 | Pueblo VA Community Living Center |
| 15 | U.S. Department of Veterans Affairs, VA Eastern Colorado news release (lists the Homeless Domiciliary at Valor Point); address from VA VAST | [https://www.va.gov/eastern-colorado-health-care/news-releases/va-rocky-mountain-network-announces-new-healthcare-system-director-duane-gill-brings-leadership-proven/](https://www.va.gov/eastern-colorado-health-care/news-releases/va-rocky-mountain-network-announces-new-healthcare-system-director-duane-gill-brings-leadership-proven/) | 1 | Valor Point Homeless Domiciliary (VA) |
| 16 | U.S. Department of Veterans Affairs, VA New Mexico Health Care locations page | [https://www.va.gov/new-mexico-health-care/locations/](https://www.va.gov/new-mexico-health-care/locations/) | 1 | Durango VA Clinic |

## 25. Social Enterprises and Transitional Employment
Write-up: [sources/25_Social_Enterprises.md](sources/25_Social_Enterprises.md)

`Social_Enterprises_and_Transitional_Employment.geojson` - 66 points, 8 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | Goodwill of Colorado locations map (goodwillcolorado.org) | [https://goodwillcolorado.org/shop/locations/](https://goodwillcolorado.org/shop/locations/) | 59 | (all points in this group) |
| 2 | CDHS ReHire Colorado partner list (copied 2026-12-02); address from CEO's Colorado Springs location page | [https://www.ceoworks.org/locations/colorado-springs](https://www.ceoworks.org/locations/colorado-springs) | 1 | Center for Employment Opportunities (CEO) - Colorado Springs |
| 3 | CDHS ReHire Colorado partner list (copied 2026-12-02); address from CEO's Denver location page | [https://www.ceoworks.org/locations/denver](https://www.ceoworks.org/locations/denver) | 1 | Center for Employment Opportunities (CEO) - Denver |
| 4 | CDHS ReHire Colorado partner list (copied 2026-12-02); address from ccsoco.org contact page | [https://www.ccsoco.org/contact](https://www.ccsoco.org/contact) | 1 | Catholic Charities, Diocese of Pueblo (ReHire Colorado) |
| 5 | CO Attorney General Reentry Report (2021) / Rose Community Foundation handout (2024); address: GuideStar, ColoradoGives, NPI registry agree | [https://www.bayaudenterprises.org/](https://www.bayaudenterprises.org/) | 1 | Bayaud Enterprises |
| 6 | CO Attorney General Reentry Report (2021); address: ColoradoGives; Second Chance Business Coalition listing | [https://www.coloradogives.org/organization/MileHighWorkShop](https://www.coloradogives.org/organization/MileHighWorkShop) | 1 | Mile High WorkShop |
| 7 | Rose Community Foundation handout (2024); address: own website | [https://womensbeanproject.com/](https://womensbeanproject.com/) | 1 | Women's Bean Project |
| 8 | WAGEES partner page | [https://wageesco.org/community-partners/bridge-house-ready-to-work-boulder/](https://wageesco.org/community-partners/bridge-house-ready-to-work-boulder/) | 1 | Bridge House Ready to Work - Boulder |

## 26. Nonprofit Workforce Development Programs (added 2026-12-09)
Write-up: [sources/26_Nonprofit_Workforce.md](sources/26_Nonprofit_Workforce.md)

`Nonprofit_Workforce_Development_Programs.geojson` - 23 points, 18 source(s)

| # | Source | Link | Points | Used for |
|---|---|---|---|---|
| 1 | Organization's own website | [https://crosspurpose.org/apply/](https://crosspurpose.org/apply/) | 4 | (all points in this group) |
| 2 | Organization's own website | [https://www.milehighyouthcorps.org/about-mhyc/get-in-touch/](https://www.milehighyouthcorps.org/about-mhyc/get-in-touch/) | 2 | Mile High Youth Corps - Headquarters; Mile High Youth Corps - Southern Front Range Office |
| 3 | Organization's own website | [https://sccorps.org/crew-positions](https://sccorps.org/crew-positions) | 2 | Southwest Conservation Corps - Four Corners Office; Southwest Conservation Corps - Los Valles Office |
| 4 | Organization's own website | [https://www.activatework.org/learn/tuition-free-tech-training/](https://www.activatework.org/learn/tuition-free-tech-training/) | 1 | ActivateWork / Per Scholas Denver (tech training) |
| 5 | Organization's own website | [https://www.acc-den.org/employment-services](https://www.acc-den.org/employment-services) | 1 | African Community Center of Denver - Employment Services |
| 6 | Organization's own website | [https://www.cwee.org/career-seekers/career-preparation/](https://www.cwee.org/career-seekers/career-preparation/) | 1 | Center for Work Education and Employment (CWEE) |
| 7 | Organization's own website | [https://gridalternatives.org/workforce-development/](https://gridalternatives.org/workforce-development/) | 1 | GRID Alternatives Colorado - Solar Installation Training |
| 8 | Organization's own website | [https://groundworkcolorado.org/programs/youth/](https://groundworkcolorado.org/programs/youth/) | 1 | Groundwork Colorado (Groundwork Denver) - GRIT Program |
| 9 | Organization's own website | [https://www.rescue.org/united-states/denver-co](https://www.rescue.org/united-states/denver-co) | 1 | International Rescue Committee (IRC) in Denver - Employment Services |
| 10 | Organization's own website | [https://www.jewishfamilyservice.org/employment/for-job-seekers](https://www.jewishfamilyservice.org/employment/for-job-seekers) | 1 | Jewish Family Service of Colorado - Employment Services |
| 11 | Organization's own website | [https://lowerthebarrierco.org/list](https://lowerthebarrierco.org/list) | 1 | Lower the Barrier Colorado (LOVE Center training site) |
| 12 | Organization's own website | [https://www.lfsrm.org/Refugee-Asylee](https://www.lfsrm.org/Refugee-Asylee) | 1 | Lutheran Family Services Rocky Mountains - Refugee & Asylee Services |
| 13 | Organization's own website | [https://micasaresourcecenter.org/careerpathways/](https://micasaresourcecenter.org/careerpathways/) | 1 | Mi Casa Resource Center - Career Pathways |
| 14 | Organization's own website | [https://www.veteranscenter.org/transition-and-employment/](https://www.veteranscenter.org/transition-and-employment/) | 1 | Mt. Carmel Veterans Service Center - Transition & Employment |
| 15 | Organization's own website | [https://www.rockymountainyouthcorps.org/conservation-corps-18](https://www.rockymountainyouthcorps.org/conservation-corps-18) | 1 | Rocky Mountain Youth Corps - Conservation Corps 18+ |
| 16 | Organization's own website | [https://thrivecolorado.org/jobseekers/](https://thrivecolorado.org/jobseekers/) | 1 | Thrive (Transformation at Work) |
| 17 | Organization's own website | [https://www.wcccpartners.org/join-wccc](https://www.wcccpartners.org/join-wccc) | 1 | Western Colorado Conservation Corps (Mesa County Partners) |
| 18 | Organization's own website | [https://workoptions.org/job-training/](https://workoptions.org/job-training/) | 1 | Work Options - Culinary Job Training |


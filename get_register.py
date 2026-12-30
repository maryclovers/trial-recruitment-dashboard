"""downloads every phase 3 Alzheimer's trial that started since 2015 from ClinicalTrials.gov.

one row for each hospital in each trial. it is a public register and it needs no password.
"""
import csv
from datetime import date

import httpx

ADDRESS = "https://clinicaltrials.gov/api/v2/studies"
QUESTION = {
    "query.cond": "Alzheimer Disease",
    "filter.advanced": "AREA[Phase]PHASE3 AND AREA[StudyType]INTERVENTIONAL AND AREA[StartDate]RANGE[2015-01-01,MAX]",
    "fields": "NCTId,OverallStatus,StartDate,EnrollmentCount,LocationCountry,LocationFacility,LocationCity,LocationStatus",
    "pageSize": 100,
}

rows, page = [], None
while True:
    reply = httpx.get(ADDRESS, params=QUESTION | ({"pageToken": page} if page else {}), timeout=60).raise_for_status().json()
    for study in reply["studies"]:
        s = study["protocolSection"]
        status = s["statusModule"]
        for place in s.get("contactsLocationsModule", {}).get("locations", []):
            rows.append([s["identificationModule"]["nctId"], status["overallStatus"], status.get("startDateStruct", {}).get("date", ""),
                         s.get("designModule", {}).get("enrollmentInfo", {}).get("count", ""), place.get("country", ""), place.get("city", ""),
                         place.get("facility", "")])
    page = reply.get("nextPageToken")
    if not page:
        break

with open("data/register.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["trial", "status", "started", "patients", "country", "city", "hospital"])
    writer.writerows(rows)
with open("data/downloaded.txt", "w") as file:
    file.write(date.today().isoformat())
print(len(rows), "hospital rows from", len({r[0] for r in rows}), "trials")

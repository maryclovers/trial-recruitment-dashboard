"""makes up weekly recruitment for one trial at 14 hospitals. the hospitals and the numbers are not real.

each hospital gets its own speed. some are quick, most are slow and two barely move, which is what usually happens.
"""
import csv
import random
from datetime import date, timedelta

HOSPITALS = {"United Kingdom": ["Hull", "Leeds", "Cardiff", "Glasgow"], "Spain": ["Madrid", "Seville", "Bilbao"],
             "Poland": ["Krakow", "Gdansk"], "Germany": ["Leipzig", "Bremen", "Ulm"], "Italy": ["Turin", "Bari"]}
LAST_WEEK = date(2026, 12, 21)
rng = random.Random(7)


def poisson(mean):
    """how many patients in one week when the average is `mean`."""
    count, left = 0, rng.expovariate(1)
    while left < mean:
        count, left = count + 1, left + rng.expovariate(1)
    return count


with open("data/enrolment.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["hospital", "country", "week", "patients"])
    for country, cities in HOSPITALS.items():
        for city in cities:
            speed = 0.08 if city in ("Ulm", "Bari") else rng.gammavariate(2.2, 0.2)
            week = date(2026, 3, 2) + timedelta(weeks=rng.randint(0, 18))
            while week <= LAST_WEEK:
                writer.writerow([city, country, week, poisson(speed)])
                week += timedelta(weeks=1)
print("made data/enrolment.csv")

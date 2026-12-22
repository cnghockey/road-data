"""Copies the road events of 511 Ontario to out/ontario.json, so an app can read them with no key."""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

SOURCE = "https://511on.ca/api/v2/get/event?format=json&key="
COPY = "https://cnghockey.github.io/road-data/ontario.json"
KEEP = (
    "RoadwayName", "DirectionOfTravel", "Description", "Comment", "LanesAffected", "Latitude", "Longitude",
    "LatitudeSecondary", "LongitudeSecondary", "StartDate", "PlannedEndDate", "EventType", "IsFullClosure", "EncodedPolyline",
)
FEWEST = 10  # a whole province with fewer events than this is a broken file, not a quiet day
STALE_HOURS = 6


def get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "road-data/1.0"})
    with urllib.request.urlopen(request, timeout=60) as answer:
        return json.loads(answer.read().decode("utf-8-sig"))


def copy_age_hours():
    try:
        return (time.time() - get(COPY)["fetched"]) / 3600
    except Exception:
        return float("inf")


def main():
    try:
        events = get(SOURCE + urllib.parse.quote(os.environ["ONTARIO_511_KEY"].strip(), safe=""))
        if not isinstance(events, list) or len(events) < FEWEST:
            raise ValueError
    except Exception as e:
        # The address holds the key, so only the kind of error is printed.
        age = copy_age_hours()
        print(f"No good file from 511 Ontario ({type(e).__name__} {getattr(e, 'code', '')}). The copy is {age:.1f} hours old and stays.")
        # A failed run sends an email. One hour a day is enough of them.
        sys.exit(1 if age > STALE_HOURS and time.gmtime().tm_hour == 15 else 0)
    os.makedirs("out", exist_ok=True)
    with open("out/ontario.json", "w", encoding="utf-8") as f:
        json.dump(
            {
                "source": "Ontario 511, https://511on.ca",
                "licence": "Contains information licensed under the Open Government Licence - Ontario, https://www.ontario.ca/page/open-government-licence-ontario",
                "disclaimer": "Provided as is, with no warranty. The road can differ from what is written here. Not endorsed by Ontario 511 or the Ministry of Transportation.",
                "fetched": int(time.time()),
                "events": [{k: e[k] for k in KEEP if e.get(k) not in (None, "")} for e in events],
            },
            f, ensure_ascii=False, separators=(",", ":"),
        )
    print(f"{len(events)} events, {os.path.getsize('out/ontario.json') // 1000} KB")


main()

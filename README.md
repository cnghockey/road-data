# road-data

A copy of the road works, closures and incidents on Ontario's highways, for navigation apps.

Ontario 511 gives this data for free, but only with a developer key and only ten requests a minute. A key inside an app does not stay secret, and every driver would share its limit. So one job here reads the file with one key and publishes a copy that needs none:

**https://cnghockey.github.io/road-data/ontario.json**

The job is set to run every 10 minutes. GitHub can start it late, so `fetched` in the file says when the data was read (Unix time, in seconds). Treat an incident in an old copy as over.

The events have the fields of the [Ontario 511 events API](https://511on.ca/developers/doc), without the ones that are empty or that a map does not need. Three things its documentation does not say:

- `Description` starts with `Nightly`, `Daily` or `Continuous`. Nightly work is there only at night, from the hour of `StartDate` to the hour of `PlannedEndDate`.
- `DirectionOfTravel` on the QEW is `Toronto Bound` or `Fort Erie Bound`.
- Most events with `ALL LANES CLOSED` are ramps. `Description` says so.

## Source and licence

The data comes from [Ontario 511](https://511on.ca), a service of the Ministry of Transportation of Ontario.

Contains information licensed under the [Open Government Licence - Ontario](https://www.ontario.ca/page/open-government-licence-ontario).

The data is provided as is, with no warranty. Real road conditions can differ from it. This is not an Ontario 511 service, and neither Ontario 511 nor the Ministry endorses it.

The code is under the [MIT License](LICENSE).

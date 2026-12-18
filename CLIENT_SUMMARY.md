# ClientBridge: a one-page overview

## What it does
ClientBridge gives Northstar Travel Operations one dashboard for checking weather conditions in the destinations its team tracks. The destination list can be changed in a settings file, without changing the program code.

## What the team sees
For each destination, the dashboard can show the temperature, feels-like temperature, humidity, wind speed, local provider timestamp, and whether the latest refresh succeeded. A summary at the top counts tracked, healthy, and degraded destinations and shows when the dashboard was last refreshed.

## Where the information comes from
Weather information comes from the public Open-Meteo service. Live updates need an internet connection. This prototype does not need an API key.

## How to request a destination change
Ask the person who maintains the dashboard to edit `config.json`. Add, change, or remove an entry in the `items` list. Each destination entry needs a weather type and a city name, for example:

```json
{ "type": "weather", "city": "Chennai" }
```

City names must be filled in and must not be duplicated. The maintainer saves the file and reruns or refreshes the dashboard to load the updated list. No Python code change is needed for a normal destination-list update.

## If a destination has a problem
One failed destination should not stop the other destinations from appearing. If an earlier reading is available, the dashboard marks it as stale so the team can see that it is not a new reading. Operators can check Diagnostics and `app.log`, then follow the matching instructions in `RUNBOOK.md`.

**Important:** ClientBridge is an operational awareness aid, not an official weather warning service. Confirm safety-critical travel decisions with authoritative local sources.

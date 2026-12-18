# 2–3 minute demo recording script

**Before recording:** Start ClientBridge from the project root, make sure the dashboard loads, and keep `RUNBOOK.md` open in a second window. Use the sidebar's simulated outage control so the failure is repeatable.

**0:00–0:25 — Client need**
“Northstar Travel Operations tracks weather across several destinations. ClientBridge puts those readings in one place, and the list of cities can be changed in a configuration file.”

**0:25–1:00 — Normal dashboard**
Click **Refresh data**. Show the destination rows, weather values, healthy/degraded counts, and last refresh time. Explain that live results require internet access and that this public data source does not require an API key.

**1:00–1:35 — Trigger a real app failure path**
In the sidebar, select one city under **Simulated outage city**, then click **Refresh data**. Point out that the selected city becomes unavailable or stale while other destination rows remain available. Explain that the simulation is a test control, not a real provider incident.

**1:35–2:15 — Diagnose using the runbook**
Open **Diagnostics** and point out the failed request event. Open `app.log` and locate the matching city and error. In `RUNBOOK.md`, open **One tracked item is down** and follow its steps: identify the city, inspect the error, verify the config entry, and retry after connectivity or provider issues are resolved.

**2:15–2:45 — Handoff**
Turn the simulation off and refresh. Briefly show `SETUP.md`, `RUNBOOK.md`, and `CLIENT_SUMMARY.md`. Explain that the setup guide gets a new operator started, the runbook helps diagnose common problems, and ordinary destination changes are made in `config.json`.

**Recording note:** Record the actual dashboard and actual log output. Do not present a simulated outage as a real Open-Meteo outage.

# Changelog and known limitations

## Week 4 handoff release

This week packages the existing Week 3 integration for handoff; it intentionally does not introduce a new weather-dashboard feature set.

- Added a clean-machine setup guide with Windows PowerShell and macOS/Linux instructions.
- Added a troubleshooting runbook with symptoms, likely causes, and fixes for common operational issues.
- Added a one-page non-technical client summary.
- Added a demo recording script and setup walkthrough record.
- Updated the top-level README to link to all handoff documents and provide a safe quick start.
- Recorded test and syntax-check results, including the limits of mocked testing.

## Known limitations

- Open-Meteo availability, accuracy, coverage, and rate limits are external dependencies.
- The app does not provide authentication, role-based access, or multi-user persistence.
- Cached/stale values are held in Streamlit session state and are not durable across restarts.
- The outage and rate-limit switches are training simulations, not a production traffic-shaping system.
- API health is inferred from requests made during refresh; there is no continuous background health probe.
- No alert delivery, scheduled refresh worker, database, or historical trend store is included.
- The dashboard is a prototype for a fictional client and should undergo security, accessibility, and deployment review before production use.
- The setup walkthrough recorded in this repository is an author self-review; an independent classmate review remains outstanding.

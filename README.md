# ClientBridge — Northstar weather operations handoff

A configuration-driven Streamlit dashboard that helps the fictional Northstar Travel Operations team review current weather across tracked destinations. It uses Open-Meteo's public API and demonstrates resilient handling of individual destination failures.

## Handoff documents

- **[Setup guide](SETUP.md):** install, configure, test, and launch from a clean machine.
- **[Operational runbook](RUNBOOK.md):** symptoms, likely causes, and fixes for common support issues.
- **[Client summary](CLIENT_SUMMARY.md):** a non-technical overview for the operations team.
- **[Changelog and known limitations](CHANGELOG.md):** current capabilities and honest constraints.
- **[Demo script](DEMO_SCRIPT.md):** a 2–3 minute walkthrough including a diagnosed failure.

## Quick start

Run these commands from the folder containing `app.py` and `requirements.txt`.

```powershell
py -3 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m streamlit run app.py
```

On macOS/Linux, create and activate the environment with `python3 -m venv .venv` and `source .venv/bin/activate`. See [SETUP.md](SETUP.md) for the full platform-specific walkthrough. Open-Meteo's public endpoints require no API key; live refresh requires internet access.

## Configuration and support simulations

Edit `config.json` to change the tracked destinations and display preferences. The sidebar includes test-only controls for simulating a rate limit and a single-city outage. Use these controls to verify the failure-handling behavior, then turn them off for normal use. Logs are written to `app.log` in the project root.

## Tests

Run `python -m unittest discover -s tests -v`. The automated suite uses mocked HTTP responses, so it verifies application behavior without depending on live provider availability.

## Project structure

```text
app.py                    Streamlit dashboard
cli.py                    Command-line weather check
config.json               Tracked destinations and preferences
clientbridge/             API client, config validation, logging
tests/                    Automated unit tests
SETUP.md                  Clean-machine setup guide
RUNBOOK.md                Operational troubleshooting
CLIENT_SUMMARY.md         Non-technical client handoff
CHANGELOG.md              Capabilities and known limitations
DEMO_SCRIPT.md            Demo recording outline
```

# ClientBridge operational runbook

Use these steps when the dashboard behaves unexpectedly. Record the affected city, time, and visible message. Do not paste secrets into tickets or share private environment files.

## 1. Provider rate limited (HTTP 429)
**Symptoms:** Refresh takes longer than usual; Diagnostics or `app.log` shows a warning with `status_code` 429 or `outcome` `rate_limited`.

**Likely cause:** Open-Meteo is temporarily limiting request volume, or the support simulation is enabled.

**Fix:**
1. Check whether **Simulate one 429 per request** is enabled; turn it off for normal operation.
2. Open `app.log` and find the event for the affected city and timestamp.
3. Confirm the event shows HTTP 429 / `rate_limited`.
4. Let the built-in bounded retry finish; avoid repeatedly clicking Refresh.
5. Wait briefly and retry. If it continues, check provider availability and reduce refresh frequency.

## 2. One tracked item is down
**Symptoms:** One destination shows Unavailable or a stale warning while other destinations still load.

**Likely cause:** That city's geocoding or forecast request failed, the city name is incorrect, or the provider/network is temporarily unavailable.

**Fix:**
1. Note the exact city shown in the dashboard.
2. Find matching `ERROR` events in `app.log` and read the error text.
3. Check the spelling of that city in `config.json`.
4. If the city is valid, check internet access and retry later.
5. Do not describe a stale cached value as current weather.

## 3. Invalid configuration entry
**Symptoms:** The app displays a configuration error and stops before showing destination rows.

**Likely cause:** `config.json` is invalid JSON, a required key is missing, a city is blank/duplicated, an item type is unsupported, units are invalid, or the refresh interval is outside its allowed range.

**Fix:**
1. Open `config.json` in a text editor and check commas, quotes, and braces.
2. Keep the required top-level keys: `client_name`, `items`, and `preferences`.
3. Ensure each item has `"type": "weather"` and a non-empty `city`.
4. Remove duplicate city names; set units to `celsius` or `fahrenheit`.
5. Set `refresh_interval_seconds` to an integer from 30 through 3600.
6. Run `python -m unittest discover -s tests -v`, then restart the app.

## 4. Data appears stale
**Symptoms:** A destination displays **Stale · cached** and a warning that the live refresh failed.

**Likely cause:** The latest request failed, but a previous successful value is available in the current Streamlit session.

**Fix:**
1. Treat the value as last-known information, not a live reading.
2. Note the destination and dashboard refresh timestamp.
3. Inspect matching `ERROR` events in `app.log` and Diagnostics.
4. Verify internet access and city spelling.
5. Refresh after the underlying issue is resolved. Cached values are session-only and do not survive an app restart.

## 5. Dashboard will not start
**Symptoms:** `streamlit` is not recognized, `ModuleNotFoundError` appears, or `streamlit run app.py` fails immediately.

**Likely cause:** The terminal is in the wrong folder, the virtual environment is inactive, or dependencies were installed into a different Python installation.

**Fix:**
1. Change to the project root—the folder containing `app.py` and `requirements.txt`.
2. Activate `.venv` (Windows PowerShell: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` then `.\.venv\Scripts\Activate.ps1`; macOS/Linux: `source .venv/bin/activate`).
3. Run `python -m pip install -r requirements.txt`.
4. Start with `python -m streamlit run app.py` to avoid a missing Streamlit executable on PATH.
5. If the error remains, capture the first traceback from the project code and check the Python version (3.10+).

## 6. Diagnostics shows no events
**Symptoms:** Diagnostics reports no request events, or `app.log` is missing.

**Likely cause:** No refresh has been attempted yet, the process was launched from a different working directory, or the project folder is not writable.

**Fix:**
1. Select **Refresh data** once.
2. Confirm `app.log` appears beside `app.py` in the project root.
3. If it appears elsewhere, stop the app and relaunch it from the project root.
4. Check that the project folder permits the current user to create files.

## 7. All destinations are unavailable
**Symptoms:** Every destination fails during the same refresh.

**Likely cause:** Internet access, DNS, firewall/proxy settings, or the provider service may be unavailable; alternatively, the outage simulation may be misconfigured outside the dashboard.

**Fix:**
1. Confirm both support simulation controls are off.
2. Check that the machine can access the internet and that HTTPS traffic is not blocked.
3. Review `app.log` for repeated network errors and timestamps.
4. Retry after connectivity returns.
5. If only the provider is unavailable, wait and escalate with timestamps and sanitized error details.

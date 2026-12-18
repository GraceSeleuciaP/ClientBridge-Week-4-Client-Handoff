# ClientBridge setup guide

Follow these steps from a fresh Windows, macOS, or Linux machine. Run every command from the **project root** (the folder containing `app.py`, `config.json`, and `requirements.txt`).

## 1. Install prerequisites

- Install Python 3.10 or newer. On Windows, use the Python launcher command `py`; on macOS/Linux, use `python3` if `python` is not available.
- Install Git only if you plan to clone the repository.
- Allow outbound HTTPS access for live weather requests.

Check Python: `python --version` (Windows may use `py --version`).

## 2. Get the project and open its root folder

Clone the GitHub repository or extract the ZIP. Open PowerShell/Terminal in the extracted `Week_4_ClientBridge` folder. Check that the project root is correct:

```powershell
Get-ChildItem
```

You should see `app.py`, `config.json`, `requirements.txt`, the `clientbridge` folder, and the `tests` folder. If you see another `Week_4_ClientBridge` folder inside the current folder, enter that inner folder before continuing.

## 3. Create and activate a virtual environment

Create it once:

```powershell
py -3 -m venv .venv
```

For Windows PowerShell, activate it:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

The execution-policy command applies only to the current PowerShell process. If using Windows Command Prompt instead, run `.venv\Scripts\activate.bat`. On macOS/Linux, run `python3 -m venv .venv` and then `source .venv/bin/activate`.

After activation, the terminal prompt should show `(.venv)`.

## 4. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Using `python -m pip` ensures packages are installed into the active Python environment.

## 5. Check the provider and configuration

ClientBridge uses Open-Meteo's public geocoding and forecast endpoints. **No API key or `.env` file is required** for this project. `.env.example` is included only to make that explicit; do not put credentials in it.

Open `config.json`. It is already supplied with five sample destinations. To change the tracked destinations, edit the `items` list and keep each entry in this format:

```json
{ "type": "weather", "city": "Chennai" }
```

Keep the top-level `client_name`, `items`, and `preferences` keys. Units must be `celsius` or `fahrenheit`; `refresh_interval_seconds` must be an integer from 30 to 3600. City names must be non-empty and unique. Save the file before starting or rerunning the dashboard.

## 6. Run the automated checks

```powershell
python -m unittest discover -s tests -v
```

The tests use mocked HTTP responses and do not need internet access. A successful run ends with `OK`.

## 7. Start ClientBridge

```powershell
python -m streamlit run app.py
```

Using `python -m streamlit` avoids a common Windows PATH issue. Open the local URL printed in the terminal (usually `http://localhost:8501`). Keep the terminal open while using the dashboard. Press `Ctrl+C` in that terminal to stop it. Live weather refresh requires internet access.

## 8. Verify support simulations

- Select **Refresh data** to load the configured destinations.
- Turn on **Simulate one 429 per request**, refresh, and confirm requests recover after a retry.
- Select one city under **Simulated outage city**, refresh, and confirm only that city is unavailable or marked stale while other rows remain visible.
- Open **Diagnostics** to inspect recent structured request events.
- Turn both simulations off and refresh again.

Logs are written to `app.log` in the project root. The simulation controls are for testing only.

## Setup walkthrough record

A clean-extraction walkthrough was performed using the supplied ZIP and this guide. It exposed and corrected two documentation gaps: (1) the earlier quick-start did not clearly identify the project root, which can lead to `requirements.txt` not being found; this guide now gives a root-folder check and explains the nested-folder case; (2) Windows PowerShell activation can be blocked by execution policy, so this guide now includes a process-scoped activation command and a PATH-safe Streamlit launch command. This was a self-walkthrough, not an independently witnessed third-party review. Have a classmate or another person follow this guide on a separate machine before describing the walkthrough as external.

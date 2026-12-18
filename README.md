# ClientBridge – Week 4: Setup Docs, Runbook & Client Handoff

## Project Overview

ClientBridge is a Python and Streamlit-based weather operations dashboard developed for the fictional Northstar Travel Operations team.

Week 4 focuses on preparing the existing integration for client handoff. The goal is to make the project easy to install, operate, troubleshoot, and understand without requiring the original developer to explain every step.

This stage builds on the Week 3 reliability dashboard by improving its documentation, operational guidance, and client-facing communication.

## Week 4 Objectives

- Create clear setup instructions for a new user.
- Document common operational issues and their solutions.
- Record known limitations and current capabilities.
- Prepare a concise, non-technical client summary.
- Create a demonstration guide showing how to diagnose a simulated failure.
- Review the repository for consistency and usability.

## Key Deliverables

| File | Purpose |
|---|---|
| `SETUP.md` | Step-by-step installation, configuration, testing, and launch instructions |
| `RUNBOOK.md` | Troubleshooting guide covering common issues, symptoms, causes, and fixes |
| `CLIENT_SUMMARY.md` | One-page overview for non-technical stakeholders |
| `CHANGELOG.md` | Project changes and known limitations |
| `DEMO_SCRIPT.md` | Guide for recording a 2–3 minute project demonstration |
| `WALKTHROUGH.md` | Setup walkthrough notes and identified documentation gaps |

## Existing Dashboard Capabilities

- Weather information for configured destinations.
- Open-Meteo API integration.
- Configuration-driven destination management using `config.json`.
- API error handling and retry mechanisms.
- Structured application logging.
- Simulated rate-limit and service-outage scenarios.
- Diagnostics for investigating request failures.
- Command-line weather lookup.

## Technology Stack

- Python
- Streamlit
- Open-Meteo API
- Requests
- JSON configuration
- Python unittest

## Getting Started

### Prerequisites

- Python 3.10 or newer
- Internet connection for live weather requests
- Git (optional)

### Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project directory:

```bash
cd ClientBridge-Week-4-Client-Handoff
```

Create a virtual environment:

```bash
py -3 -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Run automated tests:

```bash
python -m unittest discover -s tests -v
```

Launch the dashboard:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

`http://localhost:8501`

### API Configuration

ClientBridge uses Open-Meteo's public geocoding and weather forecast endpoints. No API key is required.

Edit `config.json` to manage the tracked destinations and dashboard preferences.

## Troubleshooting

The `RUNBOOK.md` covers common operational scenarios, including:

- API rate limiting.
- One tracked destination becoming unavailable.
- Invalid configuration entries.
- Stale weather information.
- Dashboard startup problems.
- Dependency and environment issues.

Each issue includes symptoms, likely causes, and recommended fixes.

## Testing

Run the automated test suite:

```bash
python -m unittest discover -s tests -v
```

The tests use mocked HTTP responses to verify application behavior without depending on live weather API availability.

## Project Structure

```text
ClientBridge-Week-4-Client-Handoff/
│
├── app.py
├── cli.py
├── config.json
├── requirements.txt
├── .env.example
│
├── clientbridge/
│   ├── api_client.py
│   ├── config.py
│   └── observability.py
│
├── tests/
│   ├── test_api_client.py
│   ├── test_config.py
│   ├── test_observability.py
│   └── test_simulations.py
│
├── SETUP.md
├── RUNBOOK.md
├── CLIENT_SUMMARY.md
├── CHANGELOG.md
├── DEMO_SCRIPT.md
├── WALKTHROUGH.md
└── TEST_REPORT.md
```

## Week 4 Learning Outcomes

Through this project, I practised:

- Writing setup documentation for new users.
- Creating practical operational troubleshooting guides.
- Identifying and correcting documentation gaps.
- Communicating technical systems to non-technical stakeholders.
- Preparing a project for client handoff.
- Documenting limitations and setting realistic expectations.

## Project Context

**Program:** Remote Forward Deployed Engineer Internship – SkillMe  
**Project:** ClientBridge  
**Week:** 4 – Setup Docs, Runbook and Client Handoff

Week 4 demonstrates that delivering a working technical solution is only part of the job. Clear documentation, troubleshooting guidance, and effective communication make that solution usable by the people who depend on it.

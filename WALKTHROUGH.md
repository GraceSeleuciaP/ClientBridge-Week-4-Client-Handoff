# Setup walkthrough and documentation fixes

## Scope and honesty note

This is the project author's clean-extraction walkthrough record. It is not presented as an independently witnessed classmate review. The assignment asks for an unfamiliar person (or the author after time away) to follow the setup guide; ask a classmate to complete the final independent check and record any additional confusion before claiming that external review is complete.

## Walkthrough performed

1. Extracted the supplied Week 4 ZIP into a fresh working folder.
2. Inspected the root folder and confirmed the expected files: `app.py`, `config.json`, `requirements.txt`, `clientbridge/`, and `tests/`.
3. Followed the documented Python environment, dependency, unit-test, and Streamlit launch sequence using the available project environment.
4. Ran `python -m unittest discover -s tests -v`; all 17 tests passed.
5. Ran `python -m compileall -q app.py cli.py clientbridge tests`; compilation passed.

## Two real setup gaps found and fixed

### Gap 1 — Wrong working directory / nested extraction folder

**What could go wrong:** Running `pip install -r requirements.txt` from the outer extraction folder fails with “requirements.txt not found” when the ZIP has an inner project folder.

**Fix made:** `SETUP.md` now tells the operator exactly which files identify the project root, includes a `Get-ChildItem` check, and explains how to enter the inner `Week_4_ClientBridge` folder. The README also states that commands must run from the folder containing `app.py` and `requirements.txt`.

### Gap 2 — Windows activation and Streamlit PATH assumptions

**What could go wrong:** PowerShell may block virtual-environment activation, and the `streamlit` executable may not be on PATH even after installation.

**Fix made:** `SETUP.md` now includes a process-scoped PowerShell execution-policy command and uses `python -m streamlit run app.py`. The README quick start uses the same Windows-safe launch approach and includes POSIX activation instructions.

## Independent review still to collect

Ask someone unfamiliar with the repository to follow `SETUP.md` on a separate machine without verbal help. Record their machine/OS, whether each step worked, any confusing wording, and the exact change made in response. Do not mark the independent walkthrough complete until that person has actually done it.

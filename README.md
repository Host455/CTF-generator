# CTF Challenge Generator (fork)

A small Streamlit-based Capture the Flag learning app with five challenge categories and a terminal-inspired theme.

**Attribution:** This repository is a fork of [chithrasagadevan2008-lgtm/CTF-generator](https://github.com/chithrasagadevan2008-lgtm/CTF-generator). Credit for the original implementation belongs to the upstream contributors. My fork contains a development-container setup ([original contribution](https://github.com/Host455/CTF-generator/commit/e32a3bfbde20a769b02828015f55ef446fc70439)) and maintenance improvements. The latter were prepared with AI assistance.

## What the app actually does

- Generates a challenge from one of five categories: web, cryptography, forensics, binary and steganography.
- Provides hints and tracks solved challenges and points in the active Streamlit session.
- Derives its progress total from the available challenge IDs (five in the current challenge set).

The project is **for local, authorized educational use**. It does not implement a production authentication system, persistent scoring database or protected flag storage. The flags are in the challenge definitions. The [upstream demo](https://ctf-generator.streamlit.app) was linked by the original project; it is not a deployment owned or verified by this fork.

## Run locally

Requires Python 3.10+ (the development container uses Python 3.11).

```bash
git clone https://github.com/Host455/CTF-generator.git
cd CTF-generator
python -m venv .venv
# Linux / macOS:
source .venv/bin/activate
# Windows PowerShell alternative: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py --server.address 127.0.0.1
```

Use the loopback URL displayed by Streamlit. Keep the default CORS and XSRF protections enabled.

## Development container

Open this fork in a supported Dev Containers environment. The configuration installs the dependencies from `requirements.txt` after creating the container, and defines port 8501 for private preview. Start the app explicitly with the launch command above; do not make the preview public.

## Repository structure

```text
streamlit_app.py             Application entry point
requirements.txt             Runtime dependency
assets/style.css             UI styling
challenges/                  Challenge categories
utils/flag_manager.py         Simple flag helper
.devcontainer/devcontainer.json
tests/test_challenges.py      Challenge data validation
```

## Validate

```bash
python -m unittest discover -s tests -v
python -m compileall -q streamlit_app.py challenges
```

Validation: all three challenge-data tests and Python syntax checks passed during this maintenance pass. The interactive Streamlit UI was not started here; an interactive smoke test is still recommended.

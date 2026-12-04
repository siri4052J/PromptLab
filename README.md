# PromptLab

A local AI prompt engineering and evaluation studio built with Python, Streamlit, Groq and SQLite. Generate structured prompts, edit them, compare two live model responses, and inspect rubric scores, latency and token usage. Export comparisons as JSON or save them locally.

## Run on macOS

Requires Python 3.11 or 3.12 and a Groq account with API access. No VS Code Run button required.

```bash
cd ~/Desktop/PromptLab
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
nano .env
```

Get a key at https://console.groq.com/keys and paste it after `GROQ_API_KEY=`. In nano press Ctrl+O, Enter, Ctrl+X. Alternatively enter the key in the app sidebar. Do not commit or share it. The default model is configurable in the sidebar or `.env`; choose an available model in your Groq console if the default is unavailable. Free-tier quotas and model availability may change.

```bash
python -m unittest discover -s tests -v
python -m streamlit run app.py
```

Open http://localhost:8501. Stop with Ctrl+C.

## Architecture

`app.py` handles the Streamlit UI; `ai_engine.py` wraps Groq chat completions and validates rubric JSON; `database.py` persists comparisons with parameterised SQLite queries. The evaluation randomises candidate order and scores relevance, clarity, completeness and correctness. Scores are subjective LLM estimates, not ground truth. Each full workflow uses four API calls (optimisation, two answers, evaluation). Token totals and latency come from actual response metadata and local timing.

## Privacy and limitations

This is a single-user local MVP, not a hosted multi-user service. Prompts and responses are sent to Groq; avoid confidential data. Saved comparisons are unencrypted locally and can be deleted in the History tab. No API key is saved to the database. Model availability, quota, and response quality depend on Groq. No paid billing is required by the application itself. Unit tests use a mocked API; live integration must be verified with your own key.

## Publish after live testing

Install Git and GitHub CLI if needed, then run:

```bash
git init
git add .
git status --short
git check-ignore .env
git diff --cached --stat
git commit -m "Build PromptLab AI prompt evaluation studio"
git branch -M main
gh auth login
gh repo create PromptLab --public --source=. --remote=origin --push
```

Check staged files for secrets before committing. Add real screenshots after running the app.

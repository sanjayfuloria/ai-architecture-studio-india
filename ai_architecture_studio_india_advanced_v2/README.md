# AI Architecture Studio — India (Advanced Streamlit Version)

An advanced Streamlit-based teaching simulation for architecture faculty and students in the Indian context.

## Features
- Indian-city presets
- Building program presets
- Multi-criteria weighted scoring
- Comparative scenario saving
- Claude / ChatGPT prompt generation
- Codex refactor prompt generation
- HTML report download
- Deployment-ready configuration for Streamlit Community Cloud and Render

## Local run
```bash
python3 -m venv venv
source venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
```

## Hosting Option 1 — Streamlit Community Cloud
Streamlit's official deployment docs explain that Community Cloud deploys apps from your GitHub repository and serves them on a `streamlit.app` subdomain.

### Steps
1. Create a new GitHub repository
2. Upload all files from this folder
3. Go to Streamlit Community Cloud
4. Sign in with GitHub
5. Select your repo, branch, and `app.py`
6. Deploy

## Hosting Option 2 — Render
Render supports free web services for previews/testing, though Render notes that free instances are not for production use.

### Steps
1. Create a new GitHub repository
2. Push this project
3. Go to Render dashboard
4. Create a new Web Service from the repo
5. Render can use the included `render.yaml`
6. Deploy

## Important disclaimer
This app is for teaching and scenario exploration only. It is not statutory compliance software, not a BIM engine, and not a substitute for Indian codes, consultant review, or professional judgment.

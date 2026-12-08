# SkillMatch-AI

ATS resume scoring app with a Streamlit frontend and FastAPI backend.

## Setup

Install dependencies and the spaCy model from the project root:

```powershell
python -m pip install -r requirements.txt
python -m spacy download en_core_web_md
```

Set these values in the root `.env` file:

- `SUPABASE_URL` and `SUPABASE_ANON_KEY` for sign-in.
- `AUTH_REDIRECT_URL` for the Google OAuth return address (local default: `http://localhost:8501`). Add this exact URL to Supabase Auth's allowed redirect URLs and open the app using the same hostname.
- `SUPABASE_JWT_SECRET` for legacy HS256 Supabase tokens; ES256 tokens are verified using the project's public JWKS.
- `SUPABASE_SECRET_KEY` (recommended) or legacy `SUPABASE_KEY` for backend history storage. Secret keys bypass RLS; keep them server-side.
- `GROQ_API_KEY` for resume and job-description extraction. Resume text is sent to Groq for this step.

Do not commit `.env` or share API keys.
Restart the backend after changing `.env`; configuration is loaded at process startup.

## Run locally

From the project root, start each service in a separate PowerShell terminal:

```powershell
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

```powershell
python -m streamlit run frontend\streamlit_app.py --server.address 127.0.0.1 --server.port 8501
```

Open <http://localhost:8501/>. The backend health endpoint is <http://127.0.0.1:8000/api/v1/health>.
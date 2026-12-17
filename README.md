# HackPath AI Complete

## What this is

A local full-stack foundation for a hackathon decision system. It maps a team to the complete SIH 2026 catalogue, then makes the recommendation explainable.

### The product flow

1. Add each team member separately: skills, interests, role and experience.
2. Optionally extract signals from a resume or public GitHub profile.
3. Analyse all 226 statements, not just keyword-filter them.
4. Rank PSs using direct skill coverage, team gaps, difficulty, hardware dependency and remaining hours.
5. Open a full dossier before deciding: crux, mandatory work, hidden requirements, MVP, architecture, risks and data direction.
6. Later modules can turn the selected dossier into task assignment, evidence tracking, PPT and final submission material.

## Stack

- Frontend: React + Vite
- Backend: FastAPI
- Database: PostgreSQL (Docker setup included)
- Catalogue: local JSON seed, 226 SIH 2026 records

## Start PostgreSQL

```bash
docker compose up -d
```

## Start backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export DATABASE_URL='postgresql+psycopg://hackpath:hackpath@localhost:5432/hackpath'
uvicorn app.main:app --reload
```

Backend documentation: `http://127.0.0.1:8000/docs`

## Start frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.

## API surface

- `GET /api/health`
- `GET /api/problem-statements`
- `GET /api/problem-statements/{ps_id}`
- `POST /api/recommendations`
- `POST /api/profile/resume`
- `POST /api/profile/github`

## Important data rule

The source catalogue facts (PS ID, title, track, theme, organisation) are retained as source-backed data. The crux, skills, risks, MVP, architecture and recommendations are HackPath-derived intelligence; they must not be presented as exact organiser wording. Enrich them later with the official PS API/PDF descriptions when available.

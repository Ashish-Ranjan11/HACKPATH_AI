<div align="center">

# HackPath AI

**Hackathon decision intelligence — from team capabilities to the right problem statement.**

*Discover smarter. Evaluate objectively. Build with direction.*

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

[Overview](#overview) · [Features](#core-capabilities) · [Ranking](#recommendation-engine) · [Architecture](#system-architecture) · [Setup](#getting-started) · [API](#api-reference)

</div>

---

## Overview

Selecting the right problem statement can be as important as developing the solution itself. Hackathon teams must account for technical skills, domain familiarity, available resources, implementation difficulty and the time remaining.

**HackPath AI** is a full-stack decision-support platform built around the Smart India Hackathon 2026 catalogue. It maps a team's profile to the available problem statements, ranks opportunities according to their estimated fit, exposes technical gaps and provides detailed problem dossiers to guide project planning.

| Catalogue | Software track | Hardware track |
| :---: | :---: | :---: |
| **226** problem statements | **172** statements | **54** statements |

## Core capabilities

| Module | Functionality |
| --- | --- |
| Team DNA | Create individual team profiles with roles, experience, skills and domain interests. |
| Discover | Evaluate the complete included catalogue, rank problem statements and search ranked results. |
| Explainable fit | Inspect overall fit, skill coverage, feasibility and missing requirements. |
| Problem dossier | Explore the problem crux, MVP scope, mandatory and hidden requirements, architecture, risks and suggested data direction. |
| Resume extraction API | Obtain recognized skill signals from PDF, DOCX or text documents. |
| GitHub analysis API | Retrieve technology-language signals from public repositories. |
| Build room & Pitch lab | Initial workspace views for future implementation planning and evidence-backed presentation workflows. |

## Recommendation engine

The current recommendation engine uses a transparent, deterministic scoring method rather than a trained predictive model.

1. Combine team skills, interests and roles into a team profile.
2. Compare that profile against required skills for each problem statement.
3. Estimate feasibility from difficulty, hardware dependency and the available time.
4. Include a small participation signal based on the presence of beginner-level members.
5. Rank all catalogue records by their weighted fit scores.
6. Return the matched requirements, uncovered requirements and problem metadata.

### Scoring dimensions

| Component | Weight | What it captures |
| --- | ---: | --- |
| Skill coverage | 52% | Required skill strings present in the aggregate profile |
| Feasibility | 33% | Difficulty and short-duration hardware constraints |
| Beginner participation signal | 15% | Presence of beginner-level team members |

The final score is calculated as:

```text
Fit = round(0.52 × skillScore + 0.33 × feasibility + 0.15 × beginnerSignal)
```

Fit scores are heuristic estimates, not predictions of hackathon success. Current matching combines interests and skills as text signals; it does not independently verify technical proficiency.

## System architecture

```mermaid
flowchart TD
    A[Team DNA: skills, interests and roles] --> B[React / Vite frontend]
    B --> C[FastAPI REST API]
    D[SIH 2026 JSON catalogue] --> E[Recommendation engine]
    C --> E
    E --> F[Weighted ranking and skill gaps]
    F --> B
    B --> G[Problem dossier]
    H[Resume document] --> I[Resume extraction API]
    J[Public GitHub profile] --> K[GitHub analysis API]
    I --> L[Inferred skill signals]
    K --> L
```

The React application handles team input, ranked discovery and dossier presentation. FastAPI handles catalogue retrieval, recommendation logic and profile-enrichment endpoints. Profile extraction endpoints are available through the API; their dedicated interactive frontend integration is a future milestone.

## Technology stack

| Layer | Technology |
| --- | --- |
| Frontend | React, Vite, CSS |
| Backend | Python, FastAPI, Uvicorn |
| Recommendation | Weighted scoring and skill matching |
| Document extraction | PyPDF2, python-docx |
| Profile enrichment | GitHub REST API |
| Catalogue | Local JSON dataset |
| Database foundation | PostgreSQL, SQLAlchemy, Psycopg |
| Infrastructure | Docker Compose |

The current application uses the local catalogue. PostgreSQL infrastructure is included for future persistence; it is not required to run the ranking engine.

## Repository structure

```text
HACKPATH_AI/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   └── data/
│   │       └── sih2026.json
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── main.jsx
│   │   └── style.css
│   └── package.json
├── docker-compose.yml
└── README.md
```

## Getting started

### 1. Clone

```bash
git clone https://github.com/Ashish-Ranjan11/HACKPATH_AI.git
cd HACKPATH_AI
```

### 2. Start the backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

API: `http://127.0.0.1:8000`  
Interactive documentation: [Swagger UI](http://127.0.0.1:8000/docs)

An optional `GITHUB_TOKEN` environment variable can authenticate GitHub requests. Never commit real credentials.

### 3. Start the frontend

In a separate terminal, from the repository root:

```bash
cd frontend
npm install
npm run dev
```

Open [http://localhost:5173](http://localhost:5173).

For a production frontend build, run `npm run build`.

### 4. Optional database infrastructure

From the repository root:

```bash
docker compose up -d postgres
```

## API reference

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/api/health` | Service status and catalogue count |
| GET | `/api/problem-statements` | Search and filter the catalogue |
| GET | `/api/problem-statements/{ps_id}` | Get a specific problem statement |
| POST | `/api/recommendations` | Rank the catalogue for a team |
| POST | `/api/profile/resume` | Extract recognized skills from a document |
| POST | `/api/profile/github` | Analyse public repository language signals |

### Example recommendation request

```bash
curl -X POST http://127.0.0.1:8000/api/recommendations \
  -H "Content-Type: application/json" \
  -d '{
    "members": [
      {
        "name": "Team lead",
        "role": "AI and backend",
        "level": "Advanced",
        "skills": ["AI/ML", "Cloud/Backend"],
        "interests": ["Healthcare"]
      }
    ],
    "hoursLeft": 36
  }'
```

Check the service with:

```bash
curl http://127.0.0.1:8000/api/health
```

Expected catalogue count: **226**.

## Development roadmap

- [x] Full SIH catalogue integration
- [x] Team-based problem statement ranking and discovery
- [x] Skill coverage, feasibility and gap analysis
- [x] Detailed problem dossiers
- [x] Resume and GitHub profile enrichment endpoints
- [ ] Member-level requirement assignments and confidence estimates
- [ ] Strategy-dependent ranking and task allocation
- [ ] Automated execution roadmaps and countdown workspace
- [ ] Integrated pitch evidence studio
- [ ] Persistent project and team state

## Data provenance & limitations

The bundled catalogue retains problem statement identifiers, titles, tracks, themes and organizations. Skill requirements, risks, MVP descriptions and technical architectures are HackPath-derived interpretations, not necessarily official SIH wording. Always validate requirements against the official materials.

The current build is a local prototype. Resume skill extraction uses text matching and temporarily writes uploaded files to disk; use non-sensitive test documents until file handling is hardened. GitHub language signals are not proof of expertise. Recommendations have not been validated against real hackathon outcomes.

---

## Author

**Ashish Ranjan**  
B.Tech Computer Science and Engineering  
[GitHub @Ashish-Ranjan11](https://github.com/Ashish-Ranjan11)

# CareerOS AI — Job & Career Intelligence Ecosystem

A runnable full-stack starter combining job discovery, resume analysis, job matching, skill-gap analysis, learning plans, mock interviews, application tracking and career chat.

## Stack
- Frontend: React + Vite
- Backend: Django + Django REST Framework
- Database: SQLite by default (switch to PostgreSQL for deployment)
- AI: OpenAI API optional; deterministic fallback works without an API key

## Requirements
- Python 3.11+
- Node.js 20+
- An OpenAI API key only if you want live LLM responses

## 1. Start the backend (Windows PowerShell)
```powershell
cd backend
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Backend: http://127.0.0.1:8000
Admin: http://127.0.0.1:8000/admin

## 2. Start the frontend
Open a second terminal:
```powershell
cd frontend
npm install
copy .env.example .env
npm run dev
```
Frontend: http://localhost:5173

## Deploy to Vercel
This repository uses Vercel Services to route the frontend and Django API through one deployment. Add a Neon PostgreSQL integration to the Vercel project and set `DATABASE_URL` and a strong `SECRET_KEY` in Vercel's encrypted environment variables. The backend build runs migrations and seeds fictional demo jobs. The frontend calls `/api` on the same deployment.

Deploy from the repository root with the Vercel CLI:
```powershell
npx vercel
npx vercel --prod
```

## Included API routes
- `GET/POST /api/jobs/`
- `POST /api/resumes/analyze/`
- `POST /api/matching/`
- `POST /api/skills/analyze/`
- `POST /api/learning/roadmap/`
- `POST /api/interviews/evaluate/`
- `GET/POST /api/applications/`
- `POST /api/career/chat/`
- `GET /api/dashboard/`

## Important scope and safety
This is a complete runnable MVP foundation, not a production-ready autonomous job-submission service. Job discovery currently uses seeded/demo records and user-added jobs; connect licensed job-board APIs or approved feeds before live discovery. It never auto-submits applications or sends recruiter messages. Those actions should require explicit user review and approval. Resume uploads are processed locally by the API; configure private storage, file scanning, retention and access controls before production.

## Seed demo jobs
```powershell
cd backend
python manage.py seed_demo
```

## Next production steps
1. Configure PostgreSQL and private object storage.
2. Add authentication, email verification, password reset and per-user data permissions.
3. Integrate approved job APIs and scheduled ingestion (Celery + Redis).
4. Add pgvector embeddings and a tested RAG pipeline.
5. Add rate limits, audit logs, observability, backups and deployment secrets.

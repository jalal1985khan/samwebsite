# Dhatu CRM — FastAPI Backend

## Setup

```bash
cd api
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # fill in your keys
```

## Run

```bash
uvicorn app.main:app --reload --port 8000
```

API docs: http://localhost:8000/docs

## Services You Need

| Service | Get it from |
|---------|------------|
| Neon (Postgres + pgvector) | https://neon.tech |
| MongoDB Atlas | https://cloud.mongodb.com |
| Upstash Redis | https://upstash.com |
| Supabase Auth | https://supabase.com |
| Gemini API Key | https://aistudio.google.com/app/apikey |

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | /health | Health check |
| POST | /api/v1/auth/sync-user | Sync Supabase user to DB |
| GET | /api/v1/auth/me | Current user profile |
| GET | /api/v1/farmers | List farmers (paginated, filtered) |
| POST | /api/v1/farmers | Create farmer + auto-embed |
| GET | /api/v1/farmers/:id | Get farmer detail |
| PUT | /api/v1/farmers/:id | Update farmer |
| DELETE | /api/v1/farmers/:id | Delete farmer |
| GET | /api/v1/sensors | List sensors |
| POST | /api/v1/sensors | Add sensor |
| GET | /api/v1/sensors/:id/readings | Historical readings (MongoDB) |
| POST | /api/v1/sensors/:id/readings | Ingest new reading |
| GET | /api/v1/stats/dashboard | Dashboard KPIs (Redis cached) |
| GET | /api/v1/settings/:category | List master data |
| POST | /api/v1/settings | Create master data item |
| PUT | /api/v1/settings/:id | Update master data item |
| DELETE | /api/v1/settings/:id | Delete master data item |
| POST | /api/v1/ai/recommend | Soil/crop AI recommendations |
| POST | /api/v1/ai/chat | Multilingual RAG chatbot |
| POST | /api/v1/ai/summarize-call | Telecalling transcript summary |
| POST | /api/v1/ai/score-retention | Farmer churn risk score |
| POST | /api/v1/ai/embed-knowledge | Add doc to knowledge base |

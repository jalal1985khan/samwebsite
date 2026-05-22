# Phase 1 — AI/ML Foundation (Basic)

**Phase:** 1 | **Weeks:** 13–15 | **Owner:** ML Engineer
**Stack:** FastAPI (AI service), scikit-learn, TensorFlow Lite, OpenAI API, Celery, Pinecone

---

## Context
Phase 1 AI is intentionally basic — just enough to prove the pipeline works.
Advanced models (LLM coaching, forecasting, route optimization) are Phase 2+.
The AI service runs as a separate FastAPI microservice, called by the main API.

---

## Task Tracker

### AI Service Foundation

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| AI-01 | Initialize separate FastAPI project for AI service (`/ai-service`) | 🔴 | P0 | |
| AI-02 | Create AI service Dockerfile + Kubernetes deployment manifest | 🔴 | P0 | |
| AI-03 | Create `app/core/llm_client.py` — abstracted LLM client (OpenAI primary, swappable) | 🔴 | P0 | Never call OpenAI directly in business logic |
| AI-04 | Set up model registry structure: `/models/retention/`, `/models/recommendations/`, `/models/classification/` | 🔴 | P0 | |
| AI-05 | Set up Pinecone client for vector storage | 🔴 | P1 | Needed for Phase 2 LLM features |
| AI-06 | Create Airflow DAG structure for ML pipelines | 🔴 | P1 | |

### Feature 1: Photo Tagging (Classification)

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| AI-07 | Train/fine-tune image classifier: soil, crop, pest, product, other | 🔴 | P0 | Use MobileNetV2 base |
| AI-08 | Export model to TensorFlow Lite for mobile inference | 🔴 | P1 | Optional Phase 1 |
| AI-09 | Create `POST /ai/v1/photos/tag` — accepts image URL, returns tags + confidence | 🔴 | P0 | |
| AI-10 | Integrate photo tagging: call AI service after S3 upload, store tags in MongoDB | 🔴 | P0 | Async via Celery |
| AI-11 | Write tests for photo tagging endpoint | 🔴 | P0 | |

### Feature 2: Basic Retention Scoring

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| AI-12 | Define retention score formula: recency (days since last purchase) + frequency (purchase count) | 🔴 | P0 | Rule-based Phase 1 |
| AI-13 | Create `app/services/retention_service.py` — compute score 0–100, assign risk level | 🔴 | P0 | low/medium/high/critical |
| AI-14 | Create Celery task: `compute_retention_scores` — runs nightly, updates all farmers | 🔴 | P0 | |
| AI-15 | `GET /api/v1/farmers/:id/retention-score` — get current score | 🔴 | P0 | |
| AI-16 | Surface retention score on farmer detail page (web + mobile) | 🔴 | P0 | |
| AI-17 | Write tests for retention scoring logic | 🔴 | P0 | |

### Feature 3: Rule-Based Product Recommendations

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| AI-18 | Create recommendation rules table: crop + soil_type → product_ids | 🔴 | P0 | Seed with agronomist input |
| AI-19 | Create `app/services/recommendation_service.py` — match farmer profile to rules | 🔴 | P0 | |
| AI-20 | `GET /api/v1/farmers/:id/recommendations` — return top 3 recommended products | 🔴 | P0 | |
| AI-21 | Write tests for recommendation logic | 🔴 | P0 | |

### Feature 4: Data Validation / Anomaly Detection

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| AI-22 | Implement GPS anomaly detection: flag coordinates outside India bounding box | 🔴 | P0 | |
| AI-23 | Implement duplicate farmer detection: same phone or name+village | 🔴 | P0 | On create + bulk import |
| AI-24 | Implement bulk import data quality report: flag missing fields, invalid formats | 🔴 | P0 | |
| AI-25 | Surface data quality warnings in admin dashboard | 🔴 | P1 | |

---

## Acceptance Criteria
- [ ] Photo tagging returns tags in < 2 seconds for a 2MB image
- [ ] Retention scores computed for all farmers nightly, no failures
- [ ] Retention score visible on farmer detail page
- [ ] Product recommendations return 3 relevant products for any crop+soil combination
- [ ] GPS anomaly detection flags 100% of out-of-India coordinates
- [ ] Duplicate detection catches same-phone farmers on import

---

## Dependencies
- FM-15 (photo upload to S3)
- DB-08 (farmer_retention_scores table)
- DB-11 (product_recommendations table)
- INF-14 (Celery)

## Blocks
- Phase 2 advanced AI (LLM, forecasting, route optimization)

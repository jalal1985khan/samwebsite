# Phase 1 — Farmer Master API

**Phase:** 1 | **Weeks:** 7–8 | **Owner:** Backend Engineer
**Stack:** FastAPI, SQLAlchemy, PostgreSQL + PostGIS, MongoDB, AWS S3

---

## Context
The Farmer Master is the central data entity of the entire CRM.
Every module reads from or writes to farmer records.
Must support CRUD, full-text search, geo-search, bulk CSV import, and photo upload.

---

## Task Tracker

### Backend — Farmer API

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| FM-01 | Create `app/models/farmer.py` — SQLAlchemy Farmer + FarmerRetentionScore models | 🔴 | P0 | |
| FM-02 | Create `app/schemas/farmer.py` — CreateFarmerRequest, UpdateFarmerRequest, FarmerResponse, FarmerListResponse | 🔴 | P0 | |
| FM-03 | Create `app/repositories/farmer_repository.py` — all DB query methods | 🔴 | P0 | |
| FM-04 | Create `app/services/farmer_service.py` — business logic, validation | 🔴 | P0 | |
| FM-05 | `GET /api/v1/farmers` — list with filters: village_id, status, search, page, limit, sort | 🔴 | P0 | |
| FM-06 | `POST /api/v1/farmers` — create single farmer | 🔴 | P0 | Validate phone uniqueness per org |
| FM-07 | `GET /api/v1/farmers/:id` — get farmer detail | 🔴 | P0 | |
| FM-08 | `PUT /api/v1/farmers/:id` — update farmer | 🔴 | P0 | |
| FM-09 | `DELETE /api/v1/farmers/:id` — soft delete (status = 'deleted') | 🔴 | P0 | Never hard delete |
| FM-10 | `GET /api/v1/farmers/nearby` — geo-search by lat/lng/radius (PostGIS ST_DWithin) | 🔴 | P0 | |
| FM-11 | `POST /api/v1/farmers/bulk-import` — CSV upload, parse, validate, insert | 🔴 | P0 | Max 1,000 rows, < 5 min |
| FM-12 | `GET /api/v1/farmers/:id/interactions` — list farmer interactions from MongoDB | 🔴 | P0 | |
| FM-13 | `POST /api/v1/farmers/:id/interactions` — log a call/visit/message | 🔴 | P0 | |
| FM-14 | `GET /api/v1/farmers/:id/photos` — list farmer photos | 🔴 | P0 | |
| FM-15 | `POST /api/v1/farmers/:id/photos` — upload photo to S3, store metadata in MongoDB | 🔴 | P0 | |
| FM-16 | Implement GPS jitter (±100m) before storing gps_location | 🔴 | P0 | Privacy requirement |
| FM-17 | Implement phone number masking in all log outputs | 🔴 | P0 | `***-***-1234` format |
| FM-18 | Implement full-text search on farmer name + phone (PostgreSQL tsvector or Elasticsearch) | 🔴 | P0 | |
| FM-19 | Implement CSV import validation: required fields, phone format, duplicate detection | 🔴 | P0 | Return row-level errors |
| FM-20 | Implement CSV import as background Celery task (async, return job_id) | 🔴 | P0 | |
| FM-21 | `GET /api/v1/farmers/import/:job_id/status` — poll import job status | 🔴 | P0 | |
| FM-22 | Implement S3 pre-signed URL generation for photo upload | 🔴 | P0 | Never public URLs |
| FM-23 | Write unit tests for farmer service (validation, geo logic) | 🔴 | P0 | |
| FM-24 | Write integration tests for all farmer endpoints | 🔴 | P0 | |
| FM-25 | Performance test: list 10,000 farmers with filters in < 200ms | 🔴 | P1 | |
| FM-26 | Performance test: geo-search 1,000 farmers within 5km in < 500ms | 🔴 | P1 | |

### Frontend — Farmer Management UI

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| FM-27 | Create `hooks/useFarmers.ts` — TanStack Query hooks for all farmer API calls | 🔴 | P0 | |
| FM-28 | Create `app/(dashboard)/farmers/page.tsx` — farmer list with filters + search | 🔴 | P0 | TanStack Table |
| FM-29 | Create `app/(dashboard)/farmers/[id]/page.tsx` — farmer detail view | 🔴 | P0 | |
| FM-30 | Create `app/(dashboard)/farmers/new/page.tsx` — create farmer form | 🔴 | P0 | React Hook Form + Zod |
| FM-31 | Create `app/(dashboard)/farmers/import/page.tsx` — CSV bulk import UI | 🔴 | P0 | Drag-drop, progress, errors |
| FM-32 | Create `components/maps/FarmerMap.tsx` — Mapbox map with farmer pins | 🔴 | P1 | |
| FM-33 | Create `components/tables/FarmerTable.tsx` — sortable, filterable, exportable | 🔴 | P0 | |
| FM-34 | Create `components/forms/FarmerForm.tsx` — reusable create/edit form | 🔴 | P0 | |
| FM-35 | Implement skeleton loaders for farmer list and detail | 🔴 | P0 | |
| FM-36 | Implement empty state for farmer list (no farmers yet) | 🔴 | P0 | |
| FM-37 | Implement error state with retry for all farmer queries | 🔴 | P0 | |

---

## CSV Import Format
```
Required columns: full_name, phone, village_code, total_land_acres, primary_crop
Optional columns: alternate_phone, email, soil_type, irrigation_type, gps_lat, gps_lng
```

## API Response Envelope
```json
{
  "data": [{ "id": "...", "full_name": "...", "phone": "***-***-1234", ... }],
  "pagination": { "page": 1, "limit": 20, "total": 1500 },
  "meta": { "filters_applied": { "status": "customer" } }
}
```

---

## Acceptance Criteria
- [ ] CRUD operations work with correct RBAC (village staff can create, state head read-only)
- [ ] Geo-search returns farmers within specified radius, sorted by distance
- [ ] Bulk import of 1,000 farmers completes in < 5 minutes with row-level error report
- [ ] Phone numbers masked in all API responses and logs
- [ ] GPS jitter applied before storage
- [ ] Photos stored in S3 with pre-signed URLs (expire in 1 hour)
- [ ] Search returns results in < 500ms for 10,000 farmer dataset

---

## Dependencies
- DB-07 (farmers table), DB-17 (MongoDB collections)
- AUTH-03 (auth dependencies)
- INF-07 (S3 buckets)

## Blocks
- FM-27 (Web UI)
- All field modules (Village, Panchayat, etc.)

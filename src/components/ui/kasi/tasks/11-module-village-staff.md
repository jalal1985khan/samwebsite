# Module: Village Staff

**Phase:** 2 | **Platform:** Android (React Native / Expo) — offline-first
**Persona:** Ground-level field staff visiting farmers daily, collecting data, running demos, onboarding leads.
**Depends on:** Phase 1 complete (Farmer Master, Auth, Mobile Foundation, AI Basic)

---

## Core Principle
AI generates the daily plan. Village staff executes it on the ground and captures truth.

---

## Task Tracker

### Backend — Village Staff API

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| VS-01 | Create `app/models/task.py` — DailyTask model (id, staff_id, farmer_id, type, priority, status, due_date) | 🔴 | P0 | |
| VS-02 | Create `app/models/visit.py` — FarmerVisit model (id, staff_id, farmer_id, gps, checkin_at, checkout_at, notes, photos[]) | 🔴 | P0 | |
| VS-03 | Create `app/models/demo.py` — DemoEvent model (id, staff_id, village_id, farmers_attended[], product_id, outcome) | 🔴 | P0 | |
| VS-04 | `GET /api/v1/tasks/today` — return AI-prioritized task list for logged-in staff | 🔴 | P0 | Sorted by AI priority score |
| VS-05 | `PUT /api/v1/tasks/:id/complete` — mark task done with outcome | 🔴 | P0 | |
| VS-06 | `POST /api/v1/visits` — log a farmer visit (GPS check-in) | 🔴 | P0 | |
| VS-07 | `PUT /api/v1/visits/:id/checkout` — GPS check-out + notes + photos | 🔴 | P0 | |
| VS-08 | `POST /api/v1/demos` — log a demo/camp event | 🔴 | P0 | |
| VS-09 | `POST /api/v1/farmers/:id/voice-note` — upload voice note, trigger STT | 🔴 | P0 | |
| VS-10 | `GET /api/v1/village-staff/dashboard` — today's stats: tasks done, visits, leads added | 🔴 | P0 | |
| VS-11 | Implement GPS visit verification (check-in must be within 500m of farmer GPS) | 🔴 | P0 | |
| VS-12 | Implement daily task generation Celery task (AI priority scoring) | 🔴 | P0 | Runs at 6am daily |
| VS-13 | Integrate speech-to-text: Whisper API for voice notes (Kannada/Tamil/Telugu/Hindi) | 🔴 | P0 | |
| VS-14 | Implement LLM pitch generator: generate crop-specific pitch for a farmer | 🔴 | P1 | OpenAI, multilingual |
| VS-15 | `GET /api/v1/farmers/:id/pitch` — get AI-generated pitch for this farmer | 🔴 | P1 | |
| VS-16 | Implement farmer status progression: lead → prospect → customer | 🔴 | P0 | On visit/sale events |
| VS-17 | KPI ingestion: push daily task completion, visit count, conversion to kpi_metrics | 🔴 | P0 | |

### Mobile — Village Staff Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| VS-18 | `app/(main)/index.tsx` — Village Staff dashboard: today's task count, visits done, streak | 🔴 | P0 | |
| VS-19 | `app/(main)/tasks/index.tsx` — AI-prioritized task list | 🔴 | P0 | Offline from WatermelonDB |
| VS-20 | `app/(main)/tasks/[id].tsx` — task detail + complete action | 🔴 | P0 | |
| VS-21 | `app/(main)/visits/new.tsx` — GPS check-in screen | 🔴 | P0 | Auto-capture GPS |
| VS-22 | `app/(main)/visits/[id]/checkout.tsx` — checkout with notes + photos | 🔴 | P0 | |
| VS-23 | `app/(main)/demos/new.tsx` — log demo/camp | 🔴 | P0 | |
| VS-24 | Implement voice note recording + upload on farmer detail screen | 🔴 | P0 | |
| VS-25 | Implement AI pitch display on farmer detail screen | 🔴 | P1 | |
| VS-26 | Implement retention risk badge on farmer card (from retention score) | 🔴 | P0 | |
| VS-27 | Add WatermelonDB models: Task, Visit, Demo | 🔴 | P0 | |
| VS-28 | Sync tasks, visits, demos with server | 🔴 | P0 | |

---

## AI Features Detail
- **Daily task prioritization**: score = (retention_risk × 0.4) + (days_since_visit × 0.3) + (lead_score × 0.3)
- **Pitch generator**: LLM prompt includes farmer profile (crop, soil, last interaction, product history)
- **Speech-to-text**: Whisper API, language auto-detected from user preference

---

## KPIs This Module Feeds
- Farmers visited per day (per staff)
- Tasks completed vs assigned
- New farmers onboarded
- Demo attendance
- Conversion rate (lead → customer)

---

## Acceptance Criteria
- [ ] Task list loads offline in < 1 second
- [ ] GPS check-in validates proximity to farmer (500m radius)
- [ ] Voice note transcribed in < 10 seconds
- [ ] AI pitch generated in < 5 seconds
- [ ] All data created offline syncs correctly when online
- [ ] Daily task generation runs at 6am without failure

---

## Dependencies
- Phase 1 complete (all tasks in 01–10)
- AI-13 (retention scoring)
- AI-14 (LLM client)

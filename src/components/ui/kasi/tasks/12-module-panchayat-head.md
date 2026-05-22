# Module: Panchayat Head

**Phase:** 2 | **Platform:** Android (primary) + Lite Web
**Persona:** Manages 3–5 village staff, owns panchayat-level targets, recruits, coaches, and escalates.
**Depends on:** Village Staff module (VS tasks), Phase 1 complete

---

## Core Principle
AI surfaces who needs coaching and who is at risk. Panchayat Head acts on it.

---

## Task Tracker

### Backend — Panchayat Head API

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| PH-01 | `GET /api/v1/panchayat/dashboard` — team performance: visits, conversions, retention, tasks | 🔴 | P0 | Scoped to panchayat |
| PH-02 | `GET /api/v1/panchayat/staff` — list village staff under this panchayat head | 🔴 | P0 | |
| PH-03 | `GET /api/v1/panchayat/staff/:id/performance` — individual staff scorecard | 🔴 | P0 | |
| PH-04 | `GET /api/v1/panchayat/farmers` — all farmers in panchayat with status + risk | 🔴 | P0 | |
| PH-05 | `GET /api/v1/panchayat/at-risk-farmers` — farmers with high/critical retention risk | 🔴 | P0 | |
| PH-06 | `POST /api/v1/panchayat/coaching-notes` — log coaching note for a staff member | 🔴 | P0 | |
| PH-07 | `GET /api/v1/panchayat/recruitment/pipeline` — candidate pipeline for open positions | 🔴 | P1 | |
| PH-08 | `POST /api/v1/panchayat/recruitment/candidates` — add candidate | 🔴 | P1 | |
| PH-09 | `GET /api/v1/panchayat/coverage-map` — village coverage heatmap data | 🔴 | P1 | |
| PH-10 | Implement AI coaching alert: flag staff with < 70% task completion for 3 days | 🔴 | P0 | |
| PH-11 | KPI ingestion: push panchayat-level aggregates to kpi_metrics | 🔴 | P0 | |

### Mobile — Panchayat Head Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| PH-12 | `app/(main)/index.tsx` — Panchayat dashboard: team stats, at-risk farmers, alerts | 🔴 | P0 | |
| PH-13 | `app/(main)/team/index.tsx` — village staff list with performance indicators | 🔴 | P0 | |
| PH-14 | `app/(main)/team/[id].tsx` — staff detail: scorecard, visits, tasks, coaching notes | 🔴 | P0 | |
| PH-15 | `app/(main)/farmers/index.tsx` — panchayat farmer list with risk badges | 🔴 | P0 | |
| PH-16 | `app/(main)/recruitment/index.tsx` — candidate pipeline | 🔴 | P1 | |
| PH-17 | `app/(main)/coverage/index.tsx` — village coverage map (Mapbox) | 🔴 | P1 | |

### Web (Lite) — Panchayat Head

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| PH-18 | `app/(dashboard)/panchayat/page.tsx` — panchayat overview dashboard | 🔴 | P1 | |
| PH-19 | `app/(dashboard)/panchayat/team/page.tsx` — team performance table | 🔴 | P1 | |

---

## Acceptance Criteria
- [ ] Dashboard loads team performance data in < 2 seconds
- [ ] At-risk farmer list updates daily from retention scoring
- [ ] Coaching alerts fire for underperforming staff within 24 hours
- [ ] Coverage map shows visited vs unvisited villages

---

## Dependencies
- VS tasks (Village Staff module)
- AI-13 (retention scoring)
- AI-10 (coaching alert logic)

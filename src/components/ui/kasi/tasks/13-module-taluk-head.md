# Module: Taluk Head

**Phase:** 2 | **Platform:** Android + Web
**Persona:** Manages multiple panchayat heads, owns taluk sales targets, forecasting, and escalation.
**Depends on:** Panchayat Head module, Phase 1 complete

---

## Core Principle
AI forecasts and flags. Taluk Head decides and drives.

---

## Task Tracker

### Backend — Taluk Head API

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| TH-01 | `GET /api/v1/taluk/dashboard` — panchayat rankings, sales vs target, retention overview | 🔴 | P0 | |
| TH-02 | `GET /api/v1/taluk/panchayats` — all panchayats with performance scores | 🔴 | P0 | |
| TH-03 | `GET /api/v1/taluk/panchayats/:id/performance` — panchayat drill-down | 🔴 | P0 | |
| TH-04 | `GET /api/v1/taluk/sales-forecast` — AI sales forecast for next 4 weeks | 🔴 | P0 | ±10% target |
| TH-05 | `GET /api/v1/taluk/at-risk-farmers` — high/critical risk farmers across taluk | 🔴 | P0 | |
| TH-06 | `GET /api/v1/taluk/coverage-gaps` — villages with no visits in last 14 days | 🔴 | P0 | |
| TH-07 | `POST /api/v1/taluk/escalations` — escalate issue to district head | 🔴 | P1 | |
| TH-08 | `GET /api/v1/taluk/retailer-performance` — retailer stock + conversion in taluk | 🔴 | P1 | |
| TH-09 | Implement sales forecasting model (scikit-learn, features: historical sales, crop cycle, season) | 🔴 | P0 | |
| TH-10 | Implement coverage gap detection Celery task | 🔴 | P0 | |
| TH-11 | KPI ingestion: push taluk-level aggregates | 🔴 | P0 | |

### Mobile — Taluk Head Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| TH-12 | `app/(main)/index.tsx` — Taluk dashboard: panchayat rankings, forecast, alerts | 🔴 | P0 | |
| TH-13 | `app/(main)/panchayats/index.tsx` — panchayat list with performance | 🔴 | P0 | |
| TH-14 | `app/(main)/panchayats/[id].tsx` — panchayat drill-down | 🔴 | P0 | |
| TH-15 | `app/(main)/forecast/index.tsx` — sales forecast chart | 🔴 | P0 | |
| TH-16 | `app/(main)/coverage/index.tsx` — coverage gap map | 🔴 | P1 | |

### Web — Taluk Head Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| TH-17 | `app/(dashboard)/taluk/page.tsx` — taluk command dashboard | 🔴 | P0 | |
| TH-18 | `app/(dashboard)/taluk/panchayats/page.tsx` — panchayat comparison table | 🔴 | P0 | |
| TH-19 | `app/(dashboard)/taluk/forecast/page.tsx` — forecast + actuals chart | 🔴 | P0 | |

---

## Acceptance Criteria
- [ ] Sales forecast generated weekly, within ±10% on 4-week horizon
- [ ] Coverage gap alerts fire within 24 hours of 14-day no-visit threshold
- [ ] Panchayat rankings update daily
- [ ] Taluk head cannot see data outside their taluk

---

## Dependencies
- PH tasks (Panchayat Head module)
- AI-09 (sales forecasting model)

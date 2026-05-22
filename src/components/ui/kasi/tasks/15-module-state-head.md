# Module: State Head

**Phase:** 2 | **Platform:** Web (primary) + Mobile view
**Persona:** State-level leader owning multi-district performance, partnerships, and impact storytelling.
**Depends on:** District Head module, Phase 1 complete

---

## Core Principle
AI = "Tell me what is happening and what should be done." State Head = "Make it happen through people."

---

## Task Tracker

### Backend — State Head API

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| SH-01 | `GET /api/v1/state/dashboard` — state command console: sales, farmer, retention, impact | 🔴 | P0 | |
| SH-02 | `GET /api/v1/state/districts` — all districts with performance rankings | 🔴 | P0 | |
| SH-03 | `GET /api/v1/state/districts/:id/performance` — district drill-down | 🔴 | P0 | |
| SH-04 | `GET /api/v1/state/sales-forecast` — state-level 4-week forecast (±8% target) | 🔴 | P0 | |
| SH-05 | `GET /api/v1/state/outliers` — top/bottom 10% districts weekly | 🔴 | P0 | |
| SH-06 | `GET /api/v1/state/land-regeneration` — acres treated, soil improvement index | 🔴 | P0 | |
| SH-07 | `GET /api/v1/state/hiring-pipeline` — state-wide open positions | 🔴 | P1 | |
| SH-08 | `POST /api/v1/state/reports/generate` — generate PDF/XLSX executive report | 🔴 | P0 | < 5 min generation |
| SH-09 | `GET /api/v1/state/reports/:id` — download generated report | 🔴 | P0 | Pre-signed S3 URL |
| SH-10 | Implement state-level sales forecasting (crop/seasonality features, ±8% target) | 🔴 | P0 | |
| SH-11 | Implement soil improvement indicator aggregation from R&D reports | 🔴 | P1 | Depends on R&D module |
| SH-12 | Implement attrition risk prediction for senior staff | 🔴 | P1 | Depends on HR module |
| SH-13 | Implement PDF report generation (WeasyPrint or ReportLab) | 🔴 | P0 | |
| SH-14 | KPI ingestion: push state-level aggregates | 🔴 | P0 | |

### Web — State Head Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| SH-15 | `app/(dashboard)/state/page.tsx` — State Command Console | 🔴 | P0 | |
| SH-16 | `app/(dashboard)/state/districts/page.tsx` — district rankings + heatmap | 🔴 | P0 | Mapbox choropleth |
| SH-17 | `app/(dashboard)/state/land-regeneration/page.tsx` — regeneration dashboard | 🔴 | P0 | |
| SH-18 | `app/(dashboard)/state/reports/page.tsx` — report generator + download | 🔴 | P0 | |
| SH-19 | `app/(dashboard)/state/hiring/page.tsx` — hiring pipeline across districts | 🔴 | P1 | |

### Data Models
```
RegenerationRecord: id, farmer_id, acres, baseline_soil, current_soil, improvement_index
ExecutiveReport: id, period, metrics, narrative, attachments[], generated_at, status
```

---

## Acceptance Criteria
- [ ] Executive PDF report generated in < 5 minutes
- [ ] State sales forecast within ±8% on 4-week horizon
- [ ] Outlier detection flags top/bottom 10% districts every Monday
- [ ] Land regeneration dashboard updates when R&D reports arrive
- [ ] State head cannot see data outside their state

---

## Dependencies
- DH tasks (District Head module)
- R&D module (soil improvement data) — can be stubbed initially

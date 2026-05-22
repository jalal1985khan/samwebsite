# Module: District Head

**Phase:** 2 | **Platform:** Web (primary) + Android
**Persona:** Owns district-level P&L, manages taluk heads, drives hiring and expansion.
**Depends on:** Taluk Head module, Phase 1 complete

---

## Core Principle
AI surfaces district-wide patterns and outliers. District Head allocates resources and drives accountability.

---

## Task Tracker

### Backend — District Head API

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| DH-01 | `GET /api/v1/district/dashboard` — taluk rankings, district sales vs target, farmer growth | 🔴 | P0 | |
| DH-02 | `GET /api/v1/district/taluks` — all taluks with performance scores | 🔴 | P0 | |
| DH-03 | `GET /api/v1/district/taluks/:id/performance` — taluk drill-down | 🔴 | P0 | |
| DH-04 | `GET /api/v1/district/sales-forecast` — district-level 4-week forecast | 🔴 | P0 | |
| DH-05 | `GET /api/v1/district/coverage-gaps` — taluks/panchayats with coverage issues | 🔴 | P0 | |
| DH-06 | `GET /api/v1/district/hiring-pipeline` — open positions + candidate status | 🔴 | P1 | |
| DH-07 | `GET /api/v1/district/retailer-network` — all retailers in district with performance | 🔴 | P1 | |
| DH-08 | `GET /api/v1/district/outliers` — AI-flagged top/bottom 10% taluks | 🔴 | P0 | Weekly |
| DH-09 | Implement district-level outlier detection (top/bottom 10% taluks by conversion) | 🔴 | P0 | Celery weekly task |
| DH-10 | KPI ingestion: push district-level aggregates | 🔴 | P0 | |

### Web — District Head Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| DH-11 | `app/(dashboard)/district/page.tsx` — district command dashboard | 🔴 | P0 | |
| DH-12 | `app/(dashboard)/district/taluks/page.tsx` — taluk comparison + rankings | 🔴 | P0 | |
| DH-13 | `app/(dashboard)/district/map/page.tsx` — district coverage heatmap (Mapbox) | 🔴 | P1 | |
| DH-14 | `app/(dashboard)/district/forecast/page.tsx` — forecast chart | 🔴 | P0 | |
| DH-15 | `app/(dashboard)/district/hiring/page.tsx` — hiring pipeline | 🔴 | P1 | |

### Mobile — District Head (View-only)

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| DH-16 | `app/(main)/index.tsx` — district summary dashboard | 🔴 | P1 | Read-only mobile view |
| DH-17 | `app/(main)/taluks/index.tsx` — taluk list with performance | 🔴 | P1 | |

---

## Acceptance Criteria
- [ ] Outlier detection flags top/bottom 10% taluks every Monday
- [ ] District dashboard loads in < 2 seconds
- [ ] Coverage gap map shows unvisited areas
- [ ] District head cannot see data outside their district

---

## Dependencies
- TH tasks (Taluk Head module)
- AI-09 (forecasting)

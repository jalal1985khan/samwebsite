# Phase 1 — KPI Pipeline & Basic Dashboards

**Phase:** 1 | **Week:** 15 | **Owner:** Data Engineer + Backend Engineer
**Stack:** FastAPI, PostgreSQL (kpi_metrics table), Celery, Redis, Recharts (frontend)

---

## Context
The KPI pipeline ingests metrics from all modules and aggregates them for dashboards.
Phase 1 scope: basic ingestion, aggregation, and a simple dashboard.
Advanced analytics (forecasting, anomaly detection) are Phase 2+.

---

## Task Tracker

### Backend — KPI Service

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| KPI-01 | Create `app/models/kpi.py` — KPIMetric SQLAlchemy model | 🔴 | P0 | |
| KPI-02 | Create `app/schemas/kpi.py` — KPIIngestRequest, KPIMetricResponse, DashboardResponse | 🔴 | P0 | |
| KPI-03 | Create `app/repositories/kpi_repository.py` — insert, aggregate, query by period | 🔴 | P0 | |
| KPI-04 | Create `app/services/kpi_service.py` — aggregation logic | 🔴 | P0 | |
| KPI-05 | `POST /api/v1/kpi/metrics` — ingest a metric data point | 🔴 | P0 | Called by all modules |
| KPI-06 | `GET /api/v1/kpi/metrics` — query metrics with filters: metric_name, entity_type, entity_id, period | 🔴 | P0 | |
| KPI-07 | `GET /api/v1/kpi/dashboard` — aggregated dashboard data for current user's scope | 🔴 | P0 | Scoped by role/location |
| KPI-08 | `GET /api/v1/kpi/reports/:type` — generate report (daily/weekly/monthly) | 🔴 | P1 | |
| KPI-09 | Implement Celery task: `aggregate_daily_kpis` — runs at midnight, aggregates previous day | 🔴 | P0 | |
| KPI-10 | Implement Celery task: `aggregate_weekly_kpis` — runs Sunday midnight | 🔴 | P0 | |
| KPI-11 | Implement Celery task: `aggregate_monthly_kpis` — runs 1st of month | 🔴 | P0 | |
| KPI-12 | Define Phase 1 metric names: farmers_onboarded, farmers_active, products_sold, calls_made | 🔴 | P0 | |
| KPI-13 | Implement KPI scope enforcement: state head sees all, taluk head sees taluk only | 🔴 | P0 | |
| KPI-14 | Set up Celery Beat scheduler for periodic aggregation tasks | 🔴 | P0 | |
| KPI-15 | Write unit tests for aggregation logic | 🔴 | P0 | |
| KPI-16 | Write integration tests for KPI endpoints | 🔴 | P0 | |

### Frontend — KPI Dashboard

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| KPI-17 | Create `hooks/useKPI.ts` — TanStack Query hooks for KPI API | 🔴 | P0 | |
| KPI-18 | `app/(dashboard)/kpi/page.tsx` — KPI overview page | 🔴 | P0 | |
| KPI-19 | Create `components/charts/KPICard.tsx` — metric card with value, target, trend | 🔴 | P0 | |
| KPI-20 | Create `components/charts/TrendLineChart.tsx` — daily/weekly trend | 🔴 | P0 | Recharts |
| KPI-21 | Create `components/charts/BarComparison.tsx` — compare entities (districts, taluks) | 🔴 | P1 | |
| KPI-22 | Implement date range picker for KPI filters | 🔴 | P0 | |
| KPI-23 | Implement KPI export to CSV/XLSX | 🔴 | P1 | |

---

## Phase 1 KPI Metrics (Minimum Set)
```
farmers_onboarded       — count, daily, by village/panchayat/taluk
farmers_active          — count, weekly, by region
products_sold           — count + value, daily, by product/region
calls_made              — count, daily, by agent
conversion_rate         — percentage, weekly, by region
retention_score_avg     — average, weekly, by region
```

---

## Acceptance Criteria
- [ ] Metric ingestion endpoint accepts data from any module
- [ ] Daily aggregation runs automatically at midnight
- [ ] Dashboard shows correct scoped data per role (taluk head sees only their taluk)
- [ ] Dashboard data freshness < 15 minutes for back-office, < 5 minutes for field roles
- [ ] KPI cards show value, target, and trend direction

---

## Dependencies
- DB-13 (kpi_metrics table)
- AUTH-03 (auth + scope enforcement)
- INF-14 (Celery + Redis)

## Blocks
- All module dashboards (Phase 2+)

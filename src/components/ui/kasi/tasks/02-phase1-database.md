# Phase 1 — Database Schema & Migrations

**Phase:** 1 | **Weeks:** 3–4 | **Owner:** Backend Lead + Data Engineer
**Stack:** PostgreSQL 15+, SQLAlchemy 2.0 (async), Alembic, MongoDB

---

## Context
Defines the entire relational schema for the core platform. All backend services depend on this.
Must be done before any API development begins. Schema changes after this point require Alembic migrations.

---

## Task Tracker

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| DB-01 | Set up Alembic migration framework in FastAPI project | 🔴 | P0 | `alembic init` + async config |
| DB-02 | Create `organizations` table + migration | 🔴 | P0 | Multi-tenant foundation |
| DB-03 | Create geographic hierarchy tables: `states`, `districts`, `taluks`, `panchayats`, `villages` | 🔴 | P0 | With PostGIS GEOGRAPHY columns |
| DB-04 | Enable PostGIS extension on RDS | 🔴 | P0 | Required for geo queries |
| DB-05 | Create `roles` table with permissions JSONB | 🔴 | P0 | |
| DB-06 | Create `users` table with location FK columns | 🔴 | P0 | One location FK per user |
| DB-07 | Create `farmers` table with all fields + GEOGRAPHY(POINT) | 🔴 | P0 | |
| DB-08 | Create `farmer_retention_scores` table | 🔴 | P0 | |
| DB-09 | Create `product_categories` table (self-referencing parent_id) | 🔴 | P0 | |
| DB-10 | Create `products` table | 🔴 | P0 | |
| DB-11 | Create `product_recommendations` table | 🔴 | P1 | |
| DB-12 | Create `audit_logs` table with monthly partitioning | 🔴 | P0 | PARTITION BY RANGE(created_at) |
| DB-13 | Create `kpi_metrics` table with period partitioning | 🔴 | P0 | PARTITION BY RANGE(period_start) |
| DB-14 | Create all indexes (see index list below) | 🔴 | P0 | |
| DB-15 | Enable Row-Level Security (RLS) on `farmers`, `users`, `audit_logs` | 🔴 | P0 | Filter by organization_id |
| DB-16 | Write RLS policies for each table | 🔴 | P0 | |
| DB-17 | Create MongoDB collections: `farmer_interactions`, `voice_notes`, `photos` | 🔴 | P0 | |
| DB-18 | Create MongoDB indexes (farmer_id, created_at) | 🔴 | P0 | |
| DB-19 | Write seed data script: default org, roles, geographic hierarchy (Karnataka pilot) | 🔴 | P0 | |
| DB-20 | Write seed data script: sample farmers (100 records for dev) | 🔴 | P1 | |
| DB-21 | Write seed data script: sample products and categories | 🔴 | P1 | |
| DB-22 | Set up database backup policy (daily snapshots, 30-day retention) | 🔴 | P0 | |
| DB-23 | Document all table schemas in a schema reference doc | 🔴 | P1 | |
| DB-24 | Performance test: bulk insert 10,000 farmers, verify index performance | 🔴 | P1 | |
| DB-25 | Set up TimescaleDB extension for KPI time-series (optional Phase 1) | 🔴 | P2 | Can defer to Phase 1 KPI sprint |

---

## Required Indexes
```sql
-- Farmers
idx_farmers_org          ON farmers(organization_id)
idx_farmers_village      ON farmers(village_id)
idx_farmers_phone        ON farmers(phone)
idx_farmers_status       ON farmers(status)
idx_farmers_gps          ON farmers USING GIST(gps_location)
idx_farmers_created      ON farmers(created_at)

-- Users
idx_users_org            ON users(organization_id)
idx_users_role           ON users(role_id)
idx_users_phone          ON users(phone)

-- Audit
idx_audit_org            ON audit_logs(organization_id)
idx_audit_user           ON audit_logs(user_id)
idx_audit_entity         ON audit_logs(entity_type, entity_id)
idx_audit_created        ON audit_logs(created_at)

-- KPI
idx_kpi_org              ON kpi_metrics(organization_id)
idx_kpi_name             ON kpi_metrics(metric_name)
idx_kpi_period           ON kpi_metrics(period_start, period_end)
idx_kpi_entity           ON kpi_metrics(entity_type, entity_id)
```

---

## Acceptance Criteria
- [ ] All migrations run cleanly from scratch: `alembic upgrade head`
- [ ] RLS policies verified: user from org A cannot query org B data
- [ ] PostGIS geo queries return correct nearby farmers within radius
- [ ] Audit log partitions created for current + next 12 months
- [ ] Seed data loads without errors, dev environment has realistic test data
- [ ] Bulk insert of 10,000 farmers completes in < 30 seconds
- [ ] All indexes confirmed via `EXPLAIN ANALYZE` on common queries

---

## Dependencies
- INF-04 (RDS provisioned)
- INF-06 (MongoDB provisioned)

## Blocks
- DB-03 (Auth API)
- DB-04 (Farmer API)
- DB-05 (Product API)

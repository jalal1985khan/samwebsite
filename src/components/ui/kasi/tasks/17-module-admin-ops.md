# Module: Admin & Operations

**Phase:** 3 | **Platform:** Web (primary) + Mobile, real-time dashboards
**Persona:** Admin Head and operations staff — field logistics, inventory, camps, assets, vendors, compliance, inter-department coordination.
**Depends on:** Phase 1 complete, Phase 2 field modules

---

## Core Principle
AI = Control Tower (monitoring, optimization, alerts). Admin Head = Ground Commander (execution, discipline, coordination).

---

## Task Tracker

### Backend — Admin & Ops API

#### Inventory Management

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ADM-01 | Create `app/models/admin.py` — Asset, InventoryLocation, StockLedger, Route, VendorScore, IncidentAlert models | 🔴 | P0 | |
| ADM-02 | Create `app/schemas/admin.py` — all Pydantic schemas | 🔴 | P0 | |
| ADM-03 | `GET /api/v1/admin/inventory` — multi-tier stock view: warehouse → taluk → dealer → village staff | 🔴 | P0 | |
| ADM-04 | `POST /api/v1/admin/inventory/transfer` — stock transfer between locations | 🔴 | P0 | |
| ADM-05 | `GET /api/v1/admin/inventory/stock-outs` — current and predicted stock-outs | 🔴 | P0 | |
| ADM-06 | Implement stock-out prediction model (fires 5+ days ahead, > 80% precision) | 🔴 | P0 | |
| ADM-07 | Implement reorder suggestion: auto-generate purchase order draft when stock < reorder_point | 🔴 | P0 | |

#### Route & Logistics

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ADM-08 | `GET /api/v1/admin/routes` — list planned routes for field staff | 🔴 | P0 | |
| ADM-09 | `POST /api/v1/admin/routes/optimize` — AI route optimization for a staff member's visit list | 🔴 | P0 | Mapbox Optimization API |
| ADM-10 | `GET /api/v1/admin/routes/:id/actual` — actual vs planned route comparison | 🔴 | P1 | |

#### Camp & Event Management

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ADM-11 | `GET /api/v1/admin/camps` — list camps/events | 🔴 | P0 | |
| ADM-12 | `POST /api/v1/admin/camps` — create camp event | 🔴 | P0 | |
| ADM-13 | `PUT /api/v1/admin/camps/:id/execute` — mark camp executed with attendance | 🔴 | P0 | |

#### Attendance & Discipline

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ADM-14 | `GET /api/v1/admin/attendance` — attendance records with discipline index | 🔴 | P0 | |
| ADM-15 | `POST /api/v1/admin/attendance` — log attendance | 🔴 | P0 | |
| ADM-16 | Implement fraud detection on attendance: flag GPS mismatch, duplicate check-ins | 🔴 | P0 | Anomalies flagged within 24h |
| ADM-17 | Implement expense claim fraud detection: flag outliers vs peer group | 🔴 | P0 | |

#### Asset Management

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ADM-18 | `GET /api/v1/admin/assets` — list assets (devices, SoilDoc kits, vehicles) | 🔴 | P0 | |
| ADM-19 | `POST /api/v1/admin/assets` — register asset | 🔴 | P0 | |
| ADM-20 | `PUT /api/v1/admin/assets/:id/assign` — assign asset to staff member | 🔴 | P0 | |
| ADM-21 | `PUT /api/v1/admin/assets/:id/return` — return asset | 🔴 | P0 | |

#### Vendor Management

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ADM-22 | `GET /api/v1/admin/vendors` — vendor list with scorecards | 🔴 | P0 | |
| ADM-23 | `POST /api/v1/admin/vendors` — add vendor | 🔴 | P0 | |
| ADM-24 | `PUT /api/v1/admin/vendors/:id/score` — update vendor score | 🔴 | P0 | |
| ADM-25 | Implement vendor scoring model: cost, quality, SLA compliance | 🔴 | P1 | |

#### Ops Control Room

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ADM-26 | `GET /api/v1/admin/ops-status` — live ops snapshot: alerts, stock-outs, attendance issues | 🔴 | P0 | Refreshes < 5 min |
| ADM-27 | `GET /api/v1/admin/alerts` — active incident alerts | 🔴 | P0 | |
| ADM-28 | `PUT /api/v1/admin/alerts/:id/resolve` — resolve alert | 🔴 | P0 | |
| ADM-29 | KPI ingestion: field_visit_completion, camp_execution_rate, stock_out_incidents, attendance_index | 🔴 | P0 | |

### Web — Admin Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ADM-30 | `app/(dashboard)/admin/page.tsx` — Ops Control Room (live map + alerts) | 🔴 | P0 | Mapbox + auto-refresh |
| ADM-31 | `app/(dashboard)/admin/inventory/page.tsx` — multi-tier inventory tracker | 🔴 | P0 | |
| ADM-32 | `app/(dashboard)/admin/routes/page.tsx` — route planner | 🔴 | P0 | |
| ADM-33 | `app/(dashboard)/admin/camps/page.tsx` — camp execution tracker | 🔴 | P0 | |
| ADM-34 | `app/(dashboard)/admin/attendance/page.tsx` — attendance + discipline index | 🔴 | P0 | |
| ADM-35 | `app/(dashboard)/admin/assets/page.tsx` — asset management | 🔴 | P0 | |
| ADM-36 | `app/(dashboard)/admin/vendors/page.tsx` — vendor scorecards | 🔴 | P0 | |
| ADM-37 | `app/(dashboard)/admin/alerts/page.tsx` — incident alert feed | 🔴 | P0 | |

### Mobile — Admin Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ADM-38 | `app/(main)/index.tsx` — ops summary: active alerts, stock-outs, attendance | 🔴 | P1 | |
| ADM-39 | `app/(main)/inventory/index.tsx` — stock levels | 🔴 | P1 | |
| ADM-40 | `app/(main)/alerts/index.tsx` — alert feed + resolve action | 🔴 | P1 | |

---

## Data Models
```
Asset:             id, type (device/kit/vehicle), owner_id, status, location, assigned_at
InventoryLocation: id, type (warehouse/taluk/dealer/staff), parent_id, name
StockLedger:       id, item_id, location_id, qty, transaction_type, timestamp
Route:             id, staff_id, date, stops[], planned_distance_km, actual_distance_km
VendorScore:       id, vendor_id, cost_score, quality_score, sla_score, overall, period
IncidentAlert:     id, type, severity, entity_id, description, status, resolved_at
```

---

## Acceptance Criteria
- [ ] Ops Control Room refreshes every 5 minutes without manual reload
- [ ] Stock-out prediction fires 5+ days ahead with > 80% precision
- [ ] Attendance fraud anomalies flagged within 24 hours
- [ ] Route optimization produces measurable reduction vs unoptimized baseline
- [ ] Alert resolution time tracked and reported

---

## Dependencies
- Phase 1 complete
- Phase 2 field modules (visit/attendance data)
- Accounts module (procurement, expenses)
- HR module (attendance)

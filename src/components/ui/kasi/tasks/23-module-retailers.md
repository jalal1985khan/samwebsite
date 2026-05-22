# Module: Supply Channel — Exclusive Retailers

**Phase:** 5 | **Platform:** Mobile (primary, tablet-friendly) + Back-office Web
**Persona:** Taluk-level exclusive retailers acting as Soil Health Advisors + Sales Closers.
**Depends on:** Phase 1 complete, Field modules (lead hand-off), Accounts module (invoicing), R&D module (soil reports)

---

## Core Principle
Retailers must behave like Soil Health Advisors + Sales Closers, not shopkeepers.

---

## Task Tracker

### Backend — Retailer API

#### Retailer Management

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RET-01 | Create `app/models/retailer.py` — Retailer, RetailerStock, LeadAssignment, Sale models | 🔴 | P0 | |
| RET-02 | Create `app/schemas/retailer.py` — all Pydantic schemas | 🔴 | P0 | |
| RET-03 | `GET /api/v1/retailers` — list retailers (district/taluk scoped) | 🔴 | P0 | |
| RET-04 | `POST /api/v1/retailers` — onboard retailer | 🔴 | P0 | |
| RET-05 | `GET /api/v1/retailers/:id` — retailer detail + scorecard | 🔴 | P0 | |
| RET-06 | `GET /api/v1/retailers/:id/scorecard` — AI-generated retailer scorecard | 🔴 | P0 | |

#### Inventory & Stock Management

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RET-07 | `GET /api/v1/retailers/:id/stock` — current stock levels per product | 🔴 | P0 | |
| RET-08 | `PUT /api/v1/retailers/:id/stock` — update stock (receive delivery) | 🔴 | P0 | |
| RET-09 | `GET /api/v1/retailers/:id/stock/reorder-recommendations` — AI reorder suggestions | 🔴 | P0 | |
| RET-10 | Implement stock-out prediction per retailer (fires 5+ days ahead) | 🔴 | P0 | |
| RET-11 | Implement reorder optimization: suggest qty + timing based on sales velocity | 🔴 | P0 | |
| RET-12 | `GET /api/v1/retailers/:id/stock/alerts` — current stock-out and near-stock-out alerts | 🔴 | P0 | |

#### Lead Inbox

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RET-13 | `GET /api/v1/retailers/:id/leads` — inbound leads from field staff | 🔴 | P0 | With farmer context |
| RET-14 | `PUT /api/v1/retailers/:id/leads/:lead_id/accept` — accept lead | 🔴 | P0 | |
| RET-15 | `PUT /api/v1/retailers/:id/leads/:lead_id/convert` — mark lead converted (sale made) | 🔴 | P0 | |
| RET-16 | `PUT /api/v1/retailers/:id/leads/:lead_id/reject` — reject lead with reason | 🔴 | P0 | |
| RET-17 | Implement lead SLA tracking: flag leads not responded to within configurable hours | 🔴 | P0 | |
| RET-18 | Implement lead prioritization: sort by conversion probability | 🔴 | P0 | |
| RET-19 | Integration: receive leads from Village/Panchayat/Taluk field modules | 🔴 | P0 | |

#### Sale / Invoice Capture

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RET-20 | `POST /api/v1/retailers/:id/sales` — record sale (walk-in or lead-referred) | 🔴 | P0 | Linked to farmer profile |
| RET-21 | `GET /api/v1/retailers/:id/sales` — sales history | 🔴 | P0 | |
| RET-22 | `GET /api/v1/retailers/:id/sales/:sale_id` — sale detail + invoice | 🔴 | P0 | |
| RET-23 | Integration: push sale data to Accounts module (invoicing + commission) | 🔴 | P0 | |
| RET-24 | Implement product + dosage recommendation at point of sale (based on farmer soil report) | 🔴 | P0 | |

#### Repeat Purchase Tracker

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RET-25 | `GET /api/v1/retailers/:id/repeat-tracker` — farmers due for reorder | 🔴 | P0 | Based on purchase history + crop cycle |
| RET-26 | Implement repeat purchase prediction: flag farmers likely to reorder in next 14 days | 🔴 | P0 | |

#### Joint Activity Calendar

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RET-27 | `GET /api/v1/retailers/:id/calendar` — joint activities with Taluk/Panchayat staff | 🔴 | P0 | |
| RET-28 | `POST /api/v1/retailers/:id/calendar` — create joint activity (camp, demo, meeting) | 🔴 | P0 | |
| RET-29 | `PUT /api/v1/retailers/:id/calendar/:id/complete` — mark activity done | 🔴 | P0 | |

#### Credit & Payments

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RET-30 | `GET /api/v1/retailers/:id/credit` — credit limit, outstanding, payment history | 🔴 | P0 | |
| RET-31 | `POST /api/v1/retailers/:id/payments` — record payment | 🔴 | P0 | |
| RET-32 | Integration: sync credit/payment data with Accounts module | 🔴 | P0 | |

#### KPI & Integrations

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RET-33 | KPI ingestion: stock_out_incidents, monthly_sales_vs_target, lead_conversion_rate, repeat_purchase_rate | 🔴 | P0 | |
| RET-34 | Integration: WhatsApp/SMS for farmer communication (order confirmation, reorder nudge) | 🔴 | P0 | |
| RET-35 | Integration: R&D module for soil reports (used in product recommendation) | 🔴 | P0 | |

### Mobile — Retailer App (Primary)

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RET-36 | `app/(main)/index.tsx` — Retailer Home: today's leads, walk-ins, sales target progress | 🔴 | P0 | |
| RET-37 | `app/(main)/inventory/index.tsx` — stock levels + reorder recommendations | 🔴 | P0 | |
| RET-38 | `app/(main)/leads/index.tsx` — lead inbox with SLA countdown | 🔴 | P0 | |
| RET-39 | `app/(main)/leads/[id].tsx` — lead detail + farmer context + accept/convert/reject | 🔴 | P0 | |
| RET-40 | `app/(main)/sales/new.tsx` — record sale (walk-in or lead) | 🔴 | P0 | Product recommendation shown |
| RET-41 | `app/(main)/sales/index.tsx` — sales history | 🔴 | P0 | |
| RET-42 | `app/(main)/repeat/index.tsx` — repeat purchase tracker | 🔴 | P0 | |
| RET-43 | `app/(main)/calendar/index.tsx` — joint activity calendar | 🔴 | P0 | |
| RET-44 | `app/(main)/credit/index.tsx` — credit & payments | 🔴 | P0 | |
| RET-45 | Implement offline support for lead inbox and sale capture | 🔴 | P0 | WatermelonDB |

### Web — Retailer Back-office

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RET-46 | `app/(dashboard)/retailers/page.tsx` — retailer network overview (dealer management) | 🔴 | P0 | |
| RET-47 | `app/(dashboard)/retailers/[id]/page.tsx` — retailer detail + scorecard | 🔴 | P0 | |
| RET-48 | `app/(dashboard)/retailers/[id]/stock/page.tsx` — stock management | 🔴 | P0 | |
| RET-49 | `app/(dashboard)/retailers/[id]/leads/page.tsx` — lead assignment + SLA tracking | 🔴 | P0 | |
| RET-50 | `app/(dashboard)/retailers/[id]/sales/page.tsx` — sales history | 🔴 | P0 | |

---

## Data Models
```
Retailer:        id, taluk_id, owner_name, phone, status, credit_limit, onboarded_at
RetailerStock:   id, retailer_id, product_id, qty, reorder_point, last_updated
LeadAssignment:  id, lead_id, retailer_id, assigned_by, assigned_at, sla_deadline, status
Sale:            id, retailer_id, farmer_id, products[], total_amount, source (walkin/lead), invoice_id
```

---

## Acceptance Criteria
- [ ] Zero stock-out on fast-moving SKUs in pilot for 30-day period
- [ ] Lead SLA response ≤ configurable hours (default: 4 hours)
- [ ] Conversion on field leads ≥ 80%
- [ ] Repeat purchase rate ≥ 60% on tracked cohort
- [ ] Product recommendation shown at point of sale for every farmer with a soil report
- [ ] Retailer scorecard updates weekly

---

## Dependencies
- Phase 1 complete
- Field modules (Village/Panchayat/Taluk) for lead hand-off
- Accounts module (invoicing, credit, payments)
- R&D module (soil reports for product recommendation)
- Admin module (inventory sync)

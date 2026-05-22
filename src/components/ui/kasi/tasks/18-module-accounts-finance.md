# Module: Accounts & Finance

**Phase:** 3 | **Platform:** Web (primary) + Mobile
**Persona:** Accounts Head and finance staff — collections, commissions, payroll feeds, inventory value, reporting, compliance.
**Depends on:** Phase 1 complete, Phase 2 field modules (sales/KPI feeds), HR module, Admin module

---

## Core Principle
Finance should act as a growth enabler, not a blocker. AI automates commission, predicts delays, and flags risk.

---

## Task Tracker

### Backend — Accounts & Finance API

#### Invoicing & Collections

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ACC-01 | Create `app/models/accounts.py` — Invoice, Receipt, Payment, CommissionRule, CommissionLineItem, DealerReceivable, Expense, Budget, FinancialPeriod, FraudAlert models | 🔴 | P0 | |
| ACC-02 | Create `app/schemas/accounts.py` — all Pydantic schemas | 🔴 | P0 | |
| ACC-03 | `GET /api/v1/accounts/invoices` — list invoices with filters | 🔴 | P0 | |
| ACC-04 | `POST /api/v1/accounts/invoices` — create invoice | 🔴 | P0 | |
| ACC-05 | `GET /api/v1/accounts/invoices/:id` — invoice detail | 🔴 | P0 | |
| ACC-06 | `POST /api/v1/accounts/invoices/:id/payment` — record payment | 🔴 | P0 | |
| ACC-07 | `GET /api/v1/accounts/collections/dashboard` — revenue, collection efficiency, receivables | 🔴 | P0 | |
| ACC-08 | Implement double-entry integrity check on all transactions | 🔴 | P0 | Non-negotiable |
| ACC-09 | Implement period lock: prevent edits to closed financial periods | 🔴 | P0 | |

#### Commission Engine

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ACC-10 | `GET /api/v1/accounts/commission/rules` — list commission rules | 🔴 | P0 | |
| ACC-11 | `POST /api/v1/accounts/commission/rules` — create/update rule | 🔴 | P0 | |
| ACC-12 | `POST /api/v1/accounts/commission/run` — trigger commission computation for a period | 🔴 | P0 | |
| ACC-13 | `GET /api/v1/accounts/commission/runs/:id` — run detail with line items | 🔴 | P0 | |
| ACC-14 | `POST /api/v1/accounts/commission/runs/:id/dispute` — raise dispute on a line item | 🔴 | P0 | |
| ACC-15 | Implement commission auto-calculation from KPI + sales data (target: ≥ 99% accuracy) | 🔴 | P0 | |
| ACC-16 | Implement commission disbursement TAT tracking (target: ≤ 3–5 days from KPI close) | 🔴 | P0 | |

#### Dealer Receivables

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ACC-17 | `GET /api/v1/accounts/receivables` — dealer receivables with aging | 🔴 | P0 | |
| ACC-18 | Implement receivable delay prediction model (dealer payment probability) | 🔴 | P0 | |
| ACC-19 | `GET /api/v1/accounts/receivables/at-risk` — dealers predicted to delay | 🔴 | P0 | |

#### Cost & Profitability

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ACC-20 | `GET /api/v1/accounts/costs` — cost breakdown: per farmer, campaign, product, department | 🔴 | P0 | |
| ACC-21 | `GET /api/v1/accounts/profitability` — gross margin per product | 🔴 | P0 | |
| ACC-22 | `GET /api/v1/accounts/budgets` — budget vs actuals | 🔴 | P1 | |

#### GST Workspace

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ACC-23 | `GET /api/v1/accounts/gst/returns` — list GST return periods | 🔴 | P0 | |
| ACC-24 | `POST /api/v1/accounts/gst/returns/:period/prepare` — auto-prepare GST return from invoices | 🔴 | P0 | |
| ACC-25 | `POST /api/v1/accounts/gst/returns/:period/file` — mark as filed (GSTN integration) | 🔴 | P1 | GSTN API |
| ACC-26 | Implement GSTN portal integration for return filing | 🔴 | P1 | |

#### Fraud & Anomaly

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ACC-27 | Implement fraud detection on financial entries (outlier amounts, duplicate invoices) | 🔴 | P0 | |
| ACC-28 | `GET /api/v1/accounts/fraud-alerts` — active fraud alerts | 🔴 | P0 | |
| ACC-29 | Implement price and margin optimization suggestions | 🔴 | P2 | |

#### Integrations & KPI

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ACC-30 | Integration: receive payroll data from HR module | 🔴 | P0 | |
| ACC-31 | Integration: receive procurement/expense data from Admin module | 🔴 | P0 | |
| ACC-32 | Integration: receive dealer transaction data from Retailer module | 🔴 | P0 | |
| ACC-33 | Integration: Banking API for commission/payroll disbursement | 🔴 | P1 | |
| ACC-34 | KPI ingestion: revenue_collected, collection_efficiency, commission_accuracy, monthly_close_days | 🔴 | P0 | |

### Web — Accounts Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ACC-35 | `app/(dashboard)/accounts/page.tsx` — Finance Command Center | 🔴 | P0 | |
| ACC-36 | `app/(dashboard)/accounts/collections/page.tsx` — collections dashboard | 🔴 | P0 | |
| ACC-37 | `app/(dashboard)/accounts/commission/page.tsx` — commission engine | 🔴 | P0 | |
| ACC-38 | `app/(dashboard)/accounts/commission/[id]/page.tsx` — run detail + disputes | 🔴 | P0 | |
| ACC-39 | `app/(dashboard)/accounts/receivables/page.tsx` — dealer receivables + aging | 🔴 | P0 | |
| ACC-40 | `app/(dashboard)/accounts/costs/page.tsx` — cost & profitability | 🔴 | P0 | |
| ACC-41 | `app/(dashboard)/accounts/gst/page.tsx` — GST workspace | 🔴 | P0 | |
| ACC-42 | `app/(dashboard)/accounts/fraud/page.tsx` — fraud & anomaly feed | 🔴 | P0 | |

### Mobile — Accounts Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| ACC-43 | `app/(main)/index.tsx` — finance summary: revenue, pending commissions, alerts | 🔴 | P1 | |
| ACC-44 | `app/(main)/commission/index.tsx` — commission run status | 🔴 | P1 | |

---

## Non-Functional Requirements
- Double-entry integrity enforced at DB level (triggers or application layer)
- Period locks prevent any edits to closed months
- Multi-entity, multi-currency, multi-GST registration ready
- Full approval workflow and audit trail on all financial transactions

---

## Acceptance Criteria
- [ ] Commission accuracy ≥ 99% on pilot runs (verified against manual calculation)
- [ ] Commission disbursement TAT ≤ 3–5 days from KPI close
- [ ] Monthly books closed within 5 working days
- [ ] GST returns auto-prepared with reviewed-and-filed workflow
- [ ] Fraud alerts generated within 24 hours of anomaly detection
- [ ] Double-entry integrity: zero unbalanced transactions in pilot

---

## Dependencies
- Phase 1 complete
- Phase 2 field modules (sales + KPI data)
- HR module (payroll feeds)
- Admin module (procurement, expenses)
- Retailer module (dealer transactions)

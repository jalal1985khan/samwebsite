# Module: HR

**Phase:** 3 | **Platform:** Web (primary) + Mobile
**Persona:** HR Head and HR operations staff — recruitment, training, performance, incentives, retention, leadership development.
**Depends on:** Phase 1 complete, Field modules (Phase 2) for KPI feeds

---

## Core Principle
AI = Brain (analysis, prediction, automation). HR Head = Decision Maker (judgement, people, execution).

---

## Task Tracker

### Backend — HR API

#### Recruitment

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| HR-01 | Create `app/models/hr.py` — Candidate, Employee, TrainingPlan, TrainingCompletion, Scorecard, Payroll, AttritionRisk models | 🔴 | P0 | |
| HR-02 | Create `app/schemas/hr.py` — all Pydantic schemas | 🔴 | P0 | |
| HR-03 | `POST /api/v1/hr/candidates` — add candidate to pipeline | 🔴 | P0 | |
| HR-04 | `GET /api/v1/hr/candidates` — list with filters: stage, role, region | 🔴 | P0 | |
| HR-05 | `GET /api/v1/hr/candidates/:id` — candidate detail + scores | 🔴 | P0 | |
| HR-06 | `PUT /api/v1/hr/candidates/:id/stage` — advance/reject candidate | 🔴 | P0 | intake→screening→scoring→field_test→hire→deploy |
| HR-07 | `POST /api/v1/hr/candidates/:id/score` — submit 6-parameter score | 🔴 | P0 | communication, sales, energy, initiative, discipline, local_trust |
| HR-08 | Implement AI candidate ranking: weighted 6-parameter score → ranked shortlist | 🔴 | P0 | |
| HR-09 | `POST /api/v1/hr/employees` — onboard hired candidate as employee | 🔴 | P0 | |
| HR-10 | `GET /api/v1/hr/employees` — list employees with filters | 🔴 | P0 | |
| HR-11 | `GET /api/v1/hr/employees/:id` — employee detail | 🔴 | P0 | |

#### Training

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| HR-12 | `GET /api/v1/hr/training/plans` — list training plans by role | 🔴 | P0 | |
| HR-13 | `POST /api/v1/hr/training/plans` — create training plan | 🔴 | P0 | |
| HR-14 | `GET /api/v1/hr/employees/:id/training` — employee training progress | 🔴 | P0 | |
| HR-15 | `POST /api/v1/hr/employees/:id/training/complete` — mark module complete | 🔴 | P0 | |
| HR-16 | Implement AI training personalization: recommend modules based on weak KPIs | 🔴 | P1 | |

#### Performance

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| HR-17 | `GET /api/v1/hr/employees/:id/scorecard` — current KPI scorecard | 🔴 | P0 | |
| HR-18 | `POST /api/v1/hr/employees/:id/scorecard` — submit review | 🔴 | P0 | |
| HR-19 | `POST /api/v1/hr/employees/:id/pip` — initiate Performance Improvement Plan | 🔴 | P1 | |
| HR-20 | Implement Celery task: refresh all employee scorecards weekly | 🔴 | P0 | |

#### Payroll & Commission

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| HR-21 | `GET /api/v1/hr/payroll` — list payroll runs | 🔴 | P0 | |
| HR-22 | `POST /api/v1/hr/payroll/run` — trigger payroll computation for a period | 🔴 | P0 | |
| HR-23 | `GET /api/v1/hr/payroll/:id` — payroll run detail with line items | 🔴 | P0 | |
| HR-24 | `POST /api/v1/hr/payroll/:id/approve` — approve payroll run | 🔴 | P0 | |
| HR-25 | Implement commission auto-calculation from KPI data (target: < 0.5% error) | 🔴 | P0 | |

#### Attrition & Retention

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| HR-26 | Implement attrition risk model (features: performance, attendance, engagement, commission delta) | 🔴 | P0 | >70% precision, fires 30 days ahead |
| HR-27 | `GET /api/v1/hr/attrition-risks` — list at-risk employees | 🔴 | P0 | |
| HR-28 | Implement HiPo (high-potential) identification from behavior + performance data | 🔴 | P1 | |
| HR-29 | `GET /api/v1/hr/leadership-pipeline` — HiPo employees | 🔴 | P1 | |
| HR-30 | Celery task: run attrition model nightly | 🔴 | P0 | |

#### KPI & Integrations

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| HR-31 | KPI ingestion: time_to_hire, training_completion_rate, attrition_rate, payroll_accuracy | 🔴 | P0 | |
| HR-32 | Integration: push payroll data to Accounts module | 🔴 | P0 | |
| HR-33 | Integration: pull attendance data from Admin module | 🔴 | P0 | |
| HR-34 | Integration: government compliance exports (PF/ESI/TDS) | 🔴 | P1 | CSV/PDF |

### Web — HR Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| HR-35 | `app/(dashboard)/hr/page.tsx` — HR Command Center | 🔴 | P0 | |
| HR-36 | `app/(dashboard)/hr/recruitment/page.tsx` — candidate pipeline (Kanban board) | 🔴 | P0 | |
| HR-37 | `app/(dashboard)/hr/recruitment/[id]/page.tsx` — candidate detail + scoring | 🔴 | P0 | |
| HR-38 | `app/(dashboard)/hr/employees/page.tsx` — employee list | 🔴 | P0 | |
| HR-39 | `app/(dashboard)/hr/employees/[id]/page.tsx` — employee detail + scorecard | 🔴 | P0 | |
| HR-40 | `app/(dashboard)/hr/training/page.tsx` — training cockpit | 🔴 | P0 | |
| HR-41 | `app/(dashboard)/hr/payroll/page.tsx` — payroll runs list | 🔴 | P0 | |
| HR-42 | `app/(dashboard)/hr/payroll/[id]/page.tsx` — payroll run detail | 🔴 | P0 | |
| HR-43 | `app/(dashboard)/hr/attrition/page.tsx` — attrition risk dashboard | 🔴 | P0 | |
| HR-44 | `app/(dashboard)/hr/leadership/page.tsx` — HiPo pipeline | 🔴 | P1 | |

### Mobile — HR Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| HR-45 | `app/(main)/index.tsx` — HR summary: open positions, at-risk staff, pending payroll | 🔴 | P1 | |
| HR-46 | `app/(main)/recruitment/index.tsx` — candidate pipeline (mobile view) | 🔴 | P1 | |
| HR-47 | `app/(main)/employees/index.tsx` — employee list | 🔴 | P1 | |

---

## Data Models
```
Employee:           id, role, region_assignment, hire_date, status, attributes{}
Candidate:          id, source, role_applied, scores{}, stage, created_at
TrainingPlan:       id, role, modules[], estimated_hours
TrainingCompletion: id, employee_id, plan_id, module_id, completed_at, score
Scorecard:          id, employee_id, period, kpis{}, rating, reviewer_id
Payroll:            id, employee_id, period, base, commission, incentives, deductions, net, status
AttritionRisk:      id, employee_id, score, risk_level, factors{}, computed_at
```

---

## Acceptance Criteria
- [ ] Median time to hire for field roles < 10 days (tracked via pipeline timestamps)
- [ ] Payroll runs with < 0.5% error on KPI-linked commission components
- [ ] Attrition predictions fire 30 days ahead with > 70% precision on pilot cohort
- [ ] Every active employee has a scorecard refreshed at least weekly
- [ ] Training completion rate visible per employee and per role

---

## Dependencies
- Phase 1 complete
- Phase 2 field modules (KPI feeds for scorecards)
- Admin module (attendance data)
- Accounts module (payroll disbursement)

# Module: R&D Field & Lab

**Phase:** 4 | **Platform:** Mobile-first (offline) for field; Web for lab
**Persona:** Field R&D staff collecting soil samples and running trials; lab/data staff processing reports.
**Depends on:** Phase 1 complete, Farmer Master, Village Staff module (for farmer context)

---

## Core Principle
R&D staff = Ground execution + truth. AI = Intelligence + speed + scale.

---

## Task Tracker

### Backend — R&D API

#### Sample Collection

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RD-01 | Create `app/models/rd.py` — Sample, SoilTest, Trial, TrialObservation, CaseStudy models | 🔴 | P0 | |
| RD-02 | Create `app/schemas/rd.py` — all Pydantic schemas | 🔴 | P0 | |
| RD-03 | `GET /api/v1/rd/sampling/priority-list` — AI-prioritized farmer list for today's sampling | 🔴 | P0 | |
| RD-04 | `POST /api/v1/rd/samples` — create sample (GPS, photos, labels, barcode/QR) | 🔴 | P0 | Capture in < 60 sec target |
| RD-05 | `GET /api/v1/rd/samples` — list samples with filters: status, lab, date | 🔴 | P0 | |
| RD-06 | `GET /api/v1/rd/samples/:id` — sample detail | 🔴 | P0 | |
| RD-07 | `PUT /api/v1/rd/samples/:id/dispatch` — mark sample dispatched to lab | 🔴 | P0 | |
| RD-08 | `POST /api/v1/rd/samples/:id/lab-results` — upload lab results (JSON or CSV) | 🔴 | P0 | |

#### Soil Test & Report Generation

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RD-09 | `POST /api/v1/rd/soil-tests/:id/generate-report` — trigger AI report generation | 🔴 | P0 | Target: < 10% manual edits |
| RD-10 | `GET /api/v1/rd/soil-tests/:id/report` — get generated report (PDF pre-signed URL) | 🔴 | P0 | |
| RD-11 | Implement AI report generator: LLM + structured lab data → formatted PDF report | 🔴 | P0 | |
| RD-12 | Implement report turnaround time tracking (target: ≤ 5 days from sample dispatch) | 🔴 | P0 | |
| RD-13 | `POST /api/v1/rd/soil-tests/:id/share` — share report with farmer (WhatsApp/SMS) | 🔴 | P0 | |

#### Trial Management

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RD-14 | `POST /api/v1/rd/trials` — create trial (farmer, plots: control vs test, crop, start date) | 🔴 | P0 | |
| RD-15 | `GET /api/v1/rd/trials` — list trials with filters | 🔴 | P0 | |
| RD-16 | `GET /api/v1/rd/trials/:id` — trial detail with observations | 🔴 | P0 | |
| RD-17 | `POST /api/v1/rd/trials/:id/observations` — log observation (photos, notes, metrics) | 🔴 | P0 | |
| RD-18 | `PUT /api/v1/rd/trials/:id/complete` — mark trial complete with yield data | 🔴 | P0 | |

#### Before/After Comparison

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RD-19 | `GET /api/v1/rd/farmers/:id/before-after` — before/after soil metrics comparison | 🔴 | P0 | |
| RD-20 | Implement before/after image comparison engine (AI visual diff) | 🔴 | P1 | |
| RD-21 | Implement soil improvement index calculation (SOC%, NPK, pH delta) | 🔴 | P0 | |

#### Case Study & Content Generation

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RD-22 | `POST /api/v1/rd/case-studies/generate` — LLM generates case study from trial + soil data | 🔴 | P0 | ≥ 5/month/region target |
| RD-23 | `POST /api/v1/rd/video-scripts/generate` — LLM generates video script from field data | 🔴 | P0 | ≥ 10/month/region target |
| RD-24 | `GET /api/v1/rd/case-studies` — list generated case studies | 🔴 | P0 | |
| RD-25 | Integration: push case studies + video scripts to Marketing Content module | 🔴 | P0 | |

#### Data Quality & AI

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RD-26 | Implement anomaly detection on soil data (outlier NPK values, impossible pH) | 🔴 | P0 | |
| RD-27 | `GET /api/v1/rd/data-quality` — data quality panel: missing fields, outliers | 🔴 | P0 | |
| RD-28 | Implement conversion probability post-report (likelihood farmer buys after seeing report) | 🔴 | P1 | |
| RD-29 | KPI ingestion: soil_tests_per_month, report_turnaround_days, trial_completion_rate, cases_generated | 🔴 | P0 | |

### Mobile — R&D Field Screens (Offline-first)

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RD-30 | `app/(main)/index.tsx` — R&D field dashboard: today's priority list, pending samples | 🔴 | P0 | |
| RD-31 | `app/(main)/sampling/new.tsx` — sample collection screen (GPS + photo + barcode in < 60 sec) | 🔴 | P0 | |
| RD-32 | `app/(main)/sampling/index.tsx` — sample list with sync status | 🔴 | P0 | |
| RD-33 | `app/(main)/trials/index.tsx` — trial list | 🔴 | P0 | |
| RD-34 | `app/(main)/trials/[id]/observe.tsx` — log observation (photos + metrics) | 🔴 | P0 | |
| RD-35 | Add WatermelonDB models: Sample, Trial, TrialObservation | 🔴 | P0 | |
| RD-36 | Implement barcode/QR scanner for sample labeling (Expo Camera) | 🔴 | P0 | |

### Web — R&D Lab Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| RD-37 | `app/(dashboard)/rd/page.tsx` — R&D lab dashboard | 🔴 | P0 | |
| RD-38 | `app/(dashboard)/rd/samples/page.tsx` — sample tracker | 🔴 | P0 | |
| RD-39 | `app/(dashboard)/rd/samples/[id]/page.tsx` — sample detail + lab results upload | 🔴 | P0 | |
| RD-40 | `app/(dashboard)/rd/trials/page.tsx` — trial management | 🔴 | P0 | |
| RD-41 | `app/(dashboard)/rd/before-after/page.tsx` — before/after comparison engine | 🔴 | P0 | |
| RD-42 | `app/(dashboard)/rd/reports/page.tsx` — report generator | 🔴 | P0 | |
| RD-43 | `app/(dashboard)/rd/case-studies/page.tsx` — case study builder | 🔴 | P0 | |
| RD-44 | `app/(dashboard)/rd/data-quality/page.tsx` — data quality panel | 🔴 | P0 | |

---

## Data Models
```
Sample:           id, farmer_id, gps, photos[], labels{}, barcode, status, lab_id, dispatched_at
SoilTest:         id, sample_id, results_json, generated_report_url, turnaround_days
Trial:            id, farmer_id, plots[], crop, start_date, end_date, status
TrialObservation: id, trial_id, date, photos[], notes, metrics{}, crop_stage
CaseStudy:        id, farmer_id, before{}, after{}, narrative, media[], publish_status
```

---

## Acceptance Criteria
- [ ] Sample collection screen completes in < 60 seconds (GPS + photo + label)
- [ ] Report generated in < 5 days from sample dispatch (tracked via timestamps)
- [ ] AI report requires < 10% manual edits on pilot batch
- [ ] ≥ 5 case studies + ≥ 10 video scripts generated per region per month
- [ ] Before/after comparison completion rate ≥ 80%
- [ ] Data quality panel flags 100% of outlier soil values

---

## Dependencies
- Phase 1 complete (Farmer Master, S3, AI service)
- Village Staff module (farmer visit context)
- Marketing Content module (case study hand-off)

# Module: Marketing Command

**Phase:** 4 | **Platform:** Web (primary) + Mobile view
**Persona:** Marketing Lead and team — app growth, social campaigns, lead generation, CPL tracking, retention, telecalling coordination.
**Depends on:** Phase 1 complete, Farmer Master, Telecalling module, Field modules (lead hand-off)

---

## Core Principle
AI = Decision Support + Automation Engine. Marketing = Execution + Human Intelligence + Trust Builder.

---

## Task Tracker

### Backend — Marketing Command API

#### Campaign Management

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MKT-01 | Create `app/models/marketing.py` — Campaign, Lead, ContentAsset, CalendarItem models | 🔴 | P0 | |
| MKT-02 | Create `app/schemas/marketing.py` — all Pydantic schemas | 🔴 | P0 | |
| MKT-03 | `GET /api/v1/marketing/campaigns` — list campaigns with filters | 🔴 | P0 | |
| MKT-04 | `POST /api/v1/marketing/campaigns` — create campaign (channel, audience, budget, schedule, creatives[]) | 🔴 | P0 | |
| MKT-05 | `GET /api/v1/marketing/campaigns/:id` — campaign detail + KPIs | 🔴 | P0 | |
| MKT-06 | `PUT /api/v1/marketing/campaigns/:id` — update campaign | 🔴 | P0 | |
| MKT-07 | `GET /api/v1/marketing/campaigns/recommendations` — AI campaign recommendations ("Run X in Village Y") | 🔴 | P0 | |
| MKT-08 | Implement campaign recommendation engine: score villages by lead potential + ROI estimate | 🔴 | P0 | |

#### Lead Management

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MKT-09 | `GET /api/v1/marketing/leads` — lead dashboard: source, score, stage, owner, conversion | 🔴 | P0 | |
| MKT-10 | `POST /api/v1/marketing/leads` — create lead | 🔴 | P0 | |
| MKT-11 | `PUT /api/v1/marketing/leads/:id/assign` — assign lead to telecalling/field | 🔴 | P0 | |
| MKT-12 | `GET /api/v1/marketing/leads/:id` — lead detail | 🔴 | P0 | |
| MKT-13 | Implement lead scoring model (features: source, engagement, profile completeness, geo) | 🔴 | P0 | |
| MKT-14 | Implement farmer segmentation: high-value, at-risk, early-adopter | 🔴 | P0 | |

#### CPL & ROI Tracking

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MKT-15 | `GET /api/v1/marketing/cpl` — CPL per channel per campaign (daily) | 🔴 | P0 | |
| MKT-16 | `GET /api/v1/marketing/roi` — ROI per campaign | 🔴 | P0 | |
| MKT-17 | Implement CPL anomaly detection: flag channels with sudden CPL spike | 🔴 | P0 | |

#### Retention Campaigns

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MKT-18 | `GET /api/v1/marketing/retention/campaigns` — active retention flows | 🔴 | P0 | |
| MKT-19 | `POST /api/v1/marketing/retention/campaigns` — create retention flow | 🔴 | P0 | |
| MKT-20 | Implement retention flow trigger: auto-enroll at-risk farmers into WhatsApp nudge sequence | 🔴 | P0 | |
| MKT-21 | Integration: WhatsApp Business API for retention nudges | 🔴 | P0 | |

#### Marketing Calendar

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MKT-22 | `GET /api/v1/marketing/calendar` — monthly/weekly calendar items | 🔴 | P0 | |
| MKT-23 | `POST /api/v1/marketing/calendar` — create calendar item | 🔴 | P0 | |
| MKT-24 | `GET /api/v1/marketing/calendar/completion` — calendar completion % | 🔴 | P0 | |
| MKT-25 | Implement AI calendar auto-population: generate tasks aligned to crop cycles | 🔴 | P0 | |

#### Dhatu App Growth

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MKT-26 | `GET /api/v1/marketing/app-growth` — downloads funnel, activation, engagement | 🔴 | P0 | |
| MKT-27 | Integration: Dhatu App analytics API | 🔴 | P0 | |

#### Platform Integrations

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MKT-28 | Integration: Meta Ads API (campaign performance, CPL, reach) | 🔴 | P0 | |
| MKT-29 | Integration: Google Ads API | 🔴 | P0 | |
| MKT-30 | Integration: YouTube Analytics API | 🔴 | P1 | |
| MKT-31 | KPI ingestion: app_downloads, cpl_per_channel, lead_volume, calendar_completion, retention_rate | 🔴 | P0 | |

### Web — Marketing Command Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MKT-32 | `app/(dashboard)/marketing/page.tsx` — Marketing Command Center | 🔴 | P0 | |
| MKT-33 | `app/(dashboard)/marketing/campaigns/page.tsx` — campaign planner | 🔴 | P0 | |
| MKT-34 | `app/(dashboard)/marketing/campaigns/new/page.tsx` — create campaign | 🔴 | P0 | |
| MKT-35 | `app/(dashboard)/marketing/leads/page.tsx` — lead dashboard | 🔴 | P0 | |
| MKT-36 | `app/(dashboard)/marketing/cpl/page.tsx` — CPL & ROI panel | 🔴 | P0 | |
| MKT-37 | `app/(dashboard)/marketing/retention/page.tsx` — retention campaigns | 🔴 | P0 | |
| MKT-38 | `app/(dashboard)/marketing/calendar/page.tsx` — marketing calendar | 🔴 | P0 | |
| MKT-39 | `app/(dashboard)/marketing/app-growth/page.tsx` — Dhatu App growth funnel | 🔴 | P0 | |

### Mobile — Marketing (View)

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MKT-40 | `app/(main)/index.tsx` — marketing summary: CPL, leads, calendar completion | 🔴 | P1 | |

---

## Data Models
```
Campaign:     id, channel, audience{}, budget, schedule{}, creatives[], kpis{}, status
Lead:         id, source_campaign_id, contact{}, score, stage, owner_id, created_at
ContentAsset: id, type, language, status, platform, performance{}
CalendarItem: id, owner_id, due_date, status, linked_campaign_id
```

---

## Acceptance Criteria
- [ ] CPL tracked daily per channel and campaign
- [ ] Lead scoring model achieves measurable lift over random routing (A/B test)
- [ ] AI generates and schedules calendar drafts for every slot
- [ ] Retention flows trigger within configurable window after purchase/drop-off
- [ ] CPL anomaly alerts fire within 24 hours of spike detection

---

## Dependencies
- Phase 1 complete
- Telecalling module (lead hand-off)
- Field modules (farmer data for segmentation)
- Content Creation module (content assets)

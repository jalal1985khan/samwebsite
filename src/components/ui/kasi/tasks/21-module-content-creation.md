# Module: Marketing — Content Creation

**Phase:** 4 | **Platform:** Web + Mobile
**Persona:** Content team — shooting, scripting, publishing, and localizing content across social, WhatsApp, and field channels.
**Depends on:** Phase 1 complete, Marketing Command module, R&D module (agronomy KB + case studies)

---

## Core Principle
AI = Researcher + Strategist + Content Engine + Optimizer. Content Team = Executor + Storyteller + Local Trust Builder.

---

## Task Tracker

### Backend — Content Creation API

#### Content Calendar

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| CNT-01 | Create `app/models/content.py` — ContentAsset, CalendarItem, Testimonial, ABTest models | 🔴 | P0 | |
| CNT-02 | Create `app/schemas/content.py` — all Pydantic schemas | 🔴 | P0 | |
| CNT-03 | `GET /api/v1/content/calendar` — monthly/weekly calendar with auto-populated items | 🔴 | P0 | |
| CNT-04 | `POST /api/v1/content/calendar` — create calendar item | 🔴 | P0 | |
| CNT-05 | `PUT /api/v1/content/calendar/:id` — update item (assign owner, change status) | 🔴 | P0 | |
| CNT-06 | `GET /api/v1/content/calendar/completion` — calendar completion % | 🔴 | P0 | |
| CNT-07 | Implement AI calendar auto-population: align slots to crop cycles + seasonal problems | 🔴 | P0 | |

#### Script & Caption Generator

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| CNT-08 | `POST /api/v1/content/generate/script` — LLM generates video script (language, topic, platform) | 🔴 | P0 | < 60 sec target |
| CNT-09 | `POST /api/v1/content/generate/caption` — LLM generates social media caption | 🔴 | P0 | |
| CNT-10 | `POST /api/v1/content/generate/hook` — LLM generates video hook (first 3 seconds) | 🔴 | P0 | |
| CNT-11 | `POST /api/v1/content/generate/whatsapp` — LLM generates WhatsApp message | 🔴 | P0 | |
| CNT-12 | Implement multilingual generation: en, kn, ta, te, hi — explicit language param in LLM prompt | 🔴 | P0 | |
| CNT-13 | Implement fact-check: validate generated content against agronomy KB (R&D vector store) | 🔴 | P0 | Block publish if contradicts KB |

#### Publishing Workflow

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| CNT-14 | `GET /api/v1/content/assets` — list content assets with filters: platform, language, status | 🔴 | P0 | |
| CNT-15 | `POST /api/v1/content/assets` — create content asset (draft) | 🔴 | P0 | |
| CNT-16 | `PUT /api/v1/content/assets/:id/submit-review` — submit for review | 🔴 | P0 | |
| CNT-17 | `PUT /api/v1/content/assets/:id/approve` — approve for publishing | 🔴 | P0 | |
| CNT-18 | `PUT /api/v1/content/assets/:id/publish` — publish to platform | 🔴 | P0 | Calls platform API |
| CNT-19 | Integration: Meta Graph API — publish to Facebook/Instagram | 🔴 | P0 | |
| CNT-20 | Integration: YouTube Data API — upload video | 🔴 | P1 | |
| CNT-21 | Integration: WhatsApp Business API — send message/broadcast | 🔴 | P0 | |
| CNT-22 | Implement asset versioning: every edit creates a new version | 🔴 | P0 | |

#### Engagement Analytics

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| CNT-23 | `GET /api/v1/content/analytics` — engagement per asset: views, likes, shares, leads generated | 🔴 | P0 | |
| CNT-24 | `GET /api/v1/content/analytics/best-time` — best posting time per platform | 🔴 | P1 | |
| CNT-25 | Implement engagement prediction: score a draft's expected engagement before publishing | 🔴 | P1 | |
| CNT-26 | Implement hook scoring: rate the first 3 seconds of a video script | 🔴 | P1 | |
| CNT-27 | Integration: pull engagement metrics from Meta + YouTube APIs (daily sync) | 🔴 | P0 | |

#### Testimonial Pipeline

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| CNT-28 | `GET /api/v1/content/testimonials/candidates` — AI-selected farmer candidates for testimonials | 🔴 | P0 | Based on soil improvement + purchase history |
| CNT-29 | `POST /api/v1/content/testimonials` — create testimonial record | 🔴 | P0 | |
| CNT-30 | `PUT /api/v1/content/testimonials/:id/consent` — record farmer consent | 🔴 | P0 | PII compliance |
| CNT-31 | `PUT /api/v1/content/testimonials/:id/publish` — mark testimonial published | 🔴 | P0 | |
| CNT-32 | Implement testimonial candidate selection: farmers with high soil improvement + repeat purchase | 🔴 | P0 | |

#### A/B Testing

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| CNT-33 | `POST /api/v1/content/ab-tests` — create A/B test (variant A vs B) | 🔴 | P1 | |
| CNT-34 | `GET /api/v1/content/ab-tests/:id/results` — test results + winner | 🔴 | P1 | |
| CNT-35 | Implement A/B test winner detection (statistical significance) | 🔴 | P1 | |

#### KPI

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| CNT-36 | KPI ingestion: content_published, calendar_completion, engagement_rate, testimonials_collected | 🔴 | P0 | |

### Web — Content Creation Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| CNT-37 | `app/(dashboard)/content/page.tsx` — content overview dashboard | 🔴 | P0 | |
| CNT-38 | `app/(dashboard)/content/calendar/page.tsx` — content calendar (month/week view) | 🔴 | P0 | |
| CNT-39 | `app/(dashboard)/content/generator/page.tsx` — script & caption generator | 🔴 | P0 | |
| CNT-40 | `app/(dashboard)/content/assets/page.tsx` — asset library + publishing workflow | 🔴 | P0 | |
| CNT-41 | `app/(dashboard)/content/analytics/page.tsx` — engagement analytics | 🔴 | P0 | |
| CNT-42 | `app/(dashboard)/content/testimonials/page.tsx` — testimonial pipeline | 🔴 | P0 | |
| CNT-43 | `app/(dashboard)/content/ab-tests/page.tsx` — A/B testing | 🔴 | P1 | |

### Mobile — Content (View + Quick Actions)

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| CNT-44 | `app/(main)/index.tsx` — content summary: calendar completion, pending reviews | 🔴 | P1 | |
| CNT-45 | `app/(main)/generator/index.tsx` — quick script/caption generator on mobile | 🔴 | P1 | |

---

## Data Models
```
ContentAsset: id, type (script/caption/video/image), platform, language, status (draft/review/approved/published), metrics{}, version
CalendarItem: id, linked_asset_id, due_date, owner_id, status, platform, topic
Testimonial:  id, farmer_id, story, media[], consent_at, publish_status
ABTest:       id, asset_a_id, asset_b_id, metric, winner_id, confidence, started_at
```

---

## Acceptance Criteria
- [ ] Calendar completion ≥ 95% (tracked monthly)
- [ ] Localized draft generated in < 60 seconds per asset
- [ ] Every published asset has linked KPI metrics (views, leads, conversions)
- [ ] Fact-check blocks any content that contradicts agronomy KB
- [ ] Testimonial pipeline produces ≥ 2 new testimonials per month per region

---

## Dependencies
- Phase 1 complete
- Marketing Command module (calendar + campaign context)
- R&D module (agronomy KB for fact-check, case studies as content source)

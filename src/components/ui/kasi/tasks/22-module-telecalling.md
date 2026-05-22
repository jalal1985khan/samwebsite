# Module: Telecalling & Customer Care

**Phase:** 4 | **Platform:** Web (agent cockpit primary) + Light Mobile
**Persona:** Telecalling agents converting leads, customer care staff handling complaints and retention.
**Depends on:** Phase 1 complete, Farmer Master, Marketing Command module (lead feed)

---

## Core Principle
AI = Intelligent Call Coach + Lead Prioritizer + Automation Engine. Team = Relationship Builder + Converter + Problem Solver.

---

## Task Tracker

### Backend — Telecalling API

#### Call Management & CTI

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| TC-01 | Create `app/models/telecalling.py` — Call, ScriptTemplate, Complaint models | 🔴 | P0 | |
| TC-02 | Create `app/schemas/telecalling.py` — all Pydantic schemas | 🔴 | P0 | |
| TC-03 | Integration: Cloud telephony / PBX CTI (Exotel / Twilio / Ozonetel) | 🔴 | P0 | Webhook for call events |
| TC-04 | `POST /api/v1/telecalling/calls/initiate` — initiate outbound call via CTI | 🔴 | P0 | |
| TC-05 | `POST /api/v1/telecalling/calls/webhook` — receive CTI events (answered, ended, recording URL) | 🔴 | P0 | |
| TC-06 | `PUT /api/v1/telecalling/calls/:id/disposition` — log call outcome + notes | 🔴 | P0 | |
| TC-07 | `GET /api/v1/telecalling/calls` — call history with filters | 🔴 | P0 | |
| TC-08 | `GET /api/v1/telecalling/calls/:id` — call detail with transcript + sentiment | 🔴 | P0 | |

#### Lead Prioritization

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| TC-09 | `GET /api/v1/telecalling/call-list/today` — AI-prioritized call list for logged-in agent | 🔴 | P0 | Pre-sorted by lead score |
| TC-10 | Implement daily call list generation: sort by lead_score + retention_risk + days_since_contact | 🔴 | P0 | Celery task at 7am |
| TC-11 | `GET /api/v1/telecalling/leads` — lead list with score, stage, owner | 🔴 | P0 | |
| TC-12 | `PUT /api/v1/telecalling/leads/:id/assign` — assign lead to agent | 🔴 | P0 | |

#### In-Call Script Assistant

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| TC-13 | `GET /api/v1/telecalling/scripts` — list script templates by crop/issue | 🔴 | P0 | |
| TC-14 | `POST /api/v1/telecalling/scripts` — create script template | 🔴 | P0 | |
| TC-15 | `GET /api/v1/telecalling/calls/:id/script` — get dynamic script for active call (based on farmer profile) | 🔴 | P0 | |
| TC-16 | Implement real-time script suggestion: LLM generates next-best-response based on call context | 🔴 | P0 | Low-latency, < 2 sec |
| TC-17 | Implement objection handling prompts: detect objection keywords → surface response | 🔴 | P0 | |

#### Speech-to-Text & Sentiment

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| TC-18 | Implement call recording transcription: Whisper API (Kannada/Tamil/Telugu/Hindi) | 🔴 | P0 | Async post-call |
| TC-19 | Implement sentiment analysis on transcript: positive/neutral/negative + score | 🔴 | P0 | ≥ 80% precision target |
| TC-20 | Implement auto call summary: LLM extracts structured data from transcript (outcome, next action, farmer concern) | 🔴 | P0 | ≥ 95% field coverage target |
| TC-21 | `POST /api/v1/telecalling/calls/:id/process` — trigger post-call processing (STT + sentiment + summary) | 🔴 | P0 | Celery async task |
| TC-22 | Auto-update farmer CRM record with call summary after processing | 🔴 | P0 | |
| TC-23 | Flag calls with negative sentiment for supervisor review | 🔴 | P0 | |

#### Retention Queue

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| TC-24 | `GET /api/v1/telecalling/retention-queue` — at-risk farmers: drop-off risk, time-to-reorder | 🔴 | P0 | |
| TC-25 | Implement retention queue population: pull high/critical risk farmers from retention scores | 🔴 | P0 | |
| TC-26 | `POST /api/v1/telecalling/follow-ups` — schedule follow-up call | 🔴 | P0 | |
| TC-27 | `GET /api/v1/telecalling/follow-ups/due` — follow-ups due today | 🔴 | P0 | |

#### Complaint / Case Management

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| TC-28 | `POST /api/v1/telecalling/complaints` — create complaint/case | 🔴 | P0 | |
| TC-29 | `GET /api/v1/telecalling/complaints` — list with filters: status, SLA, farmer | 🔴 | P0 | |
| TC-30 | `PUT /api/v1/telecalling/complaints/:id/resolve` — resolve complaint | 🔴 | P0 | |
| TC-31 | Implement SLA tracking: flag complaints breaching SLA threshold | 🔴 | P0 | |
| TC-32 | Integration: WhatsApp for follow-up messages post-call | 🔴 | P0 | |

#### Agent Performance

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| TC-33 | `GET /api/v1/telecalling/agents/:id/scorecard` — agent scorecard: conversion, AHT, CSAT, FCR | 🔴 | P0 | |
| TC-34 | `GET /api/v1/telecalling/scoreboard` — team scoreboard | 🔴 | P0 | |
| TC-35 | `GET /api/v1/telecalling/supervisor/live` — supervisor live monitoring: active calls, agent status | 🔴 | P0 | |
| TC-36 | Implement agent performance scoring: composite score from conversion + AHT + CSAT + FCR | 🔴 | P0 | |
| TC-37 | KPI ingestion: calls_per_day, avg_call_duration, conversion_rate, csat, retention_rate | 🔴 | P0 | |

### Web — Telecalling Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| TC-38 | `app/(dashboard)/telecalling/page.tsx` — Agent Cockpit (call list + dialer + script panel) | 🔴 | P0 | Core screen |
| TC-39 | `app/(dashboard)/telecalling/retention/page.tsx` — Retention Queue | 🔴 | P0 | |
| TC-40 | `app/(dashboard)/telecalling/complaints/page.tsx` — Complaint Desk | 🔴 | P0 | |
| TC-41 | `app/(dashboard)/telecalling/scoreboard/page.tsx` — Agent Scoreboard | 🔴 | P0 | |
| TC-42 | `app/(dashboard)/telecalling/supervisor/page.tsx` — Supervisor Live Monitoring | 🔴 | P0 | |
| TC-43 | `app/(dashboard)/telecalling/calls/[id]/page.tsx` — Call detail: transcript + sentiment + summary | 🔴 | P0 | |

### Mobile — Telecalling (Light)

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| TC-44 | `app/(main)/index.tsx` — agent summary: calls today, conversion, pending follow-ups | 🔴 | P1 | |
| TC-45 | `app/(main)/follow-ups/index.tsx` — follow-up list | 🔴 | P1 | |

---

## Data Models
```
Call:           id, agent_id, lead_id, farmer_id, start_at, end_at, duration_sec, outcome, recording_url, transcript, sentiment_score, sentiment_label, summary{}
ScriptTemplate: id, crop, issue, language, text, objection_responses[]
Complaint:      id, farmer_id, agent_id, description, status, sla_deadline, resolved_at
```

---

## Security & Compliance
- Call recording consent must be captured before recording starts (IVR prompt)
- Recording URLs must be pre-signed S3 (expire in 24 hours)
- PII in transcripts must be masked before storing in logs
- Call data retention policy: 90 days for recordings, 7 years for metadata

---

## Acceptance Criteria
- [ ] Agents complete ≥ configurable calls/day with accurate disposition logged
- [ ] Auto-summary covers ≥ 95% of structured fields (outcome, next action, concern)
- [ ] Sentiment flagging precision ≥ 80% on pilot batch
- [ ] Lead prioritization lifts conversion measurably vs FIFO baseline (A/B test)
- [ ] SLA breach alerts fire before deadline, not after
- [ ] Script suggestions appear in < 2 seconds during live call

---

## Dependencies
- Phase 1 complete
- Marketing Command module (lead feed)
- Farmer Master (farmer profile for script context)
- AI service (STT, sentiment, LLM summary)
- CTI provider API credentials

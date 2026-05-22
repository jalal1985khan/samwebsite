# SOFTWARE DEVELOPMENT QUOTATION

---

**Quotation Reference:** DHT-CRM-2026-001
**Date:** April 23, 2026
**Valid Until:** May 23, 2026
**Prepared For:** [Client Name / Company]
**Prepared By:** [Your Company Name]

---

## PROJECT OVERVIEW

**Project Name:** Dhatu AI-Driven CRM Platform
**Project Type:** Enterprise SaaS — Custom CRM for Bio-Fertilizer Operations
**Delivery Timeline:** 8–9 Months (including QA, UAT, and Production Deployment)
**Development Model:** Agile (2-week sprints)

### What Is Being Built

A full-stack, AI-powered CRM platform for a bio-fertilizer manufacturer operating across rural India. The system covers 13 user roles across 5 delivery phases — from ground-level village staff to state-level leadership — with web dashboards, Android mobile apps (offline-first), AI/ML capabilities, and a complete back-office suite.

**Core Mission:** Enable 10x sales growth while regenerating soil health at scale through farmer education and product adoption.

---

## SCOPE OF WORK

### Phase 1 — Core Platform (Months 1–3)

| Module | Description | Platform |
|--------|-------------|----------|
| Infrastructure & DevOps | Cloud setup, CI/CD, environments | AWS / Supabase / Neon |
| Database Schema | PostgreSQL (Neon), MongoDB, SQLite (mobile) | Backend |
| Auth & RBAC | Supabase Auth, JWT, 13 roles, permissions | All |
| Farmer Master API | CRUD, geo-search, bulk CSV import, photos | Web + API |
| Product Catalogue API | Products, categories, pricing, recommendations | Web + API |
| Web Admin Dashboard | Next.js 14, full CRUD, role-based views | Web |
| Mobile App Foundation | React Native (Expo), offline sync, WatermelonDB | Android |
| KPI Pipeline | Metrics ingestion, aggregation, dashboards | Backend |
| Audit Trail | 7-year retention, PII masking, compliance | Backend |
| AI/ML Foundation | Photo tagging, retention scoring, recommendations | AI Service |

**Phase 1 Deliverables:**
- 39 web pages (admin dashboard — already built)
- 15 mobile screens (base app)
- 12 REST API modules
- 1 AI microservice
- Full CI/CD pipeline
- Dev + Staging + Production environments

---

### Phase 2 — Field Sales Modules (Months 3–5)

| Module | Description | Platform |
|--------|-------------|----------|
| Village Staff | Daily tasks, GPS visits, voice notes, AI pitch | Android (offline-first) |
| Panchayat Head | Team management, coaching alerts, coverage map | Android + Lite Web |
| Taluk Head | Panchayat rankings, sales forecast, coverage gaps | Android + Web |
| District Head | Taluk rankings, outlier detection, hiring pipeline | Web + Android |
| State Head | State command console, district heatmap, executive reports | Web primary |

**Phase 2 Deliverables:**
- 28 mobile screens (Village + Panchayat + Taluk + District)
- 15 web pages (already built)
- 17 backend API modules
- AI: daily task prioritization, LLM pitch generator, speech-to-text (4 languages)
- Offline sync for all field roles

---

### Phase 3 — Back-Office Modules (Months 5–6.5)

| Module | Description | Platform |
|--------|-------------|----------|
| HR | Recruitment pipeline, training, scorecards, payroll, attrition AI | Web + Mobile |
| Admin & Operations | Inventory, routes, camps, assets, vendors, fraud detection | Web + Mobile |
| Accounts & Finance | Invoicing, commission engine, GST workspace, fraud alerts | Web + Mobile |

**Phase 3 Deliverables:**
- 30 web pages
- 9 mobile screens
- 3 major backend modules (HR, Admin, Accounts)
- AI: attrition prediction, stock-out prediction, commission auto-calculation, fraud detection

---

### Phase 4 — R&D + Marketing Modules (Months 6.5–8)

| Module | Description | Platform |
|--------|-------------|----------|
| R&D Field & Lab | Sample collection, soil tests, trial management, AI report generation | Mobile (field) + Web (lab) |
| Marketing Command | Campaign planner, lead management, CPL tracking, retention flows | Web + Mobile |
| Content Creation | Content calendar, script generator, publishing workflow, A/B testing | Web + Mobile |
| Telecalling & Care | Agent cockpit, CTI integration, real-time script AI, sentiment analysis | Web cockpit |

**Phase 4 Deliverables:**
- 22 web pages
- 12 mobile screens
- 4 backend modules
- AI: LLM report generation, case study builder, campaign recommendation, real-time call coaching, sentiment analysis, multilingual STT

---

### Phase 5 — Supply Channel (Month 8–8.5)

| Module | Description | Platform |
|--------|-------------|----------|
| Exclusive Retailers | Lead inbox, inventory, sale capture, repeat tracker, credit | Mobile primary + Web |

**Phase 5 Deliverables:**
- 5 web pages
- 10 mobile screens
- 1 backend module
- AI: stock-out prediction, product recommendation at POS, conversion probability

---

### Testing & Hardening (Months 8–9)

- Unit tests (Vitest, pytest, Jest)
- Integration tests (all API endpoints)
- E2E tests (Playwright — critical user flows)
- Performance testing (k6 — 10,000 farmers, < 200ms p95)
- Security audit (OWASP Top 10, PDPB compliance)
- UAT with client stakeholders
- Production deployment and monitoring setup

---

## TECHNOLOGY STACK

### Frontend (Web)
| Layer | Technology |
|-------|-----------|
| Framework | Next.js 14 (App Router) |
| Language | TypeScript (strict mode) |
| UI | Radix UI + Tailwind CSS |
| Forms | React Hook Form + Zod |
| State | Zustand + TanStack Query v5 |
| Tables | TanStack Table v8 |
| Charts | Recharts |
| Maps | Mapbox GL JS |
| Testing | Vitest + React Testing Library |

### Mobile (Android)
| Layer | Technology |
|-------|-----------|
| Framework | React Native (Expo managed) |
| Language | TypeScript (strict mode) |
| Navigation | Expo Router |
| Offline DB | WatermelonDB (SQLite) |
| UI | React Native Paper (Material Design 3) |
| Push | Expo Notifications (FCM) |
| Testing | Jest + React Native Testing Library |

### Backend
| Layer | Technology |
|-------|-----------|
| Language | Python 3.11+ |
| Framework | FastAPI |
| ORM | SQLAlchemy 2.0 (async) + Alembic |
| Validation | Pydantic v2 |
| Task Queue | Celery + Redis |
| Testing | pytest + pytest-asyncio |

### AI / ML
| Layer | Technology |
|-------|-----------|
| Serving | FastAPI (separate AI microservice) |
| ML | scikit-learn, TensorFlow Lite |
| LLM | OpenAI API (abstracted, swappable) |
| STT | Whisper API (Kannada, Tamil, Telugu, Hindi) |
| Vector DB | Pinecone |
| Pipelines | Apache Airflow |

### Databases & Infrastructure
| Layer | Technology |
|-------|-----------|
| Auth | **Supabase Auth** (SSO, JWT, OAuth2) |
| Primary DB | **Neon** (PostgreSQL 15+ serverless) |
| Document Store | **MongoDB Atlas** (interactions, voice notes, photos) |
| Mobile Offline | **SQLite via WatermelonDB** |
| Cache | Redis (Upstash or self-hosted) |
| File Storage | AWS S3 |
| Search | Elasticsearch (or Supabase full-text) |
| Cloud | AWS (primary) |
| Containers | Docker + Kubernetes (EKS) |
| IaC | Terraform |
| CI/CD | GitHub Actions |
| Monitoring | Prometheus + Grafana |
| Logging | ELK Stack |

---

## TEAM COMPOSITION

| Role | Count | Months | Responsibility |
|------|-------|--------|----------------|
| Engineering Lead / Architect | 1 | 9 | Architecture, code review, client communication |
| Backend Engineers | 3 | 9 | FastAPI, databases, integrations |
| Frontend Engineers | 2 | 9 | Next.js web dashboard |
| Mobile Engineers | 2 | 7 | React Native Android app |
| DevOps Engineer | 1 | 9 | Infrastructure, CI/CD, monitoring |
| ML / AI Engineer | 1 | 6 | AI service, models, LLM integration |
| QA Engineer | 1 | 5 | Testing, automation, UAT |
| UI/UX Designer | 1 | 4 | Design system, mockups, UX review |
| Data Engineer | 1 | 4 | KPI pipeline, analytics, Airflow |
| **Total** | **13** | — | — |

---

## DELIVERY TIMELINE

```
Month 1    ████████████  Phase 1: Infrastructure + Database + Auth
Month 2    ████████████  Phase 1: Farmer API + Product API + AI Foundation
Month 3    ████████████  Phase 1: Mobile Foundation + KPI Pipeline + Audit + QA
Month 4    ████████████  Phase 2: Village Staff + Panchayat Head
Month 5    ████████████  Phase 2: Taluk + District + State Head
Month 6    ████████████  Phase 3: HR + Admin & Ops
Month 7    ████████████  Phase 3: Accounts & Finance + Phase 4 Start
Month 8    ████████████  Phase 4: R&D + Marketing + Telecalling + Phase 5
Month 9    ████████████  Phase 5: Retailers + Testing + UAT + Production Deploy
```

### Key Milestones

| Milestone | Month | Deliverable |
|-----------|-------|-------------|
| M0 — Foundation | 1 | Infrastructure live, DB schema, CI/CD working |
| M1 — Core APIs | 2 | Auth, Farmer, Product APIs complete |
| M2 — Phase 1 Complete | 3 | Web dashboard + Mobile base + AI foundation |
| M3 — Field Sales | 5 | All 5 field sales modules live |
| M4 — Back-Office | 7 | HR, Admin, Accounts modules live |
| M5 — Full Platform | 8 | R&D, Marketing, Telecalling, Retailers live |
| M6 — Production | 9 | UAT complete, production deployed, monitoring live |

---

## PRICING

### Development Cost

| Phase | Modules | Duration | Cost (INR) |
|-------|---------|----------|------------|
| Phase 1 — Core Platform | 10 modules | 3 months | ₹18,00,000 |
| Phase 2 — Field Sales | 5 modules | 2 months | ₹12,00,000 |
| Phase 3 — Back-Office | 3 modules | 1.5 months | ₹9,00,000 |
| Phase 4 — R&D + Marketing | 4 modules | 1.5 months | ₹10,00,000 |
| Phase 5 — Supply Channel | 1 module | 0.5 months | ₹4,00,000 |
| Testing & Hardening | QA + UAT + Security | 1 month | ₹5,00,000 |
| **Total Development** | **23 modules** | **9 months** | **₹58,00,000** |

### Infrastructure & Tooling (Monthly, Post-Launch)

| Service | Plan | Monthly Cost (INR) |
|---------|------|-------------------|
| Supabase (Auth + DB backup) | Pro | ₹4,200 |
| Neon (PostgreSQL serverless) | Scale | ₹8,400 |
| MongoDB Atlas | M10 cluster | ₹12,600 |
| AWS (EKS + S3 + ALB + ECR) | Production | ₹42,000 |
| Redis (Upstash) | Pay-per-use | ₹2,100 |
| OpenAI API | Usage-based | ₹16,800 |
| Mapbox | Standard | ₹4,200 |
| Pinecone (Vector DB) | Starter | ₹4,200 |
| Elasticsearch | Managed | ₹8,400 |
| Monitoring (Grafana Cloud) | Free tier | ₹0 |
| **Total Monthly Infra** | — | **~₹1,02,900** |

> Infrastructure costs scale with usage. Estimates based on ~500 active users and ~50,000 farmer records.

### Hardware Requirements

| Item | Specification | Quantity | Unit Cost (INR) | Total (INR) |
|------|--------------|----------|-----------------|-------------|
| Development Laptops | MacBook Pro M3 / Dell XPS 15 (16GB RAM, 512GB SSD) | 8 | ₹1,20,000 | ₹9,60,000 |
| Test Android Devices | Samsung Galaxy A-series (2GB RAM — low-end test) | 3 | ₹12,000 | ₹36,000 |
| Test Android Devices | Samsung Galaxy S-series (high-end test) | 2 | ₹45,000 | ₹90,000 |
| Test Tablets | Samsung Galaxy Tab A8 (retailer app testing) | 2 | ₹18,000 | ₹36,000 |
| Network Switch | Managed switch for dev lab | 1 | ₹8,000 | ₹8,000 |
| UPS / Power Backup | APC 1500VA | 2 | ₹12,000 | ₹24,000 |
| **Total Hardware** | — | — | — | **₹11,54,000** |

> Hardware is a one-time cost for the development team. Client does not need to purchase hardware for end users — the app runs on existing Android devices (2GB RAM minimum).

### Summary

| Item | Cost (INR) |
|------|-----------|
| Software Development (9 months) | ₹58,00,000 |
| Hardware (one-time, dev team) | ₹11,54,000 |
| Infrastructure Setup & Config (one-time) | ₹2,00,000 |
| **Total Project Cost** | **₹71,54,000** |
| Monthly Infrastructure (post-launch) | ₹1,02,900/month |

---

## PAYMENT SCHEDULE

| Milestone | % | Amount (INR) | Due |
|-----------|---|--------------|-----|
| Project Kickoff (advance) | 20% | ₹14,30,800 | On signing |
| M1 — Core APIs complete | 15% | ₹10,73,100 | End of Month 2 |
| M2 — Phase 1 complete | 15% | ₹10,73,100 | End of Month 3 |
| M3 — Field Sales complete | 15% | ₹10,73,100 | End of Month 5 |
| M4 — Back-Office complete | 15% | ₹10,73,100 | End of Month 7 |
| M5 — Full Platform complete | 10% | ₹7,15,400 | End of Month 8 |
| M6 — Production deployed + UAT | 10% | ₹7,15,400 | End of Month 9 |
| **Total** | **100%** | **₹71,54,000** | — |

---

## WHAT IS INCLUDED

### Development
- ✅ Complete source code (client owns all IP)
- ✅ Web admin dashboard (Next.js 14) — 39+ pages
- ✅ Android mobile app (React Native / Expo) — 55+ screens
- ✅ FastAPI backend — 23 modules, 100+ endpoints
- ✅ AI microservice — 6 AI capabilities
- ✅ Database schema, migrations, seed data
- ✅ CI/CD pipelines (GitHub Actions)
- ✅ Infrastructure as Code (Terraform)
- ✅ Monitoring and alerting setup

### Quality Assurance
- ✅ Unit tests (70%+ coverage on all new code)
- ✅ Integration tests (all API endpoints)
- ✅ E2E tests (critical user flows)
- ✅ Performance testing (load + stress)
- ✅ Security audit (OWASP Top 10)
- ✅ UAT support (2 rounds)

### Documentation
- ✅ API documentation (OpenAPI / Swagger)
- ✅ Developer onboarding guide
- ✅ Deployment runbook
- ✅ User manual (per role)
- ✅ Architecture decision records

### Post-Launch (3 months included)
- ✅ Bug fixes (P0 and P1 severity)
- ✅ Performance monitoring
- ✅ Security patches
- ✅ 1 round of minor feature adjustments

---

## WHAT IS NOT INCLUDED

- ❌ Third-party API costs (OpenAI, Mapbox, Twilio/Exotel, WhatsApp Business, Meta Ads, Google Ads)
- ❌ Domain registration and SSL certificates
- ❌ App Store / Play Store developer account fees
- ❌ End-user hardware (farmer-facing Android devices)
- ❌ Training sessions for end users (can be quoted separately)
- ❌ Feature additions beyond the agreed scope
- ❌ GSTN portal integration (quoted separately if required)
- ❌ Banking API integration (quoted separately if required)

---

## NON-FUNCTIONAL GUARANTEES

| Metric | Target |
|--------|--------|
| API availability | 99.5% uptime |
| API p95 latency | < 200ms |
| Search response | < 500ms |
| Mobile cold start | < 3 seconds (2GB RAM Android) |
| Photo upload (2G) | < 10 seconds |
| Bulk import (1,000 farmers) | < 5 minutes |
| Dashboard data freshness | < 5–15 minutes |
| Offline support | Full working day without connectivity |
| Audit log retention | 7 years (PDPB compliant) |
| Data security | TLS 1.3, AES-256 at rest, PII masking |

---

## SECURITY & COMPLIANCE

- ✅ PDPB (India Data Protection) compliant
- ✅ JWT with role + permissions embedded
- ✅ Row-level security (org isolation)
- ✅ Phone numbers masked in all logs
- ✅ GPS jitter ±100m for farmer privacy
- ✅ All secrets in environment variables / Supabase Vault
- ✅ TLS 1.3 for all APIs
- ✅ Certificate pinning on mobile
- ✅ Audit trail: 7-year retention
- ✅ Zero critical vulnerabilities before go-live

---

## ASSUMPTIONS & DEPENDENCIES

1. Client provides access to existing farmer data (CSV format) for seed data
2. Client provides agronomist input for product recommendation rules
3. Client selects and provides credentials for: CTI provider (Exotel/Twilio), WhatsApp Business API, Meta Ads, Google Ads
4. Client provides Karnataka geographic hierarchy data (districts, taluks, panchayats, villages)
5. Feedback on deliverables provided within 5 business days of submission
6. Change requests beyond agreed scope will be quoted separately
7. Client provides test Android devices for field testing (or we procure — included in hardware cost above)

---

## TERMS & CONDITIONS

1. **Intellectual Property:** All source code, designs, and documentation become the exclusive property of the client upon final payment.
2. **Confidentiality:** Both parties agree to maintain strict confidentiality of all project information.
3. **Change Management:** Any scope changes require a written change request and may affect timeline and cost.
4. **Warranty:** 3-month warranty period post-launch covering P0/P1 bug fixes at no additional cost.
5. **Dispute Resolution:** Any disputes to be resolved through mutual negotiation; failing which, through arbitration under Indian Arbitration Act.
6. **Governing Law:** This agreement is governed by the laws of India.
7. **Payment Terms:** Payments due within 7 business days of milestone completion and invoice submission.
8. **Late Payment:** 1.5% per month interest on overdue payments after 15-day grace period.

---

## WHY CHOOSE US

### Already Delivered
- ✅ Phase 1 Web Admin Dashboard — **100% complete** (39 pages, clean build)
- ✅ Phase 2 Web UI — **100% complete** (15 pages, hierarchical dashboards)
- ✅ Full RBAC system — 13 roles, permission-based navigation
- ✅ Comprehensive test suite — 18 test files, 70%+ coverage
- ✅ Production-ready codebase — TypeScript strict mode, 0 errors

### Technical Expertise
- Deep experience with offline-first mobile apps (WatermelonDB + Expo)
- AI/ML integration (OpenAI, Whisper, scikit-learn, TensorFlow Lite)
- Multilingual support (Kannada, Tamil, Telugu, Hindi, English)
- Rural India deployment experience (2G connectivity, low-end Android)
- Enterprise security (PDPB, OWASP, JWT, RLS)

### Process
- Agile delivery with 2-week sprints
- Weekly progress demos
- Transparent task tracking (GitHub Projects)
- Code reviews on every PR
- Automated testing before every deployment

---

## CONTACT

**To Accept This Quotation:**
Please sign and return this document along with the advance payment to initiate the project.

| | |
|--|--|
| **Company:** | [Your Company Name] |
| **Contact:** | [Your Name] |
| **Email:** | [your@email.com] |
| **Phone:** | [+91 XXXXX XXXXX] |
| **Address:** | [Your Address] |

---

**Client Acceptance:**

| | |
|--|--|
| **Company:** | _________________________ |
| **Authorized Signatory:** | _________________________ |
| **Designation:** | _________________________ |
| **Date:** | _________________________ |
| **Signature:** | _________________________ |

---

*This quotation is valid for 30 days from the date of issue.*
*All prices are exclusive of GST (18% applicable).*

---

**Quotation Reference:** DHT-CRM-2026-001
**Total Project Value:** ₹71,54,000 + GST
**Monthly Infrastructure:** ₹1,02,900/month + GST
**Timeline:** 9 Months

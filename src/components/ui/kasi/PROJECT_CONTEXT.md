# AI-Driven CRM — Project Context for Agent

> This document is the single source of truth for any agent working on this project.
> It is synthesized from the Master SOW, all individual role SOWs, and the Phase 1 Execution Plan.

---

## 1. What Is This Project?

An **AI-driven CRM** for a bio-fertilizer manufacturer operating across rural India.

**Dual mission:**
- Regenerate soil health at scale through farmer education and product adoption
- Achieve **10x sales growth**

**Core operating principle (applies to every module):**
> AI plans, scores, predicts, and automates. Humans execute, build trust, and make decisions requiring judgement.

---

## 2. Roles & Modules (13 total)

| # | Role | Module | Platform |
|---|------|--------|----------|
| 1 | Village Staff | Village Staff Mobile Module | Android (offline-first) |
| 2 | Panchayat Head | Panchayat Head Mobile + Lite Web | Android + Web |
| 3 | Taluk Head | Taluk Head Mobile + Web | Android + Web |
| 4 | District Head | District Head Web + Mobile | Web + Android |
| 5 | State Head | State Head Web (+ Mobile) | Web + Android |
| 6 | HR | HR Module | Web + Mobile |
| 7 | Admin & Ops | Admin & Operations Module | Web + Mobile |
| 8 | Accounts & Finance | Accounts & Finance Module | Web + Mobile |
| 9 | R&D | R&D Field & Lab Module | Android (field) + Web (lab) |
| 10 | Marketing Lead | Marketing Command Module | Web + Mobile |
| 11 | Marketing - Content | Content Creation Sub-Module | Web + Mobile |
| 12 | Marketing - Telecalling | Telecalling & Customer Care Sub-Module | Web (agent cockpit) |
| 13 | Retailers | Retailer App & Back-office Module | Mobile + Web |

---

## 3. Delivery Phases

| Phase | Scope |
|-------|-------|
| **Phase 1** | Core platform: Farmer Master, Product Catalogue, Auth, Audit, Basic KPI Pipeline |
| **Phase 2** | Field sales modules: Village → Panchayat → Taluk → District → State |
| **Phase 3** | Back-office: HR, Admin, Accounts & Finance |
| **Phase 4** | R&D + Marketing (Content, Telecalling) |
| **Phase 5** | Supply Channel (Retailer) app |

Phases may be parallelized based on team capacity.

---

## 4. Geographic Hierarchy (Data Backbone)

```
State
  └── District
        └── Taluk
              └── Panchayat
                    └── Village
                          └── Farmer
```

Each role is scoped to a level in this hierarchy. Role-based access enforces data isolation at the appropriate boundary.

---

## 5. System-Wide Technical Principles

- **Mobile-first** for all field roles; **web-first** for back-office roles
- **Offline-first** for Village, Panchayat, Taluk, and R&D field modules
- **Multilingual**: Kannada, Tamil, Telugu, Hindi, English (minimum)
- **SSO + RBAC** across all modules
- **Unified data backbone**: single Farmer Master, Product Catalogue, KPI definitions, Audit Trail
- **PII protection**: encryption at rest and in transit, PII masking in logs
- **Audit log retention**: all changes logged, 7-year retention
- **Scalability**: architect for 10x current user and data volume
- **Availability**: 99.5% for core APIs
- **Performance**: sub-second response on critical list/dashboard APIs

---

## 6. Recommended Tech Stack (Phase 1 Execution Plan)

### Backend
- Language: Node.js (TypeScript) with NestJS **or** Python with FastAPI
- API: REST + GraphQL (Apollo)
- Auth: JWT + OAuth2 + SSO (Auth0 or AWS Cognito)
- Cache: Redis
- Queue: RabbitMQ or Apache Kafka
- Search: Elasticsearch

### Databases
- Primary: PostgreSQL 15+ (AWS RDS/Aurora)
- Document store: MongoDB (unstructured data — voice notes, photos, interactions)
- Time-series: TimescaleDB (KPI metrics)
- Cache: Redis Cluster
- File storage: AWS S3 / MinIO

### Frontend (Web)
- React 18 + TypeScript + Vite
- UI: Ant Design or Chakra UI
- State: Zustand or Redux Toolkit
- Maps: Mapbox GL JS
- Charts: Apache ECharts or Recharts

### Mobile
- React Native (cross-platform) **or** Native Android (Kotlin)
- Offline DB: WatermelonDB or Realm
- Push: Firebase Cloud Messaging (FCM)

### AI/ML
- Serving: Python FastAPI
- ML: scikit-learn, TensorFlow Lite (mobile)
- LLM: OpenAI API / Claude / Local LLaMA
- Vector DB: Pinecone or Weaviate
- Pipeline: Apache Airflow or Prefect

### DevOps
- Cloud: AWS (primary recommendation)
- Containers: Docker + Kubernetes (EKS)
- CI/CD: GitHub Actions or GitLab CI
- IaC: Terraform
- Monitoring: Prometheus + Grafana + DataDog
- Logging: ELK Stack or Loki

---

## 7. Core Data Models

### PostgreSQL (Relational)

**Geographic hierarchy:** `states` → `districts` → `taluks` → `panchayats` → `villages`

**Farmer Master:**
```
farmers: id, organization_id, full_name, phone, village_id, gps_location,
         total_land_acres, primary_crop, secondary_crops[], soil_type,
         status (lead/prospect/customer/churned), onboarded_by, last_purchase_at
```

**Users & RBAC:**
```
roles: id, name, permissions[], hierarchy_level
users: id, organization_id, role_id, email, phone, full_name, status,
       state_id | district_id | taluk_id | panchayat_id | village_id (one assigned),
       language_preference, device_tokens[]
```

**Product Catalogue:**
```
product_categories: id, organization_id, name, code, parent_id
products: id, organization_id, category_id, name, code, sku, base_price,
          unit, packaging_size, status, is_fast_mover
```

**Audit Trail:**
```
audit_logs: id, organization_id, user_id, action (CREATE/UPDATE/DELETE/LOGIN/EXPORT),
            entity_type, entity_id, old_values, new_values, ip_address, created_at
            (partitioned by month)
```

**KPI Metrics (time-series):**
```
kpi_metrics: id, organization_id, metric_name, metric_type, entity_type, entity_id,
             value, target, period_type (daily/weekly/monthly), period_start
             (partitioned by period_start)
```

**Retention Scores:**
```
farmer_retention_scores: id, farmer_id, score (0-100), risk_level (low/medium/high/critical),
                         factors{}, computed_at, next_compute_at
```

### MongoDB (Unstructured)
- `farmer_interactions` — calls, visits, messages, camps
- `voice_notes` — audio URL, transcription, language, duration
- `photos` — URL, ai_tags[], gps_coordinates, taken_at

---

## 8. AI/ML Capabilities (Cross-Module Summary)

| Capability | Used By |
|-----------|---------|
| Daily task generation / priority scoring | Village, Panchayat, Taluk |
| Farmer retention risk prediction (15-30 day early warning) | Village, Panchayat, Taluk, Telecalling |
| Sales forecasting (with seasonality + crop cycle) | Taluk, District, State |
| Route optimization | Village, Panchayat, Admin |
| LLM pitch/script/content generation (multilingual) | Village, Telecalling, Marketing, Content |
| Speech-to-text (Kannada, Tamil, Telugu, Hindi) | Village, Panchayat, Telecalling |
| Photo classification / auto-tagging | Village, R&D |
| Candidate scoring (6-parameter hiring model) | Panchayat, Taluk, HR |
| Anomaly & fraud detection | Admin, Accounts, Village |
| Lead scoring | Marketing, Telecalling, Retailer |
| Stock-out prediction | Admin, Retailer |
| Campaign recommendation engine (ROI-based) | Marketing |
| Content generation / A/B testing / CPL anomaly detection | Marketing, Content |
| Crop-cycle aware calendar planning + engagement prediction | Content |
| Real-time call coaching + sentiment analysis | Telecalling |
| Retailer scorecard + conversion probability | Retailer |
| Soil report auto-generation | R&D |
| Case study & video script generation (LLM) | R&D, Content |
| Attrition risk prediction (staff) | HR, State |
| Commission auto-calculation | Accounts, HR |
| Coverage gap analysis | District, State |

---

## 9. Key Integrations (System-Wide)

| Integration | Used By |
|------------|---------|
| FCM (push notifications) | All mobile modules |
| AWS S3 / MinIO (photos, videos, docs) | Village, R&D, Content |
| Maps / Geocoding (Mapbox) | Village, Panchayat, Taluk, Admin |
| SMS / WhatsApp Business API | Village, Panchayat, Marketing, Retailer |
| Meta (Facebook/Instagram) + Google Ads + YouTube | Marketing, Content |
| Cloud telephony / PBX (CTI) | Telecalling |
| HR payroll / commission engine | Village, HR, Accounts |
| GSTN (GST portal) | Accounts |
| Banking APIs (disbursement) | Accounts |
| Lab systems / CSV import | R&D |
| Dhatu App analytics | Marketing |

---

## 10. Phase 1 — What Is Being Built Now

**Scope:** Core platform only. No field modules, no advanced AI yet.

### Deliverables
| Component | Description |
|-----------|-------------|
| Farmer Master | CRUD, search, geo-search, bulk CSV import |
| Product Catalogue | Product + category management, pricing |
| Auth System | SSO, JWT, RBAC, user management |
| Audit Trail | Full activity logging, data lineage |
| Basic KPI Pipeline | Data ingestion, aggregation, basic dashboards |
| Admin Dashboard | User management, system config (Web) |
| Mobile App Foundation | Base architecture, auth, offline sync (Android) |

### Phase 1 AI (Basic Only)
- Photo tagging (classification)
- Basic retention scoring (recency + frequency)
- Rule-based product recommendations
- Data validation / anomaly detection (GPS, duplicates)

### Out of Scope for Phase 1
- Village/Panchayat/Taluk/District/State field modules
- Advanced AI (LLM pitch generator, forecasting, route optimization)
- Marketing, R&D, HR, Accounts, Admin full modules
- Retailer app

---

## 11. Phase 1 Timeline (16–20 Weeks)

| Weeks | Focus |
|-------|-------|
| 1–2 | Infrastructure: AWS, EKS, CI/CD, dev environments |
| 3–4 | Database schema, migrations, seed data |
| 5–6 | Auth: JWT, RBAC, user management |
| 7–8 | Farmer API: CRUD, search, geo, bulk import |
| 9–10 | Product Catalogue API |
| 11–12 | Web UI: admin dashboard, farmer management |
| 13–14 | Mobile: base app, auth, offline sync |
| 15 | KPI pipeline, basic dashboards |
| 16 | QA, UAT, performance testing |
| 17–18 | Security hardening, bug fixes, docs |
| 19–20 | Production deployment, monitoring |

### Team (Phase 1)
- Engineering Lead: 1
- Backend Engineers: 3
- Frontend Engineers: 2
- Mobile Engineers: 2
- DevOps Engineer: 1
- QA Engineer: 1 (from week 8)
- UI/UX Designer: 1 (part-time)
- Product Manager: 1 (part-time)
- Data Engineer: 1 (from week 10)

---

## 12. Key API Endpoints (Phase 1)

```
POST   /api/v1/auth/login
POST   /api/v1/auth/refresh
GET    /api/v1/users/me

GET    /api/v1/farmers              (list, filter, paginate)
POST   /api/v1/farmers              (create)
POST   /api/v1/farmers/bulk-import  (CSV)
GET    /api/v1/farmers/:id
PUT    /api/v1/farmers/:id
GET    /api/v1/farmers/nearby       (geo-search)
GET    /api/v1/farmers/:id/interactions
POST   /api/v1/farmers/:id/photos

GET    /api/v1/products
POST   /api/v1/products
GET    /api/v1/products/:id

GET    /api/v1/kpi/dashboard
GET    /api/v1/kpi/metrics
POST   /api/v1/kpi/metrics

GET    /api/v1/audit/logs
GET    /api/v1/audit/entity/:type/:id
```

---

## 13. Security Requirements

- JWT tokens with role + permissions embedded
- Row-level security (RLS) in PostgreSQL for org isolation
- Phone numbers masked in logs (`***-***-1234`)
- GPS jitter ±100m for privacy
- TLS 1.3 for all APIs; certificate pinning on mobile
- AWS KMS encryption for RDS and S3
- PDPB (India Data Protection) compliance
- Audit log retention: 7 years
- Zero critical vulnerabilities before go-live

---

## 14. Non-Functional Targets

| Metric | Target |
|--------|--------|
| API availability | 99.5% |
| API p95 latency | < 200ms |
| Search response | < 500ms |
| Mobile cold start | < 3 seconds (low-end Android, 2GB RAM) |
| Photo upload (2G) | < 10 seconds |
| Bulk import (1,000 farmers) | < 5 minutes |
| DB query time | < 100ms |
| Dashboard data freshness | < 5–15 min (role-dependent) |
| Offline support | Full working day without connectivity |

---

## 15. Open Decisions (Need Resolution Before Development)

- [ ] Backend language: Node.js (NestJS) vs Python (FastAPI)
- [ ] Cloud provider: AWS vs GCP
- [ ] Mobile approach: React Native vs Native Android (Kotlin)
- [ ] AI/LLM provider: OpenAI vs Anthropic Claude vs local LLaMA
- [ ] Auth provider: Auth0 vs AWS Cognito

---

## 16. Module Detail: State Head (SOW-05)

**Platform:** Web-first + Mobile view
**Persona:** State-level leader owning multi-district performance, partnerships, and impact storytelling.
**Core Principle:** AI = 'Tell me what is happening and what should be done'. State Head = 'Make it happen through people'.

### Key Screens
- State Command Console (sales, farmer, retention, impact panels)
- District Rankings + Heatmap
- Land Regeneration Dashboard (acres treated, before/after soil indicators, regeneration map)
- Hiring Pipeline view across districts
- Executive Reports (PDF/XLSX for government and partner meetings)

### KPIs Tracked
Monthly sales target, district/taluk/panchayat/village staff performance, farmer retention rate, new farmer onboarding, staff recruitment, campaigns organized, sales growth rate, land area regenerated.

### AI Capabilities
- State-level sales forecasting with crop/seasonality (target: ±8% on 4-week horizon)
- Outlier detection across districts (flags top/bottom 10% weekly)
- Soil improvement indicator aggregation (SOC%, NPK, pH delta)
- Attrition risk prediction for senior staff
- Natural-language Q&A over state data (optional)

### Additional Data Models
```
State: id, districts[], target_monthly, impact_kpis
RegenerationRecord: id, farmer_id, acres, baseline_soil, current_soil, improvement_index
ExecutiveReport: id, period, metrics, narrative, attachments[]
```

### Acceptance Criteria
- Partner/government-ready PDF report generated in <5 minutes
- Land regeneration dashboard updates as R&D reports arrive
- Outlier detection flags top/bottom 10% districts weekly
- State sales forecast within ±8% on 4-week horizon

---

## 17. Module Detail: HR (SOW-06)

**Platform:** Web + Mobile
**Persona:** HR Head and HR operations staff — recruitment, training, performance, incentives, retention, culture, leadership development.
**Core Principle:** AI = Brain (analysis, prediction, automation). HR Head = Decision Maker (judgement, people, execution).

### Key Screens
- HR Command Center
- Recruitment Pipeline (intake → screening → scoring → field test → hire → deploy)
- Candidate Scoring (6-parameter: communication, sales, energy, initiative, discipline, local trust)
- Training Cockpit (role-based plans, videos, quizzes, completion tracking)
- Performance Scorecards (real-time KPI scorecards, weekly/monthly reviews, PIP workflow)
- Payroll & Commission (KPI-linked, approval workflow)
- Retention & Attrition dashboard
- Leadership Pipeline (HiPo identification)

### KPIs Tracked
Time to hire, quality-of-hire score (90-day performance), training completion rate, performance scorecard coverage, payroll/commission accuracy, attrition rate & prediction accuracy, mission alignment index.

### AI Capabilities
- Candidate screening and ranked shortlist generation
- Attrition prediction model (features: performance, attendance, engagement, commission delta) — fires 30 days ahead, >70% precision target
- Incentive structure optimizer (maximize output per rupee)
- High-potential identification from behavior + performance data
- Training personalization (recommend modules based on weak KPIs)

### Additional Data Models
```
Employee: id, role, region_assignment, hire_date, status, attributes
Candidate: id, source, scores[], status
TrainingPlan / TrainingCompletion
Scorecard: id, employee_id, period, kpis[], rating, reviewer_id
Payroll: id, employee_id, period, base, commission, incentives, deductions
AttritionRisk: id, employee_id, score, factors[]
```

### Integrations
All field modules (KPI feeds), Accounts/Finance (payroll disbursement), Admin (attendance), Document storage, Government compliance (PF/ESI/TDS).

### Acceptance Criteria
- Median time to hire for field roles < 10 days
- Payroll runs with <0.5% error on KPI-linked components
- Attrition predictions fire 30 days ahead with >70% precision
- Every active employee has a scorecard refreshed at least weekly

---

## 18. Module Detail: Admin & Operations (SOW-07)

**Platform:** Web + Mobile, real-time dashboards
**Persona:** Admin Head and operations staff — field logistics, inventory, camps, assets, vendors, compliance, inter-department coordination.
**Core Principle:** AI = Control Tower (monitoring, optimization, alerts). Admin Head = Ground Commander (execution, discipline, coordination).

### Key Screens
- Ops Control Room (live ops map with alerts, refreshes <5 minutes)
- Route & Logistics Planner
- Multi-tier Inventory Tracker (warehouse / taluk / dealer / village staff)
- Camp & Event Execution
- Attendance & Discipline Index
- Asset Management (devices, SoilDoc kits, vehicles)
- Vendor Management (scorecards driving procurement)

### KPIs Tracked
Field visit completion %, camp execution rate, stock-out incidents, attendance discipline index, asset utilization %, vendor performance score, cost variance %, alert resolution time.

### AI Capabilities
- Route and logistics optimization (measurable reduction in field travel time vs baseline)
- Stock-out prediction and reorder suggestions (fires 5+ days ahead, >80% precision)
- Fraud detection on attendance and expense claims (anomalies flagged within 24 hours)
- Vendor scoring (cost, quality, SLA)
- Risk/anomaly detection across operations

### Additional Data Models
```
Asset: id, type, owner_id, status, location
InventoryLocation: id, type, parent_id
StockLedger: item_id, location_id, qty, timestamp
Route: id, staff_id, date, stops[], distance_km
VendorScore
IncidentAlert
```

### Integrations
All field modules, Accounts (procurement, expenses), HR (attendance), Supply Channel (dealer stock), Maps + telematics.

---

## 19. Module Detail: Accounts & Finance (SOW-08)

**Platform:** Web + Mobile
**Persona:** Accounts Head and finance staff — collections, commissions, payroll feeds, inventory value, reporting, compliance, departmental cost tracking.
**Core Principle:** Finance should act as a growth enabler, not a blocker. AI automates commission, predicts delays, and flags risk.

### Key Screens
- Finance Command Center
- Collections Dashboard (revenue, collection efficiency, receivables)
- Commission Engine (rules, runs, disputes)
- Dealer Receivables + Payment Prediction
- Cost & Profitability (per farmer, campaign, product, department)
- GST Workspace (auto-prepared returns, reviewed-and-filed workflow)
- Fraud & Anomaly Feed

### KPIs Tracked
Total revenue collected, collection efficiency %, outstanding receivables (days), commission accuracy %, commission disbursement TAT, cost per farmer acquisition, cost per campaign, gross margin per product, monthly closing time, GST filing accuracy, error rate in financial reports, % transactions automated.

### AI Capabilities
- Auto-compute commission from sales + KPI data (target: ≥99% accuracy)
- Receivable delay prediction for dealer payments
- Fraud and anomaly detection on entries/claims/disbursements
- Price and margin optimization suggestions
- Cost-reduction opportunity detection

### Additional Data Models
```
Invoice / Receipt / Payment
CommissionRule / CommissionLineItem
DealerReceivable
Expense / Budget
FinancialPeriod
FraudAlert
```

### Non-Functional
Double-entry integrity, period locks, approvals and audit trail. Multi-entity, multi-currency, multi-GST ready.

### Integrations
All field sales modules (KPI and sales feeds), HR (payroll), Admin (procurement, expenses), Supply Channel (dealer transactions), GSTN tax portal, Banking APIs for disbursement.

### Acceptance Criteria
- Commission accuracy ≥99% on pilot runs
- Commission disbursement TAT ≤3–5 days from KPI close
- Monthly books closed within configurable target (e.g., 5 working days)
- GST returns auto-prepared with reviewed-and-filed workflow

---

## 20. Module Detail: R&D Field & Lab (SOW-09)

**Platform:** Mobile-first for field (offline support); Web for lab
**Persona:** Field R&D staff collecting soil samples, running trials, capturing evidence and testimonials; lab/data staff processing reports.
**Core Principle:** R&D staff = Ground execution + truth. AI = Intelligence + speed + scale.

### Key Screens
- Sample Collection App (GPS, photo, labels, voice notes, barcode/QR; capture in <60 seconds)
- Trial Management (plots: control vs test, crop stage, observations, photos, yields)
- Before/After Comparison Engine
- Report Generator (auto-generated from lab data, <10% manual edits required)
- Case Study Builder (AI-generated case studies and video scripts from field data)
- Data Quality Panel (outlier detection, missing fields)

### KPIs Tracked
Total soil tests per month, turnaround time for reports (target: ≤5 days), conversion rate of farmers post-report, field trials initiated per month, trial completion rate, before/after comparison completion rate (target: ≥80%), data accuracy rate, fully documented cases, videos/reels produced per month (target: ≥10 per region).

### AI Capabilities
- Farmer priority scoring for sampling (AI-driven daily visit list)
- Auto-report generation from soil test data
- Before/after image and metric comparison
- Case study and video script generation (LLM) — ≥5 case studies + ≥10 video scripts per month per region
- Anomaly detection in soil data
- Conversion probability post-report

### Additional Data Models
```
Sample: id, farmer_id, gps, photos, labels, status, lab_id
SoilTest: id, sample_id, results_json, generated_report_url
Trial: id, farmer_id, plots[], start_date, end_date, status
TrialObservation: id, trial_id, date, photos, notes, metrics
CaseStudy: id, farmer_id, before, after, narrative, media[]
```

### Integrations
Farmer master, Marketing content engine, Village/Panchayat field modules (conversion hand-off), Lab systems or CSV import.

### Non-Functional
Offline support, geo-tagging, photo compression. Lab data import via CSV/API.

---

## 21. Module Detail: Marketing Command (SOW-10)

**Platform:** Web-first + Mobile view
**Persona:** Marketing Lead and team responsible for app growth, social campaigns, content, lead generation, CPL, retention, field campaigns, and telecalling coordination.
**Core Principle:** AI = Decision Support + Automation Engine. Marketing = Execution + Human Intelligence + Trust Builder.

### Key Screens
- Marketing Command Center
- Campaign Planner (channel, audience, creatives, budget, expected outcome)
- Content Generator
- Lead Dashboard (source, score, stage, owner, conversion)
- CPL & ROI Panel
- Retention Campaigns
- Calendar Completion tracker

### KPIs Tracked
Dhatu App new downloads, social media campaign performance, content published (count + completion), farmer retention rate, cost per lead, field campaigns executed, telecalling productivity, marketing calendar completion %, lead generation volume and quality.

### AI Capabilities
- Campaign recommendation engine with expected ROI ("Run X campaigns in Village Y")
- Farmer segmentation (high-value, at-risk, early-adopter)
- Lead scoring
- Content generation (LLM) in local languages (Kannada/Tamil/Telugu/Hindi/English)
- Creative A/B testing orchestrator
- CPL anomaly detection

### Additional Data Models
```
Campaign: id, channel, audience, budget, schedule, creatives[], kpis
Lead: id, source_campaign_id, contact, score, stage, owner_id
ContentAsset: id, type, language, status, performance
CalendarItem: id, owner, due_date, status
```

### Integrations
Meta (Facebook/Instagram), Google Ads, YouTube, WhatsApp Business API, Dhatu App analytics, Telecalling and Field modules, Content DAM/storage.

### Acceptance Criteria
- CPL tracked daily per channel and campaign
- Lead scoring model achieves measurable lift over random routing
- AI generates and schedules drafts for every calendar slot
- Retention flows trigger within configurable windows after purchase/drop-off

---

## 22. Module Detail: Marketing Content Creation (SOW-11)

**Platform:** Web + Mobile
**Persona:** Content team responsible for shooting, scripting, publishing, and localizing content across social, WhatsApp, and field channels.
**Core Principle:** AI = Researcher + Strategist + Content Engine + Optimizer. Content Team = Executor + Storyteller + Local Trust Builder.

### Key Screens
- Content Calendar (monthly/weekly with auto-population)
- Script & Caption Generator (Kannada/Tamil/Telugu/Hindi/English)
- Publishing Workflow (draft → review → publish)
- Engagement Analytics (platform-wise)
- Testimonial Pipeline (farmer shortlist, question sets, story structure, consent)
- A/B Testing harness

### KPIs Tracked
Content developed/posted/published, calendar completion %, ad campaign success rate, engagement rate (YouTube/Facebook/Instagram), leads and conversions per content asset, field testimonials collected, data accuracy (scientific basis), customer retention rate.

### AI Capabilities
- Multilingual content generation (scripts, captions, hooks)
- Crop-cycle aware calendar planning
- Engagement prediction and hook scoring
- Farmer testimonial candidate selection
- Scientific fact-check against agronomy knowledge base

### Additional Data Models
```
ContentAsset: id, type, platform, language, status, metrics
CalendarItem: id, linked_asset_id, due_date, owner, status
Testimonial: id, farmer_id, story, media[], publish_status
ABTest: id, variant_a, variant_b, winner
```

### Integrations
Marketing Command Module, Social platforms (Meta, YouTube, WhatsApp), DAM/storage, Agronomy KB (R&D).

### Acceptance Criteria
- Calendar completion >= target (e.g., 95%)
- Localized drafts generated in under 60 seconds per asset
- Every published asset has linked KPI metrics
- Fact-check blocks content that contradicts agronomy KB

---

## 23. Module Detail: Telecalling & Customer Care (SOW-12)

**Platform:** Web (agent cockpit) + light mobile
**Persona:** Telecalling agents and customer care staff converting leads, handling complaints, ensuring satisfaction, and driving retention.
**Core Principle:** AI = Intelligent Call Coach + Lead Prioritizer + Automation Engine. Team = Relationship Builder + Converter + Problem Solver.

### Key Screens
- Agent Cockpit (prioritized call list + dialer + dynamic script assistant)
- Retention Queue (drop-off risk, time-to-reorder, at-risk farmers)
- Complaint Desk (case management with SLA tracking)
- Agent Scoreboard (conversion, AHT, CSAT, FCR)
- Supervisor Live Monitoring

### KPIs Tracked
Calls per day, total and average call duration, conversion rate of farmers, customer satisfaction rate, data accuracy, retention rate.

### AI Capabilities
- Lead scoring and call prioritization (daily call list pre-sorted)
- Real-time call coaching (next-best-script, objection handling prompts)
- Sentiment and tone analysis (flags unhappy farmers)
- Call summarization and structured data extraction (auto-fills CRM post-call)
- Agent performance scoring
- Multilingual speech recognition (Kannada/Tamil/Telugu/Hindi)

### Additional Data Models
```
Call: id, agent_id, lead_id, start, end, outcome, sentiment
Lead: id, score, stage, owner_id, source, profile
ScriptTemplate: id, crop, issue, text
Complaint: id, farmer_id, status, SLA
```

### Integrations
Cloud-telephony / PBX (CTI), Marketing Lead Dashboard, Farmer master / CRM, Field modules (lead hand-off), WhatsApp for follow-ups.

### Non-Functional
- CTI integration with PBX/cloud-telephony
- Call recording consent and PII protection
- Web-first + light mobile for agents

### Acceptance Criteria
- Agents complete >= configurable calls/day with accurate disposition
- Auto-summary covers >= 95% of structured fields
- Sentiment flagging precision >= 80% on pilot
- Lead prioritization lifts conversion measurably vs FIFO baseline

---

## 24. Module Detail: Supply Channel — Exclusive Retailers (SOW-13)

**Platform:** Mobile-first (tablets supported) + Back-office Web
**Persona:** Taluk-level exclusive retailers acting as Soil Health Advisors + Sales Closers, tightly coordinated with Taluk and Panchayat staff.
**Core Principle:** Retailers must behave like Soil Health Advisors + Sales Closers, not shopkeepers.

### Key Screens
- Retailer Home (today's leads, walk-ins, sales target)
- Inventory & Reorder (stock tracker with reorder recommendations)
- Lead Inbox (from field staff, with response SLA)
- Sale/Invoice Capture (linked to farmer profile)
- Repeat Purchase Tracker
- Joint Activity Calendar (with Taluk/Panchayat staff)
- Credit & Payments workspace

### KPIs Tracked
Zero stock-out on fast-moving products, monthly sales target achievement, field-staff lead conversion rate (>=80%), daily walk-in engagement, weekly joint camps/meetings with field staff, repeat purchase rate (>=60%), real-time stock updates, product education delivered per farmer, credit discipline/timely payments, participation in taluk review meetings.

### AI Capabilities
- Stock-out prediction and reorder optimization
- Product and dosage recommendation per farmer (based on crop and soil report)
- Lead prioritization and assignment
- Conversion probability on each lead
- Dealer/retailer scorecard

### Additional Data Models
```
Retailer: id, taluk_id, status, credit_limit
RetailerStock: retailer_id, product_id, qty, reorder_point
LeadAssignment: lead_id, retailer_id, assigned_at, SLA
Sale: id, retailer_id, farmer_id, products[], amount, source (walkin/lead)
```

### Integrations
Taluk/Panchayat/Village field modules (lead handoff), District Dealer Management, Accounts (invoicing, credit, payments), R&D (soil reports), WhatsApp/SMS for farmer comms.

### Acceptance Criteria
- Zero stock-out on fast-moving SKUs in pilot for defined period
- Lead SLA response <= configurable hours
- Conversion on field leads >= 80%
- Repeat purchase rate >= 60% on tracked cohort

---

## 25. Documents Available

| File | Contents |
|------|----------|
| `00-Master-SOW-AI-CRM.docx` | Full system SOW covering all 13 roles |
| `01-SOW-Village-Staff.docx` | Village Staff module detailed spec |
| `02-SOW-Panchayat-Staff.docx` | Panchayat Head module detailed spec |
| `03-SOW-Taluk-Staff.docx` | Taluk Head module detailed spec |
| `04-SOW-District-Staff.docx` | District Head module detailed spec |
| `05-SOW-State-Staff.docx` | State Head module detailed spec ✅ |
| `06-SOW-HR-Staff.docx` | HR module detailed spec ✅ |
| `07-SOW-Admin-Staff.docx` | Admin & Operations module detailed spec ✅ |
| `08-SOW-Accounts-Finance-Staff.docx` | Accounts & Finance module detailed spec ✅ |
| `09-SOW-RD-Staff.docx` | R&D Field & Lab module detailed spec ✅ |
| `10-SOW-Marketing-Team-Overall.docx` | Marketing Command module detailed spec ✅ |
| `11-SOW-Marketing-Content-Creation-Team.docx` | Content Creation sub-module detailed spec ✅ |
| `12-SOW-Marketing-Telecalling-Customer-Care.docx` | Telecalling & Customer Care sub-module detailed spec ✅ |
| `13-SOW-Supply-Channel-Exclusive-Retailers.docx` | Exclusive Retailers module detailed spec ✅ |
| `Phase1_Execution_Plan.md` | Full Phase 1 technical execution plan (schema, APIs, infra, timeline) |

> All 13 role SOWs have now been provided and synthesized. This document is complete.

---

*Context version: 1.2 — April 2026*
*Synthesized from: Master SOW + all 13 role SOWs (01–13) + Phase 1 Execution Plan*

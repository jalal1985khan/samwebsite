# Phase 1 Execution Plan: AI-Driven CRM Core Platform
## From Scratch to Production-Ready

**Phase 1 Scope:** Core platform - Farmer Master, Product Catalogue, Auth, Audit, Basic KPI Pipeline
**Timeline:** 16-20 Weeks
**Team Size:** 8-12 engineers (Backend: 4, Frontend: 3, Mobile: 2, DevOps/QA: 2)

---

## Table of Contents
1. [Phase 1 Deliverables](#phase-1-deliverables)
2. [Technical Architecture](#technical-architecture)
3. [Infrastructure Setup](#infrastructure-setup)
4. [Database Schema Design](#database-schema-design)
5. [API Development Plan](#api-development-plan)
6. [Frontend Architecture](#frontend-architecture)
7. [AI/ML Pipeline Foundation](#aiml-pipeline-foundation)
8. [Security & Compliance](#security--compliance)
9. [DevOps & CI/CD](#devops--cicd)
10. [Testing Strategy](#testing-strategy)
11. [Timeline & Milestones](#timeline--milestones)
12. [Resource Requirements](#resource-requirements)

---

## Phase 1 Deliverables

### Core Deliverables
| Component | Description | Platform |
|-----------|-------------|----------|
| **Farmer Master** | CRUD operations, search, filtering, bulk import | Web + API |
| **Product Catalogue** | Product management, pricing, categorization | Web + API |
| **Authentication System** | SSO, RBAC, role-based access control | All |
| **Audit Trail** | Complete activity logging, data lineage | Backend |
| **Basic KPI Pipeline** | Data collection, aggregation, basic dashboards | Web + API |
| **Admin Dashboard** | User management, system configuration | Web |
| **Mobile App Foundation** | Base architecture, auth, offline sync | Android |

### Out of Scope for Phase 1
- Village/Panchayat/Taluk field modules (Phase 2)
- Advanced AI features (priority scoring, retention prediction)
- Marketing modules
- R&D module
- Supply Channel (retailer) app
- Advanced analytics/BI

---

## Technical Architecture

### Recommended Stack

#### Backend
```
Language: Node.js (TypeScript) or Python (FastAPI)
Framework: NestJS (Node) or FastAPI (Python)
API: REST + GraphQL (Apollo)
Authentication: JWT + OAuth2 + SSO (Auth0/AWS Cognito)
Caching: Redis
Message Queue: RabbitMQ or Apache Kafka
Search: Elasticsearch
```

#### Database
```
Primary DB: PostgreSQL 15+ (RDS/Aurora)
Document Store: MongoDB (for unstructured data)
Time Series: TimescaleDB (for KPI metrics)
Cache: Redis Cluster
File Storage: AWS S3 / MinIO
```

#### Frontend
```
Web: React 18 + TypeScript + Vite
UI Library: Ant Design or Chakra UI
State: Zustand or Redux Toolkit
Maps: Mapbox GL JS
Charts: Apache ECharts or Recharts
```

#### Mobile
```
Platform: React Native (cross-platform) or Native Android (Kotlin)
State: Redux Toolkit / RTK Query
Offline: WatermelonDB or Realm
Maps: React Native Maps
Push: Firebase Cloud Messaging
```

#### AI/ML
```
Framework: Python (FastAPI for serving)
ML: scikit-learn, TensorFlow Lite (for mobile)
LLM: OpenAI API / Claude / Local LLaMA
Vector DB: Pinecone or Weaviate
Pipeline: Apache Airflow or Prefect
```

#### DevOps
```
Cloud: AWS (recommended) or GCP
Container: Docker + Kubernetes (EKS/GKE)
CI/CD: GitHub Actions or GitLab CI
IaC: Terraform
Monitoring: Prometheus + Grafana + DataDog
Logging: ELK Stack or Loki
```

### System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         CDN (CloudFront)                        │
└─────────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────────┐
│                      API Gateway (Kong/AWS)                       │
│                   Rate Limiting, Auth, Routing                    │
└─────────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
┌───────▼──────┐    ┌────────▼────────┐    ┌──────▼──────┐
│  Web App     │    │  Mobile App     │    │  External   │
│  (React)     │    │  (React Native) │    │  APIs       │
└───────┬──────┘    └────────┬────────┘    └─────────────┘
        │                     │
        └─────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────────┐
│                    Backend Services (K8s)                       │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐  │
│  │ Auth    │ │ Farmer  │ │ Product │ │ KPI     │ │ Audit   │  │
│  │ Service │ │ Service │ │ Service │ │ Service │ │ Service │  │
│  └────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘  │
└─────┼─────────────┴─────────┴───────────┴─────────┴──────────┘
      │
┌─────▼──────────────────────────────────────────────────────────┐
│                      Data Layer                                │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐         │
│  │PostgreSQL│ │ MongoDB  │ │  Redis   │ │  S3      │         │
│  │ (RDS)    │ │          │ │ (Cache)  │ │ (Files)  │         │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘         │
└────────────────────────────────────────────────────────────────┘
```

---

## Infrastructure Setup

### Week 1-2: Foundation Setup

#### 1. Cloud Infrastructure (AWS)
```hcl
# Terraform Structure
/infrastructure
  /environments
    /dev
    /staging
    /prod
  /modules
    /vpc
    /eks
    /rds
    /s3
    /elasticache
    /iam
```

**Resources to Provision:**
- VPC with 3 AZs
- EKS Cluster (3-5 nodes, t3.medium for dev)
- RDS PostgreSQL (Multi-AZ, db.t3.medium)
- ElastiCache Redis (cluster mode)
- S3 Buckets (app-data, backups, logs)
- Application Load Balancer
- Route53 DNS
- IAM Roles & Policies

#### 2. Kubernetes Setup
```yaml
# Namespaces
- crm-production
- crm-staging
- crm-dev
- monitoring

# Core Components
- Ingress Controller (NGINX)
- Cert Manager (Let's Encrypt)
- External DNS
- Cluster Autoscaler
- Metrics Server
```

#### 3. Development Environment
```
Local Setup:
- Docker Desktop with Kubernetes
- Tilt or DevSpace for dev workflow
- Skaffold for build/deploy
- LocalStack for AWS services mocking
- pgAdmin / DBeaver for DB
- Postman / Insomnia for API testing
```

---

## Database Schema Design

### Core Entities

```sql
-- Organizations (Multi-tenant foundation)
CREATE TABLE organizations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    code VARCHAR(50) UNIQUE NOT NULL,
    type VARCHAR(50), -- 'manufacturer', 'distributor', etc.
    settings JSONB DEFAULT '{}',
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Hierarchical Structure (Village → State)
CREATE TABLE states (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    organization_id UUID REFERENCES organizations(id),
    name VARCHAR(255) NOT NULL,
    code VARCHAR(50) NOT NULL,
    geography GEOGRAPHY(MULTIPOLYGON),
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE districts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    state_id UUID REFERENCES states(id),
    name VARCHAR(255) NOT NULL,
    code VARCHAR(50) NOT NULL,
    geography GEOGRAPHY(MULTIPOLYGON),
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE taluks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    district_id UUID REFERENCES districts(id),
    name VARCHAR(255) NOT NULL,
    code VARCHAR(50) NOT NULL,
    geography GEOGRAPHY(MULTIPOLYGON),
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE panchayats (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    taluk_id UUID REFERENCES taluks(id),
    name VARCHAR(255) NOT NULL,
    code VARCHAR(50) NOT NULL,
    target_monthly DECIMAL(15,2) DEFAULT 0,
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE villages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    panchayat_id UUID REFERENCES panchayats(id),
    name VARCHAR(255) NOT NULL,
    code VARCHAR(50) NOT NULL,
    geography GEOGRAPHY(POINT),
    population INTEGER,
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP DEFAULT NOW()
);

-- Users & Roles (RBAC)
CREATE TABLE roles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(50) NOT NULL UNIQUE,
    permissions JSONB NOT NULL, -- ["farmer:read", "farmer:write", ...]
    hierarchy_level INTEGER NOT NULL, -- 1=State, 2=District, 3=Taluk, etc.
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    organization_id UUID REFERENCES organizations(id),
    role_id UUID REFERENCES roles(id),
    email VARCHAR(255) UNIQUE,
    phone VARCHAR(20) UNIQUE,
    password_hash VARCHAR(255),
    full_name VARCHAR(255) NOT NULL,
    status VARCHAR(20) DEFAULT 'active', -- active, inactive, suspended
    
    -- Location assignment (one of these based on role)
    state_id UUID REFERENCES states(id),
    district_id UUID REFERENCES districts(id),
    taluk_id UUID REFERENCES taluks(id),
    panchayat_id UUID REFERENCES panchayats(id),
    village_id UUID REFERENCES villages(id),
    
    -- Profile
    profile_image_url VARCHAR(500),
    language_preference VARCHAR(10) DEFAULT 'en',
    device_tokens JSONB DEFAULT '[]',
    last_login_at TIMESTAMP,
    
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Farmer Master
CREATE TABLE farmers (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    organization_id UUID REFERENCES organizations(id),
    
    -- Basic Info
    full_name VARCHAR(255) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    alternate_phone VARCHAR(20),
    email VARCHAR(255),
    
    -- Location
    village_id UUID REFERENCES villages(id),
    address TEXT,
    gps_location GEOGRAPHY(POINT),
    
    -- Land & Agriculture
    total_land_acres DECIMAL(10,2),
    cultivable_land_acres DECIMAL(10,2),
    primary_crop VARCHAR(100),
    secondary_crops JSONB DEFAULT '[]',
    soil_type VARCHAR(50),
    irrigation_type VARCHAR(50),
    
    -- Status & Segmentation
    status VARCHAR(20) DEFAULT 'lead', -- lead, prospect, customer, churned
    farmer_type VARCHAR(50), -- small, medium, large
    acquisition_source VARCHAR(100),
    
    -- Timestamps
    onboarded_by UUID REFERENCES users(id),
    onboarded_at TIMESTAMP,
    last_contact_at TIMESTAMP,
    last_purchase_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    
    -- Indexes
    CONSTRAINT unique_phone_per_org UNIQUE (organization_id, phone)
);

-- Farmer retention scores (computed)
CREATE TABLE farmer_retention_scores (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    farmer_id UUID REFERENCES farmers(id),
    score DECIMAL(5,2), -- 0-100
    risk_level VARCHAR(20), -- low, medium, high, critical
    factors JSONB, -- {"days_since_last_purchase": 45, ...}
    computed_at TIMESTAMP DEFAULT NOW(),
    next_compute_at TIMESTAMP
);

-- Product Catalogue
CREATE TABLE product_categories (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    organization_id UUID REFERENCES organizations(id),
    name VARCHAR(255) NOT NULL,
    code VARCHAR(50) NOT NULL,
    description TEXT,
    parent_id UUID REFERENCES product_categories(id),
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE products (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    organization_id UUID REFERENCES organizations(id),
    category_id UUID REFERENCES product_categories(id),
    
    -- Product Info
    name VARCHAR(255) NOT NULL,
    code VARCHAR(50) NOT NULL,
    sku VARCHAR(100),
    description TEXT,
    
    -- Pricing
    base_price DECIMAL(12,2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'INR',
    tax_rate DECIMAL(5,2) DEFAULT 18.00,
    
    -- Attributes
    unit VARCHAR(50), -- kg, liter, packet
    packaging_size DECIMAL(10,2),
    shelf_life_days INTEGER,
    storage_conditions VARCHAR(255),
    
    -- Status
    status VARCHAR(20) DEFAULT 'active', -- active, inactive, discontinued
    is_fast_mover BOOLEAN DEFAULT FALSE,
    
    -- Media
    images JSONB DEFAULT '[]',
    documents JSONB DEFAULT '[]',
    
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    
    CONSTRAINT unique_code_per_org UNIQUE (organization_id, code)
);

-- Product recommendations (AI-generated)
CREATE TABLE product_recommendations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    farmer_id UUID REFERENCES farmers(id),
    product_id UUID REFERENCES products(id),
    crop VARCHAR(100),
    soil_condition VARCHAR(100),
    confidence_score DECIMAL(5,2),
    recommended_dosage VARCHAR(255),
    generated_by VARCHAR(50), -- 'ai' or 'manual'
    generated_at TIMESTAMP DEFAULT NOW(),
    accepted_at TIMESTAMP,
    rejected_at TIMESTAMP
);

-- Audit Trail (Comprehensive)
CREATE TABLE audit_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    organization_id UUID REFERENCES organizations(id),
    
    -- Who
    user_id UUID REFERENCES users(id),
    user_email VARCHAR(255),
    user_role VARCHAR(50),
    
    -- What
    action VARCHAR(50) NOT NULL, -- CREATE, UPDATE, DELETE, LOGIN, EXPORT
    entity_type VARCHAR(50) NOT NULL, -- farmer, product, user, etc.
    entity_id UUID,
    
    -- Changes
    old_values JSONB,
    new_values JSONB,
    changed_fields JSONB,
    
    -- Context
    ip_address INET,
    user_agent TEXT,
    request_id VARCHAR(255),
    session_id VARCHAR(255),
    
    -- Timestamp
    created_at TIMESTAMP DEFAULT NOW(),
    
    -- Partition by month for performance
) PARTITION BY RANGE (created_at);

-- KPI Metrics (Time-series)
CREATE TABLE kpi_metrics (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    organization_id UUID REFERENCES organizations(id),
    
    metric_name VARCHAR(100) NOT NULL, -- farmers_onboarded, sales_volume, etc.
    metric_type VARCHAR(50), -- count, sum, average, percentage
    
    -- Dimensions
    entity_type VARCHAR(50), -- user, village, panchayat, etc.
    entity_id UUID,
    
    -- Values
    value DECIMAL(15,2),
    target DECIMAL(15,2),
    unit VARCHAR(50),
    
    -- Time
    period_type VARCHAR(20), -- daily, weekly, monthly
    period_start TIMESTAMP NOT NULL,
    period_end TIMESTAMP,
    
    -- Metadata
    metadata JSONB DEFAULT '{}',
    
    created_at TIMESTAMP DEFAULT NOW()
) PARTITION BY RANGE (period_start);

-- Indexes for performance
CREATE INDEX idx_farmers_org ON farmers(organization_id);
CREATE INDEX idx_farmers_village ON farmers(village_id);
CREATE INDEX idx_farmers_phone ON farmers(phone);
CREATE INDEX idx_farmers_status ON farmers(status);
CREATE INDEX idx_farmers_gps ON farmers USING GIST(gps_location);
CREATE INDEX idx_farmers_created ON farmers(created_at);

CREATE INDEX idx_users_org ON users(organization_id);
CREATE INDEX idx_users_role ON users(role_id);
CREATE INDEX idx_users_phone ON users(phone);

CREATE INDEX idx_audit_org ON audit_logs(organization_id);
CREATE INDEX idx_audit_user ON audit_logs(user_id);
CREATE INDEX idx_audit_entity ON audit_logs(entity_type, entity_id);
CREATE INDEX idx_audit_created ON audit_logs(created_at);

CREATE INDEX idx_kpi_org ON kpi_metrics(organization_id);
CREATE INDEX idx_kpi_name ON kpi_metrics(metric_name);
CREATE INDEX idx_kpi_period ON kpi_metrics(period_start, period_end);
CREATE INDEX idx_kpi_entity ON kpi_metrics(entity_type, entity_id);
```

### MongoDB Collections (Unstructured Data)
```javascript
// Farmer interactions/messages
farmer_interactions: {
  _id: ObjectId,
  farmer_id: UUID,
  type: "call|visit|message|camp",
  channel: "phone|whatsapp|sms|in-person",
  content: String,
  metadata: Object,
  created_at: Date
}

// Voice notes (transcribed)
voice_notes: {
  _id: ObjectId,
  farmer_id: UUID,
  user_id: UUID,
  audio_url: String,
  transcription: String,
  language: String,
  duration_seconds: Number,
  created_at: Date
}

// Photos with AI tags
photos: {
  _id: ObjectId,
  farmer_id: UUID,
  user_id: UUID,
  url: String,
  ai_tags: ["soil", "crop", "pest", "product"],
  gps_coordinates: { lat: Number, lng: Number },
  taken_at: Date
}
```

---

## API Development Plan

### API Structure
```
/api/v1
  /auth
    POST /login
    POST /logout
    POST /refresh
    POST /forgot-password
    POST /verify-phone
  
  /users
    GET / (list)
    POST / (create)
    GET /:id
    PUT /:id
    DELETE /:id
    GET /me
    PUT /me
    PUT /:id/assign-location
  
  /farmers
    GET / (list with filters)
    POST / (create)
    POST /bulk-import
    GET /:id
    PUT /:id
    DELETE /:id
    GET /:id/interactions
    POST /:id/interactions
    GET /:id/photos
    POST /:id/photos
    GET /nearby (geo-search)
  
  /products
    GET /
    POST /
    GET /:id
    PUT /:id
    DELETE /:id
    GET /:id/recommendations
  
  /kpi
    GET /dashboard
    GET /metrics
    POST /metrics (ingest)
    GET /reports/:type
  
  /audit
    GET /logs
    GET /entity/:type/:id
    GET /user/:id
    GET /export
  
  /admin
    GET /stats
    POST /users/bulk
    GET /organizations
    POST /organizations
```

### API Design Standards
```yaml
# OpenAPI 3.0 Spec Structure
openapi: 3.0.0
paths:
  /api/v1/farmers:
    get:
      summary: List farmers
      parameters:
        - name: village_id
          in: query
          schema:
            type: string
            format: uuid
        - name: status
          in: query
          schema:
            type: string
            enum: [lead, prospect, customer, churned]
        - name: search
          in: query
          description: Search by name or phone
        - name: lat
          in: query
          type: number
        - name: lng
          in: query
          type: number
        - name: radius
          in: query
          type: number
          description: Search radius in km
        - name: page
          in: query
          default: 1
        - name: limit
          in: query
          default: 20
          maximum: 100
      responses:
        200:
          description: Paginated list of farmers
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Farmer'
                  pagination:
                    $ref: '#/components/schemas/Pagination'
```

### GraphQL Schema (for complex queries)
```graphql
type Farmer {
  id: ID!
  fullName: String!
  phone: String!
  village: Village!
  location: GeoLocation
  landSize: Float
  crops: [String]
  status: FarmerStatus!
  retentionScore: Float
  interactions: [Interaction]
  photos: [Photo]
  createdAt: DateTime!
}

type Query {
  farmers(
    filter: FarmerFilter
    pagination: PaginationInput
  ): FarmerConnection!
  
  farmer(id: ID!): Farmer
  
  nearbyFarmers(
    location: GeoLocationInput!
    radius: Float!
    limit: Int = 20
  ): [Farmer]
  
  kpiDashboard(
    organizationId: ID!
    period: DateRange!
  ): KPIDashboard
}

type Mutation {
  createFarmer(input: CreateFarmerInput!): Farmer!
  updateFarmer(id: ID!, input: UpdateFarmerInput!): Farmer!
  bulkImportFarmers(file: Upload!): BulkImportResult!
  logInteraction(farmerId: ID!, input: InteractionInput!): Interaction!
}
```

---

## Frontend Architecture

### Web Application Structure
```
/src
  /app
    /(dashboard)
      layout.tsx
      page.tsx
      /farmers
        page.tsx
        /[id]
          page.tsx
        /new
          page.tsx
        /import
          page.tsx
      /products
      /users
      /kpi
      /audit
    /api
  /components
    /common
    /forms
    /maps
    /charts
    /tables
  /hooks
  /lib
    /api.ts
    /auth.ts
    /utils.ts
  /store
    /slices
  /types
  /styles
```

### Mobile App Structure (React Native)
```
/src
  /app
    /(auth)
      login.tsx
      forgot-password.tsx
    /(main)
      _layout.tsx
      index.tsx (dashboard)
      /farmers
        index.tsx
        [id].tsx
        new.tsx
      /tasks
      /profile
  /components
  /services
    /api.ts
    /auth.ts
    /sync.ts
    /storage.ts
  /hooks
  /store
  /utils
  /offline
    /database.ts
    /sync-manager.ts
```

### Key UI Components Needed
1. **Data Tables** - Sortable, filterable, exportable
2. **Forms** - Multi-step, validation, autosave
3. **Maps** - Farmer locations, coverage heatmaps
4. **Charts** - KPI trends, comparisons
5. **Bulk Import** - CSV/Excel upload with validation
6. **Photo Gallery** - Grid view, AI tags display
7. **Search** - Global search with filters

---

## AI/ML Pipeline Foundation

### Phase 1 AI Components (Basic)

#### 1. Data Ingestion Pipeline
```python
# Apache Airflow DAGs
/dags
  /data_ingestion
    farmer_data_sync.py
    kpi_aggregation.py
  /ml
    retention_scoring.py
    recommendation_engine.py
```

#### 2. Basic ML Models
```python
# Model Registry Structure
/models
  /retention
    predict.py
    train.py
    model.pkl
  /recommendations
    product_recommender.py
  /classification
    photo_classifier.py
```

#### 3. AI Features for Phase 1
| Feature | Type | Description |
|---------|------|-------------|
| **Photo Tagging** | Classification | Auto-tag soil, crop, pest, product photos |
| **Retention Scoring** | Regression | Basic score based on recency, frequency |
| **Product Recommendations** | Rule-based + ML | Simple crop-soil matching |
| **Data Validation** | Anomaly Detection | Flag invalid GPS, duplicate entries |

### AI Service Architecture
```
┌─────────────────────────────────────┐
│         AI Gateway (FastAPI)          │
└─────────────────────┬─────────────────┘
                      │
        ┌─────────────┼─────────────┐
        │             │             │
┌───────▼──────┐ ┌────▼─────┐ ┌────▼─────┐
│ Photo        │ │ Retention│ │ Product  │
│ Classifier   │ │ Scorer   │ │ Rec      │
│ (TensorFlow) │ │ (sklearn)│ │ (Hybrid) │
└──────────────┘ └──────────┘ └──────────┘
```

---

## Security & Compliance

### Security Framework

#### 1. Authentication & Authorization
```javascript
// JWT Token Structure
{
  "sub": "user_uuid",
  "org": "org_uuid",
  "role": "district_head",
  "permissions": ["farmer:read", "farmer:write", "kpi:read"],
  "iat": 1234567890,
  "exp": 1234571490,
  "jti": "unique_token_id"
}

// RBAC Implementation
const PERMISSIONS = {
  FARMER_READ: 'farmer:read',
  FARMER_WRITE: 'farmer:write',
  FARMER_DELETE: 'farmer:delete',
  PRODUCT_READ: 'product:read',
  PRODUCT_WRITE: 'product:write',
  KPI_READ: 'kpi:read',
  KPI_WRITE: 'kpi:write',
  USER_MANAGE: 'user:manage',
  AUDIT_READ: 'audit:read',
  ADMIN: 'admin:all'
};

const ROLE_PERMISSIONS = {
  state_head: ['farmer:read', 'kpi:read', ...],
  district_head: ['farmer:read', 'farmer:write', ...],
  // ... etc
};
```

#### 2. Data Security
```yaml
Encryption:
  At Rest:
    - RDS: AWS KMS encryption
    - S3: Server-side encryption
    - MongoDB: Client-side field encryption
  In Transit:
    - TLS 1.3 for all APIs
    - Certificate pinning for mobile

PII Protection:
  - Phone numbers: Masked in logs (***-***-1234)
  - Name: Partial masking in non-prod
  - Aadhar/PAN: Encrypted, only hash stored
  - GPS: Jitter for privacy (±100m)

Access Controls:
  - Row-level security (RLS) in PostgreSQL
  - Organization isolation
  - Field-level encryption for sensitive data
```

#### 3. Compliance Checklist
- [ ] **PDPB** (India's Data Protection) compliance
- [ ] **GDPR** (if EU data)
- [ ] **ISO 27001** controls
- [ ] **SOC 2 Type II** preparation
- [ ] **Audit trail** - 7 years retention
- [ ] **Data localization** - India-only storage
- [ ] **Right to deletion** - Farmer data erasure

---

## DevOps & CI/CD

### CI/CD Pipeline
```yaml
# .github/workflows/deploy.yml
name: Deploy

on:
  push:
    branches: [main, develop]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Setup Node.js
        uses: actions/setup-node@v3
      - name: Install dependencies
        run: npm ci
      - name: Lint
        run: npm run lint
      - name: Unit Tests
        run: npm run test:unit
      - name: Integration Tests
        run: npm run test:integration
      - name: Security Scan
        run: npm audit --audit-level=high
      
  build:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - name: Build Docker images
        run: |
          docker build -t crm-api:${{ github.sha }} ./api
          docker build -t crm-web:${{ github.sha }} ./web
      - name: Push to ECR
        run: |
          aws ecr push crm-api:${{ github.sha }}
          aws ecr push crm-web:${{ github.sha }}
      
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment: ${{ github.ref == 'refs/heads/main' && 'production' || 'staging' }}
    steps:
      - name: Deploy to EKS
        run: |
          kubectl set image deployment/api api=crm-api:${{ github.sha }}
          kubectl set image deployment/web web=crm-web:${{ github.sha }}
      - name: Migration
        run: kubectl exec deployment/api -- npm run migrate
      - name: Smoke Tests
        run: npm run test:smoke
```

### Monitoring & Alerting
```yaml
# Prometheus Rules
groups:
  - name: crm_alerts
    rules:
      - alert: HighErrorRate
        expr: rate(http_requests_total{status=~"5.."}[5m]) > 0.1
        for: 5m
        labels:
          severity: critical
        
      - alert: DatabaseConnectionsHigh
        expr: pg_stat_activity_count > 80
        for: 5m
        
      - alert: APILatencyHigh
        expr: histogram_quantile(0.95, http_request_duration_seconds) > 1
        for: 10m
```

---

## Testing Strategy

### Test Pyramid
```
        /\
       /  \      E2E Tests (Cypress/Playwright)
      /----\     
     /      \    Integration Tests (API)
    /--------\   
   /          \  Unit Tests (Jest/Vitest)
  /____________\
```

### Test Coverage Requirements
| Layer | Coverage | Tools |
|-------|----------|-------|
| Unit | 80%+ | Jest, Vitest |
| Integration | 70%+ | Supertest, Postman |
| E2E | Critical paths | Cypress, Playwright |
| Mobile | Core flows | Detox, Appium |
| Performance | Load testing | k6, Artillery |
| Security | OWASP Top 10 | Snyk, SonarQube |

### Test Environments
```
Development: Local machines + Docker
CI: GitHub Actions/GitLab CI
Staging: Mirror of production (smaller scale)
UAT: Client acceptance testing
Production: Live environment
```

---

## Timeline & Milestones

### 16-Week Execution Timeline

```
Week 1-2:   [INFRASTRUCTURE] Cloud setup, CI/CD, dev environments
Week 3-4:   [DATABASE] Schema design, migrations, seed data
Week 5-6:   [AUTH] Authentication, RBAC, user management
Week 7-8:   [CORE API] Farmer CRUD, search, bulk import
Week 9-10:  [PRODUCTS] Product catalogue, pricing
Week 11-12: [WEB UI] Admin dashboard, farmer management UI
Week 13-14: [MOBILE] Base app, auth, offline sync
Week 15:    [KPI] Basic metrics, dashboards
Week 16:    [TESTING] QA, UAT, performance testing
Week 17-18: [HARDENING] Security audit, bug fixes, docs
Week 19-20: [DEPLOY] Production deployment, monitoring
```

### Key Milestones

| Milestone | Week | Deliverables | Gates |
|-----------|------|--------------|-------|
| **M0: Foundation** | 2 | Infra ready, DB designed, CI/CD working | Architecture review |
| **M1: Auth Complete** | 4 | Login, RBAC, user mgmt working | Security review |
| **M2: Core API** | 8 | Farmer & Product APIs complete | API review, 80% test coverage |
| **M3: Web Ready** | 12 | Admin dashboard functional | UX review |
| **M4: Mobile Alpha** | 14 | Mobile app with sync | Performance test |
| **M5: Feature Complete** | 16 | All Phase 1 features | Feature sign-off |
| **M6: Production** | 20 | Live deployment, monitoring | Go-live approval |

### Sprint Breakdown (2-week sprints)

**Sprint 1: Infrastructure**
- AWS account setup
- Terraform modules
- EKS cluster
- CI/CD pipelines
- Development environment

**Sprint 2: Database & Auth**
- PostgreSQL schema
- Migration framework
- User/Role models
- JWT authentication
- Basic middleware

**Sprint 3: Farmer API - Part 1**
- Farmer CRUD endpoints
- Validation logic
- Unit tests

**Sprint 4: Farmer API - Part 2**
- Search & filtering
- Geo-location queries
- Bulk import (CSV)
- Photo upload

**Sprint 5: Product API**
- Product CRUD
- Categories
- Pricing
- Recommendations (basic)

**Sprint 6: Web Frontend - Part 1**
- React setup
- Authentication UI
- Layout components
- Farmer list view

**Sprint 7: Web Frontend - Part 2**
- Farmer detail view
- Forms (create/edit)
- Bulk import UI
- Maps integration

**Sprint 8: Mobile Foundation**
- React Native setup
- Navigation
- Auth screens
- Offline database

**Sprint 9: Mobile Features**
- Farmer list (offline)
- Farmer detail
- Add farmer (offline)
- Sync mechanism

**Sprint 10: KPI & Analytics**
- KPI aggregation pipeline
- Basic dashboards
- Charts
- Export reports

**Sprint 11: Audit & Security**
- Audit logging
- Data encryption
- PII masking
- Security testing

**Sprint 12: Integration & QA**
- End-to-end testing
- Performance testing
- Bug fixes
- Documentation

---

## Resource Requirements

### Team Structure
| Role | Count | Duration | Responsibility |
|------|-------|----------|----------------|
| **Engineering Lead** | 1 | Full | Architecture, code review |
| **Backend Engineers** | 3 | Full | API, database, integrations |
| **Frontend Engineers** | 2 | Full | Web dashboard |
| **Mobile Engineers** | 2 | Full | React Native app |
| **DevOps Engineer** | 1 | Full | Infra, CI/CD, monitoring |
| **QA Engineer** | 1 | Week 8+ | Testing, automation |
| **UI/UX Designer** | 1 | Part-time | Design system, mockups |
| **Product Manager** | 1 | Part-time | Requirements, priorities |
| **Data Engineer** | 1 | Week 10+ | KPI pipeline, analytics |

### Infrastructure Costs (Monthly Estimates)

**Development Environment:**
```
AWS Dev:
  - EKS: $200
  - RDS (db.t3.micro): $50
  - ElastiCache: $30
  - S3: $20
  - ALB: $25
  Total: ~$325/month
```

**Production Environment:**
```
AWS Production:
  - EKS (3 nodes, t3.large): $400
  - RDS (Multi-AZ, db.t3.medium): $200
  - ElastiCache (Redis): $100
  - S3 (storage + transfer): $150
  - ALB + CloudFront: $150
  - DataTransfer: $100
  Total: ~$1,100/month (scales with usage)
```

### Third-Party Services
| Service | Purpose | Est. Cost |
|---------|---------|-----------|
| Auth0/AWS Cognito | Authentication | $50-200/mo |
| Mapbox | Maps | $100-500/mo |
| Twilio | SMS/WhatsApp | Pay-per-use |
| SendGrid/SES | Email | $20-50/mo |
| Snyk | Security scanning | $50/mo |
| DataDog | Monitoring | $200-500/mo |
| OpenAI API | AI features | $100-300/mo |

---

## Risk Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| **Offline sync complexity** | High | Start with simple sync, test early on real devices |
| **Performance at scale** | High | Pagination, indexing, load testing from week 1 |
| **Multi-language support** | Medium | i18n framework from start, translation workflow |
| **Mobile fragmentation** | Medium | Target Android 8+, test on low-end devices |
| **Data migration** | Medium | Build import tools early, validate data quality |
| **Security vulnerabilities** | High | Security review at M1, pen-test before launch |
| **Team availability** | Medium | Cross-train, documentation, pair programming |

---

## Success Criteria for Phase 1

### Functional
- [ ] 10,000+ farmers can be onboarded
- [ ] Search response < 500ms
- [ ] Mobile app works offline for 1 day
- [ ] Bulk import 1,000 farmers in < 5 minutes
- [ ] 99.5% API uptime

### Performance
- [ ] API p95 latency < 200ms
- [ ] Mobile app cold start < 3 seconds
- [ ] Database queries < 100ms
- [ ] Photo upload < 10 seconds on 2G

### Security
- [ ] Zero critical vulnerabilities
- [ ] All PII encrypted at rest
- [ ] Complete audit trail for all changes
- [ ] RBAC working for all roles

### Business
- [ ] Admin users can manage farmers end-to-end
- [ ] Field staff can view farmers on mobile
- [ ] Basic KPIs visible in dashboard
- [ ] Client acceptance sign-off

---

## Next Steps

1. **Week 1 Kickoff:**
   - Finalize team assignments
   - Set up AWS accounts
   - Create GitHub repos
   - Architecture review meeting

2. **Immediate Decisions Needed:**
   - [ ] Confirm tech stack (Node.js vs Python)
   - [ ] Cloud provider (AWS vs GCP)
   - [ ] Mobile approach (React Native vs Native)
   - [ ] AI service provider (OpenAI vs local)

3. **Pre-Development:**
   - [ ] Finalize database schema
   - [ ] Create wireframes/mockups
   - [ ] Define API contracts
   - [ ] Set up development environments

---

*Document Version: 1.0*
*Created: April 2026*
*Next Review: Sprint Planning*

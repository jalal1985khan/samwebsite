# Phase 1 — Infrastructure & DevOps

**Phase:** 1 | **Weeks:** 1–2 | **Owner:** DevOps Engineer
**Stack:** AWS, Terraform, Docker, Kubernetes (EKS), GitHub Actions

---

## Context
This is the foundation everything else runs on. No other Phase 1 work can start until this is done.
Sets up cloud infrastructure, container orchestration, CI/CD pipelines, and local dev environments.

---

## Task Tracker

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| INF-01 | Create AWS account structure (dev/staging/prod) | 🔴 | P0 | Separate accounts per env |
| INF-02 | Write Terraform VPC module (3 AZs, public/private subnets) | 🔴 | P0 | |
| INF-03 | Provision EKS cluster (dev: t3.medium, 3 nodes) | 🔴 | P0 | |
| INF-04 | Provision RDS PostgreSQL 15 (Multi-AZ, db.t3.medium) | 🔴 | P0 | Enable KMS encryption |
| INF-05 | Provision ElastiCache Redis (cluster mode) | 🔴 | P0 | |
| INF-06 | Provision MongoDB Atlas (or DocumentDB) | 🔴 | P0 | |
| INF-07 | Create S3 buckets: app-data, backups, logs, media | 🔴 | P0 | Enable versioning + SSE |
| INF-08 | Set up Application Load Balancer + Route53 DNS | 🔴 | P0 | |
| INF-09 | Configure AWS KMS keys for RDS and S3 | 🔴 | P0 | |
| INF-10 | Set up IAM roles and policies (least privilege) | 🔴 | P0 | |
| INF-11 | Configure AWS Secrets Manager for all credentials | 🔴 | P0 | No secrets in code |
| INF-12 | Set up Kubernetes namespaces: crm-prod, crm-staging, crm-dev, monitoring | 🔴 | P0 | |
| INF-13 | Install NGINX Ingress Controller on EKS | 🔴 | P0 | |
| INF-14 | Install Cert Manager + configure Let's Encrypt TLS | 🔴 | P0 | TLS 1.3 only |
| INF-15 | Install Cluster Autoscaler + Metrics Server | 🔴 | P1 | |
| INF-16 | Set up GitHub Actions CI pipeline (lint → test → build → push ECR) | 🔴 | P0 | |
| INF-17 | Set up GitHub Actions CD pipeline (deploy to EKS on merge to main/develop) | 🔴 | P0 | |
| INF-18 | Configure ECR repositories for api, web, mobile-api, ai-service | 🔴 | P0 | |
| INF-19 | Set up Prometheus + Grafana on monitoring namespace | 🔴 | P1 | |
| INF-20 | Set up ELK Stack (Elasticsearch + Logstash + Kibana) for logging | 🔴 | P1 | |
| INF-21 | Configure Prometheus alerting rules (error rate, latency, DB connections) | 🔴 | P1 | |
| INF-22 | Write docker-compose for local development (postgres, mongo, redis) | 🔴 | P0 | All devs need this |
| INF-23 | Write developer onboarding README (env setup, local run, seed data) | 🔴 | P1 | |
| INF-24 | Configure Terraform remote state (S3 + DynamoDB lock) | 🔴 | P0 | |
| INF-25 | Set up staging environment (mirror of prod, smaller scale) | 🔴 | P1 | |

---

## Folder Structure
```
/infrastructure
  /environments
    /dev/main.tf
    /staging/main.tf
    /prod/main.tf
  /modules
    /vpc/
    /eks/
    /rds/
    /s3/
    /elasticache/
    /iam/
    /monitoring/
  terraform.tfvars.example
```

---

## Acceptance Criteria
- [ ] All three environments (dev/staging/prod) provisioned via Terraform
- [ ] EKS cluster running, `kubectl get nodes` returns healthy nodes
- [ ] RDS accessible from EKS pods only (no public access)
- [ ] CI pipeline runs on every PR: lint → test → build → push
- [ ] CD pipeline deploys to dev on merge to `develop`, prod on merge to `main`
- [ ] All secrets in AWS Secrets Manager, zero secrets in code or git
- [ ] TLS certificates auto-renewed via Cert Manager
- [ ] Grafana dashboard showing cluster health metrics
- [ ] Local docker-compose starts all services in < 2 minutes

---

## Dependencies
- None — this is the first task

## Blocks
- ALL other Phase 1 tasks

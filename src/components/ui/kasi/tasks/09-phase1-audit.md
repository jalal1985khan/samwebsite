# Phase 1 — Audit Trail

**Phase:** 1 | **Weeks:** 11–12 (parallel with Web UI) | **Owner:** Backend Engineer
**Stack:** FastAPI, PostgreSQL (audit_logs partitioned table)

---

## Context
Every data change in the system must be logged. This is a compliance requirement (7-year retention).
The audit service is a cross-cutting concern — all other services call it.
Must be async (fire-and-forget) so it never slows down the main request.

---

## Task Tracker

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| AUD-01 | Create `app/models/audit.py` — AuditLog SQLAlchemy model | 🔴 | P0 | |
| AUD-02 | Create `app/schemas/audit.py` — AuditLogResponse, AuditLogFilter schemas | 🔴 | P0 | |
| AUD-03 | Create `app/repositories/audit_repository.py` — insert, query with filters | 🔴 | P0 | |
| AUD-04 | Create `app/services/audit_service.py` — `log_action()` method | 🔴 | P0 | Async, non-blocking |
| AUD-05 | Implement audit logging as Celery task (fire-and-forget) | 🔴 | P0 | Never block main request |
| AUD-06 | Create audit middleware: auto-log all POST/PUT/DELETE requests | 🔴 | P0 | FastAPI middleware |
| AUD-07 | `GET /api/v1/audit/logs` — list audit logs with filters (admin only) | 🔴 | P0 | |
| AUD-08 | `GET /api/v1/audit/entity/:type/:id` — all changes to a specific entity | 🔴 | P0 | |
| AUD-09 | `GET /api/v1/audit/user/:id` — all actions by a specific user | 🔴 | P0 | |
| AUD-10 | `GET /api/v1/audit/export` — export audit logs as CSV (admin only) | 🔴 | P1 | |
| AUD-11 | Implement monthly partition creation (auto-create next month's partition) | 🔴 | P0 | Celery task, runs 25th of month |
| AUD-12 | Implement PII masking in audit log values (phone → `***-***-1234`) | 🔴 | P0 | |
| AUD-13 | Implement 7-year retention policy (archive + delete old partitions) | 🔴 | P1 | Celery task |
| AUD-14 | Log all auth events: login, logout, failed login, password reset | 🔴 | P0 | |
| AUD-15 | Log all farmer CRUD events with old_values + new_values diff | 🔴 | P0 | |
| AUD-16 | Log all product CRUD events | 🔴 | P0 | |
| AUD-17 | Log all user management events | 🔴 | P0 | |
| AUD-18 | Log all data export events | 🔴 | P0 | |
| AUD-19 | Write unit tests for audit service | 🔴 | P0 | |
| AUD-20 | Write integration tests for audit endpoints | 🔴 | P0 | |

---

## Audit Log Schema
```
action:       CREATE | UPDATE | DELETE | LOGIN | LOGOUT | LOGIN_FAILED | EXPORT | VIEW
entity_type:  farmer | product | user | organization | kpi | audit
old_values:   JSONB (previous state, null for CREATE)
new_values:   JSONB (new state, null for DELETE)
changed_fields: JSONB (list of field names that changed)
```

---

## Acceptance Criteria
- [ ] Every POST/PUT/DELETE request generates an audit log entry
- [ ] Audit logging never adds > 5ms to request latency (async)
- [ ] PII masked in all stored audit values
- [ ] Admin can filter logs by user, entity, action, date range
- [ ] Monthly partitions auto-created before month starts
- [ ] Export produces valid CSV with all required fields

---

## Dependencies
- DB-12 (audit_logs table)
- AUTH-03 (user context in requests)
- INF-14 (Celery for async logging)

## Blocks
- Nothing (cross-cutting, runs alongside all other tasks)

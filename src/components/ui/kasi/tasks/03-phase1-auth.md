# Phase 1 — Authentication & RBAC

**Phase:** 1 | **Weeks:** 5–6 | **Owner:** Backend Engineer
**Stack:** FastAPI, python-jose (JWT), passlib (bcrypt), PostgreSQL

---

## Context
Secure auth is the gate to every module. Every API endpoint depends on this.
Implements JWT-based auth with role + permissions embedded in the token.
RBAC must enforce geographic data isolation — a Taluk Head can only see their taluk's data.

---

## Task Tracker

### Backend — FastAPI Auth Service

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| AUTH-01 | Create `app/core/security.py` — JWT encode/decode, bcrypt hashing | 🔴 | P0 | |
| AUTH-02 | Create `app/core/config.py` — pydantic-settings for JWT_SECRET, TOKEN_EXPIRE, etc. | 🔴 | P0 | |
| AUTH-03 | Create `app/core/dependencies.py` — `get_current_user`, `require_permission` Depends | 🔴 | P0 | |
| AUTH-04 | Create `app/models/user.py` — SQLAlchemy User + Role models | 🔴 | P0 | |
| AUTH-05 | Create `app/schemas/auth.py` — LoginRequest, TokenResponse, UserResponse Pydantic schemas | 🔴 | P0 | |
| AUTH-06 | Create `app/repositories/user_repository.py` — get_by_email, get_by_phone, get_by_id | 🔴 | P0 | |
| AUTH-07 | Create `app/services/auth_service.py` — login, refresh, logout logic | 🔴 | P0 | |
| AUTH-08 | Create `app/routers/auth.py` — POST /api/v1/auth/login | 🔴 | P0 | |
| AUTH-09 | Create `app/routers/auth.py` — POST /api/v1/auth/refresh | 🔴 | P0 | |
| AUTH-10 | Create `app/routers/auth.py` — POST /api/v1/auth/logout (token blacklist via Redis) | 🔴 | P0 | |
| AUTH-11 | Create `app/routers/auth.py` — POST /api/v1/auth/forgot-password | 🔴 | P1 | OTP via SMS |
| AUTH-12 | Create `app/routers/auth.py` — POST /api/v1/auth/verify-otp | 🔴 | P1 | |
| AUTH-13 | Create `app/routers/auth.py` — POST /api/v1/auth/reset-password | 🔴 | P1 | |
| AUTH-14 | Create `app/routers/users.py` — GET /api/v1/users/me | 🔴 | P0 | |
| AUTH-15 | Create `app/routers/users.py` — GET/POST/PUT/DELETE /api/v1/users (admin only) | 🔴 | P0 | |
| AUTH-16 | Create `app/routers/users.py` — PUT /api/v1/users/:id/assign-location | 🔴 | P0 | |
| AUTH-17 | Implement JWT token structure: sub, org, role, permissions[], iat, exp, jti | 🔴 | P0 | |
| AUTH-18 | Implement token blacklist in Redis (for logout + revocation) | 🔴 | P0 | |
| AUTH-19 | Implement `require_permission` decorator/dependency for endpoint-level RBAC | 🔴 | P0 | |
| AUTH-20 | Implement geographic scope enforcement (org_id + location_id filter on all queries) | 🔴 | P0 | Critical for data isolation |
| AUTH-21 | Seed default roles: village_staff, panchayat_head, taluk_head, district_head, state_head, hr, admin, accounts, rd, marketing, telecalling, retailer, super_admin | 🔴 | P0 | |
| AUTH-22 | Write unit tests for JWT encode/decode, permission checks | 🔴 | P0 | |
| AUTH-23 | Write integration tests for all auth endpoints | 🔴 | P0 | |
| AUTH-24 | Rate limiting on login endpoint (5 attempts / 15 min per IP) | 🔴 | P0 | Via Redis |
| AUTH-25 | Log all login attempts (success + failure) to audit_logs | 🔴 | P0 | |

### Frontend — Next.js Auth

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| AUTH-26 | Create `app/(auth)/login/page.tsx` — login form (React Hook Form + Zod) | 🔴 | P0 | |
| AUTH-27 | Create `app/(auth)/forgot-password/page.tsx` | 🔴 | P1 | |
| AUTH-28 | Create `lib/auth.ts` — token storage (httpOnly cookie), refresh logic | 🔴 | P0 | No localStorage for tokens |
| AUTH-29 | Create Zustand auth store — user, permissions, isAuthenticated | 🔴 | P0 | |
| AUTH-30 | Create `middleware.ts` — Next.js route protection, redirect to login | 🔴 | P0 | |
| AUTH-31 | Create `hooks/useAuth.ts` — current user, logout, permission check helper | 🔴 | P0 | |
| AUTH-32 | Implement permission-based UI rendering (hide/show elements by permission) | 🔴 | P0 | |

### Mobile — Expo Auth

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| AUTH-33 | Create `app/(auth)/login.tsx` — login screen | 🔴 | P0 | |
| AUTH-34 | Create `lib/auth.ts` — token storage via Expo SecureStore | 🔴 | P0 | Never AsyncStorage for tokens |
| AUTH-35 | Create Zustand auth store for mobile | 🔴 | P0 | |
| AUTH-36 | Implement auto-refresh token on app foreground | 🔴 | P0 | |
| AUTH-37 | Implement certificate pinning for API calls | 🔴 | P0 | Security requirement |

---

## JWT Token Structure
```json
{
  "sub": "user_uuid",
  "org": "org_uuid",
  "role": "taluk_head",
  "permissions": ["farmer:read", "farmer:write", "kpi:read"],
  "location": { "type": "taluk", "id": "taluk_uuid" },
  "iat": 1234567890,
  "exp": 1234571490,
  "jti": "unique_token_id"
}
```

## Role → Permissions Map (seed data)
```
super_admin:     admin:all
state_head:      farmer:read, kpi:read, kpi:export, user:read, report:read
district_head:   farmer:read, farmer:write, kpi:read, user:read
taluk_head:      farmer:read, farmer:write, kpi:read, kpi:write
panchayat_head:  farmer:read, farmer:write, farmer:delete, kpi:write
village_staff:   farmer:read, farmer:write, interaction:write, photo:write
hr:              user:manage, candidate:manage, training:manage, payroll:read
admin:           asset:manage, inventory:manage, route:manage, vendor:manage
accounts:        invoice:manage, payment:manage, commission:manage, gst:manage
rd:              sample:manage, trial:manage, report:generate
marketing:       campaign:manage, lead:manage, content:manage
telecalling:     call:manage, lead:read, complaint:manage
retailer:        stock:manage, sale:manage, lead:read
```

---

## Acceptance Criteria
- [ ] Login returns JWT with correct role + permissions
- [ ] Expired token returns 401, refresh returns new token
- [ ] User from Org A cannot access Org B data (RLS + token scope)
- [ ] Taluk Head cannot see District Head data
- [ ] Rate limiting blocks brute force after 5 failed attempts
- [ ] All login events logged to audit_logs
- [ ] Frontend redirects unauthenticated users to login
- [ ] Mobile stores token in SecureStore, never AsyncStorage

---

## Dependencies
- DB-05 (roles table), DB-06 (users table)
- INF-05 (Redis for token blacklist)

## Blocks
- All API endpoints (every route needs auth middleware)
- Frontend dashboard
- Mobile app screens

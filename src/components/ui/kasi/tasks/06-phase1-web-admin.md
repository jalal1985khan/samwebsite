# Phase 1 — Web Admin Dashboard (Next.js)

**Phase:** 1 | **Weeks:** 11–12 | **Owner:** Frontend Engineers (2)
**Stack:** Next.js 14 (App Router), TypeScript, Radix UI, Tailwind CSS, TanStack Query, Zustand

---

## Context
The web admin dashboard is the primary interface for back-office roles in Phase 1.
It provides user management, farmer management, product catalogue, KPI dashboards, and audit log views.
Must follow the design system defined in project-standards.md exactly.

---

## Task Tracker

### Foundation & Design System

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| WEB-01 | Initialize Next.js 14 project with TypeScript strict mode | 🔴 | P0 | `npx create-next-app` |
| WEB-02 | Configure Tailwind CSS + design tokens in `tailwind.config.ts` | 🔴 | P0 | Colors, spacing, fonts |
| WEB-03 | Install and configure Radix UI primitives | 🔴 | P0 | |
| WEB-04 | Create `components/ui/` base components: Button, Input, Select, Dialog, Dropdown, Badge, Card, Skeleton, Tooltip | 🔴 | P0 | Radix + Tailwind + cva |
| WEB-05 | Create `components/layout/Sidebar.tsx` — role-aware navigation | 🔴 | P0 | Show/hide items by permission |
| WEB-06 | Create `components/layout/Header.tsx` — user avatar, org name, notifications bell | 🔴 | P0 | |
| WEB-07 | Create `components/layout/Breadcrumb.tsx` | 🔴 | P1 | |
| WEB-08 | Create `app/(dashboard)/layout.tsx` — sidebar + header shell | 🔴 | P0 | |
| WEB-09 | Configure `next-themes` for dark mode toggle | 🔴 | P0 | |
| WEB-10 | Configure `next-intl` for i18n (en, kn, ta, te, hi) | 🔴 | P0 | |
| WEB-11 | Create `lib/api.ts` — Axios instance with base URL, auth interceptor, refresh interceptor | 🔴 | P0 | |
| WEB-12 | Configure TanStack Query provider in root layout | 🔴 | P0 | |
| WEB-13 | Create `store/authStore.ts` — Zustand auth store | 🔴 | P0 | |
| WEB-14 | Create `middleware.ts` — route protection | 🔴 | P0 | |
| WEB-15 | Set up Sonner toast provider | 🔴 | P0 | |

### Auth Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| WEB-16 | `app/(auth)/login/page.tsx` — login form | 🔴 | P0 | RHF + Zod |
| WEB-17 | `app/(auth)/forgot-password/page.tsx` | 🔴 | P1 | |

### Dashboard Home

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| WEB-18 | `app/(dashboard)/page.tsx` — summary cards: total farmers, products, users, recent activity | 🔴 | P0 | |
| WEB-19 | Create `components/charts/KPICard.tsx` — metric card with trend indicator | 🔴 | P0 | Recharts sparkline |

### User Management

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| WEB-20 | `app/(dashboard)/users/page.tsx` — user list (admin only) | 🔴 | P0 | TanStack Table |
| WEB-21 | `app/(dashboard)/users/new/page.tsx` — create user form | 🔴 | P0 | Role + location assignment |
| WEB-22 | `app/(dashboard)/users/[id]/page.tsx` — user detail + edit | 🔴 | P0 | |
| WEB-23 | Create `components/forms/UserForm.tsx` | 🔴 | P0 | |

### Farmer Management

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| WEB-24 | `app/(dashboard)/farmers/page.tsx` — farmer list | 🔴 | P0 | Filters: status, village, search |
| WEB-25 | `app/(dashboard)/farmers/[id]/page.tsx` — farmer detail | 🔴 | P0 | Interactions timeline, photos |
| WEB-26 | `app/(dashboard)/farmers/new/page.tsx` — create farmer | 🔴 | P0 | |
| WEB-27 | `app/(dashboard)/farmers/import/page.tsx` — CSV bulk import | 🔴 | P0 | Drag-drop, validation errors |
| WEB-28 | Create `components/maps/FarmerMap.tsx` — Mapbox farmer location map | 🔴 | P1 | |

### Product Management

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| WEB-29 | `app/(dashboard)/products/page.tsx` — product list | 🔴 | P0 | |
| WEB-30 | `app/(dashboard)/products/[id]/page.tsx` — product detail | 🔴 | P0 | |
| WEB-31 | `app/(dashboard)/products/new/page.tsx` — create product | 🔴 | P0 | |

### KPI Dashboard

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| WEB-32 | `app/(dashboard)/kpi/page.tsx` — KPI overview dashboard | 🔴 | P0 | |
| WEB-33 | Create `components/charts/LineChart.tsx` — Recharts wrapper | 🔴 | P0 | |
| WEB-34 | Create `components/charts/BarChart.tsx` — Recharts wrapper | 🔴 | P0 | |
| WEB-35 | Create `components/charts/PieChart.tsx` — Recharts wrapper | 🔴 | P1 | |

### Audit Log

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| WEB-36 | `app/(dashboard)/audit/page.tsx` — audit log viewer (admin only) | 🔴 | P0 | Filterable by user, entity, date |

### Shared Components

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| WEB-37 | Create `components/tables/DataTable.tsx` — TanStack Table v8 wrapper with sort/filter/pagination | 🔴 | P0 | |
| WEB-38 | Create `components/ui/EmptyState.tsx` — illustration + CTA | 🔴 | P0 | |
| WEB-39 | Create `components/ui/ErrorState.tsx` — error + retry button | 🔴 | P0 | |
| WEB-40 | Create `components/ui/PageHeader.tsx` — title + actions slot | 🔴 | P0 | |
| WEB-41 | Create `components/ui/ConfirmDialog.tsx` — Radix AlertDialog for destructive actions | 🔴 | P0 | |
| WEB-42 | Write Vitest + React Testing Library tests for all UI components | 🔴 | P1 | |

---

## Acceptance Criteria
- [ ] All pages render correctly on 375px (mobile) and 1440px (desktop)
- [ ] Dark mode works across all pages
- [ ] All 5 locales load without missing translation keys
- [ ] Every list page has loading skeleton, empty state, and error state
- [ ] Role-based navigation: admin sees all, village staff sees only their screens
- [ ] Lighthouse score >= 85 on performance, accessibility, best practices

---

## Dependencies
- AUTH-26 to AUTH-32 (auth frontend)
- FM-27 to FM-37 (farmer hooks + components)
- PC-20 to PC-26 (product hooks + components)

## Blocks
- KPI dashboard (needs KPI pipeline)

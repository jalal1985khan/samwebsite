# Phase 1 — Mobile App Foundation (React Native / Expo)

**Phase:** 1 | **Weeks:** 13–14 | **Owner:** Mobile Engineers (2)
**Stack:** React Native, Expo (managed), TypeScript, WatermelonDB, TanStack Query, Zustand, React Native Paper

---

## Context
The mobile foundation is the base all field modules (Phase 2) will build on.
Phase 1 scope: auth, farmer list/detail/create, offline sync architecture, push notifications setup.
Offline-first is non-negotiable — the app must work a full day without connectivity.

---

## Task Tracker

### Project Setup

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MOB-01 | Initialize Expo managed project with TypeScript strict mode | 🔴 | P0 | `npx create-expo-app` |
| MOB-02 | Configure Expo Router (file-based navigation) | 🔴 | P0 | |
| MOB-03 | Install and configure React Native Paper (Material Design 3) | 🔴 | P0 | Theme tokens matching web design system |
| MOB-04 | Configure TanStack Query v5 provider | 🔴 | P0 | |
| MOB-05 | Configure Zustand stores | 🔴 | P0 | |
| MOB-06 | Create `lib/api.ts` — Axios instance with auth interceptor + offline queue | 🔴 | P0 | |
| MOB-07 | Configure i18next + react-i18next (en, kn, ta, te, hi) | 🔴 | P0 | |
| MOB-08 | Set up Expo Notifications (FCM) | 🔴 | P0 | |
| MOB-09 | Configure EAS Build for dev/staging/prod | 🔴 | P0 | |

### Offline Database (WatermelonDB)

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MOB-10 | Install and configure WatermelonDB | 🔴 | P0 | |
| MOB-11 | Define WatermelonDB schema: Farmer model | 🔴 | P0 | id, full_name, phone, village_id, status, is_synced, updated_at |
| MOB-12 | Define WatermelonDB schema: Interaction model | 🔴 | P0 | |
| MOB-13 | Define WatermelonDB schema: Task model (for Phase 2 prep) | 🔴 | P1 | |
| MOB-14 | Create `offline/database.ts` — WatermelonDB instance + schema | 🔴 | P0 | |
| MOB-15 | Create `offline/sync-manager.ts` — pull/push sync logic | 🔴 | P0 | Pull on open + every 15 min |
| MOB-16 | Implement conflict resolution: server wins for farmer master, local wins for interactions | 🔴 | P0 | |
| MOB-17 | Implement sync status indicator (syncing / synced / offline) | 🔴 | P0 | Show in app header |
| MOB-18 | Implement offline write queue: queue mutations when offline, flush when online | 🔴 | P0 | |

### Auth Screens

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MOB-19 | `app/(auth)/login.tsx` — login screen | 🔴 | P0 | RHF + Zod |
| MOB-20 | Create `lib/auth.ts` — token storage via Expo SecureStore | 🔴 | P0 | |
| MOB-21 | Create `store/authStore.ts` — Zustand auth store | 🔴 | P0 | |
| MOB-22 | Implement auto-refresh token on app foreground | 🔴 | P0 | |
| MOB-23 | Implement certificate pinning | 🔴 | P0 | Security requirement |
| MOB-24 | Implement biometric unlock (Face ID / fingerprint) as optional layer | 🔴 | P2 | |

### Main App Shell

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MOB-25 | `app/(main)/_layout.tsx` — bottom tab navigator | 🔴 | P0 | Dashboard, Farmers, Tasks, Profile |
| MOB-26 | `app/(main)/index.tsx` — dashboard home (summary cards) | 🔴 | P0 | |
| MOB-27 | `app/(main)/profile/index.tsx` — user profile + logout | 🔴 | P0 | |

### Farmer Screens (Mobile)

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MOB-28 | `app/(main)/farmers/index.tsx` — farmer list (from WatermelonDB, synced) | 🔴 | P0 | Search + filter |
| MOB-29 | `app/(main)/farmers/[id].tsx` — farmer detail | 🔴 | P0 | Interactions, photos |
| MOB-30 | `app/(main)/farmers/new.tsx` — create farmer form | 🔴 | P0 | Saves to WatermelonDB first |
| MOB-31 | Implement GPS capture on farmer create (Expo Location) | 🔴 | P0 | |
| MOB-32 | Implement photo capture (Expo Camera) + upload to S3 | 🔴 | P0 | Compress before upload |
| MOB-33 | Implement voice note recording (Expo Audio) + upload to S3 | 🔴 | P1 | |
| MOB-34 | Create `components/ui/FarmerCard.tsx` — list item component | 🔴 | P0 | |
| MOB-35 | Implement pull-to-refresh on farmer list | 🔴 | P0 | |

### Shared Components

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MOB-36 | Create `components/ui/SyncStatusBar.tsx` — sync indicator | 🔴 | P0 | |
| MOB-37 | Create `components/ui/OfflineBanner.tsx` — "You are offline" banner | 🔴 | P0 | |
| MOB-38 | Create `components/ui/LoadingSkeleton.tsx` | 🔴 | P0 | |
| MOB-39 | Create `components/ui/EmptyState.tsx` | 🔴 | P0 | |
| MOB-40 | Create `components/forms/FormField.tsx` — RHF + RN Paper Input wrapper | 🔴 | P0 | |

### Performance & Quality

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| MOB-41 | Cold start performance test: < 3 seconds on low-end Android (2GB RAM) | 🔴 | P0 | |
| MOB-42 | Photo upload test on 2G: < 10 seconds for 2MB photo | 🔴 | P0 | |
| MOB-43 | Offline test: create 10 farmers offline, sync when online, verify all saved | 🔴 | P0 | |
| MOB-44 | Write Jest + React Native Testing Library tests for core components | 🔴 | P1 | |

---

## Acceptance Criteria
- [ ] App cold starts in < 3 seconds on Android device with 2GB RAM
- [ ] Farmer list loads from WatermelonDB instantly (no network needed)
- [ ] Create farmer offline → comes online → farmer appears in server DB
- [ ] Sync status indicator always visible and accurate
- [ ] Photo upload completes in < 10 seconds on 2G connection
- [ ] Token stored in SecureStore, never AsyncStorage
- [ ] Certificate pinning blocks requests to non-approved hosts

---

## Dependencies
- AUTH-33 to AUTH-37 (mobile auth)
- FM-05 to FM-15 (farmer API endpoints)
- INF-08 (FCM setup)

## Blocks
- All Phase 2 field modules (Village, Panchayat, Taluk, etc.)

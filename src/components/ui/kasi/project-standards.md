# AI-Driven CRM — Project Standards & Coding Rules

> This steering file is the law for every agent working on this project.
> Read it fully before writing a single line of code. No exceptions.

---

## 1. The Stack — Non-Negotiable

These are the ONLY approved technologies. Do not suggest, introduce, or use alternatives.

### Frontend (Web)
| Concern | Library / Tool |
|---------|---------------|
| Framework | **Next.js 14+** (App Router) |
| Language | **TypeScript** (strict mode, no `any`) |
| UI Components | **Radix UI** primitives + **Tailwind CSS** for styling |
| Design Tokens | Tailwind config — single source of truth for colors, spacing, typography |
| Forms | **React Hook Form** + **Zod** for validation |
| State (server) | **TanStack Query v5** (React Query) |
| State (client) | **Zustand** (only for truly global UI state) |
| Tables | **TanStack Table v8** |
| Charts | **Recharts** |
| Maps | **Mapbox GL JS** (via `react-map-gl`) |
| Icons | **Lucide React** |
| Date handling | **date-fns** |
| HTTP client | **Axios** (with a shared instance in `lib/api.ts`) |
| Notifications | **Sonner** (toast) |

### Backend
| Concern | Library / Tool |
|---------|---------------|
| Language | **Python 3.11+** |
| Framework | **FastAPI** |
| ORM | **SQLAlchemy 2.0** (async) + **Alembic** for migrations |
| Validation | **Pydantic v2** |
| Auth | **python-jose** (JWT) + **passlib** (bcrypt) |
| Task queue | **Celery** + **Redis** as broker |
| HTTP client | **httpx** (async) |
| Testing | **pytest** + **pytest-asyncio** + **httpx** |
| Linting | **Ruff** + **mypy** |

### AI / ML Services
| Concern | Library / Tool |
|---------|---------------|
| Serving | **FastAPI** (separate AI service) |
| ML | **scikit-learn**, **TensorFlow Lite** (mobile inference) |
| LLM | **OpenAI API** (primary) — abstracted behind a service class so provider can swap |
| Vector DB | **Pinecone** |
| Pipelines | **Apache Airflow** |
| Speech-to-text | **Whisper API** (OpenAI) for multilingual (Kannada/Tamil/Telugu/Hindi) |

### Mobile
| Concern | Library / Tool |
|---------|---------------|
| Framework | **React Native** (Expo managed workflow) |
| Language | **TypeScript** (strict mode) |
| Navigation | **Expo Router** (file-based) |
| State (server) | **TanStack Query v5** |
| State (client) | **Zustand** |
| Offline DB | **WatermelonDB** |
| Forms | **React Hook Form** + **Zod** |
| UI | **React Native Paper** (Material Design 3) |
| Maps | **react-native-maps** |
| Push | **Expo Notifications** (FCM under the hood) |
| HTTP client | **Axios** (shared instance) |

### Databases & Infrastructure
| Concern | Tool |
|---------|------|
| Primary DB | **PostgreSQL 15+** (AWS RDS Aurora) |
| Document store | **MongoDB** (unstructured: interactions, voice notes, photos) |
| Cache | **Redis** |
| File storage | **AWS S3** |
| Search | **Elasticsearch** |
| Cloud | **AWS** |
| Containers | **Docker** + **Kubernetes (EKS)** |
| IaC | **Terraform** |
| CI/CD | **GitHub Actions** |
| Monitoring | **Prometheus + Grafana** |
| Logging | **ELK Stack** |

---

## 2. Project Structure — Follow Exactly

### Next.js Web App
```
/web
  /app
    /(auth)
      login/page.tsx
      forgot-password/page.tsx
    /(dashboard)
      layout.tsx
      page.tsx                        ← dashboard home
      /farmers/
        page.tsx                      ← list
        [id]/page.tsx                 ← detail
        new/page.tsx
        import/page.tsx
      /products/
      /users/
      /kpi/
      /audit/
  /components
    /ui/                              ← Radix UI + Tailwind primitives (Button, Dialog, etc.)
    /forms/                           ← reusable form components
    /tables/                          ← TanStack Table wrappers
    /charts/                          ← Recharts wrappers
    /maps/                            ← Mapbox wrappers
    /layout/                          ← Sidebar, Header, Breadcrumb
  /hooks/                             ← custom React hooks
  /lib
    api.ts                            ← Axios instance + interceptors
    auth.ts                           ← auth helpers
    utils.ts                          ← shared utilities
    validations.ts                    ← shared Zod schemas
  /store/                             ← Zustand stores (one file per domain)
  /types/                             ← shared TypeScript types/interfaces
  /styles
    globals.css
  tailwind.config.ts
  next.config.ts
```

### FastAPI Backend
```
/api
  /app
    /core
      config.py                       ← settings via pydantic-settings
      security.py                     ← JWT, password hashing
      database.py                     ← SQLAlchemy async engine + session
      dependencies.py                 ← FastAPI Depends() helpers
    /models/                          ← SQLAlchemy ORM models (one file per domain)
    /schemas/                         ← Pydantic v2 request/response schemas
    /routers/                         ← FastAPI routers (one file per domain)
    /services/                        ← business logic (one file per domain)
    /repositories/                    ← DB query layer (one file per domain)
    /tasks/                           ← Celery tasks
    /migrations/                      ← Alembic migration files
    main.py                           ← FastAPI app factory
  /tests
    /unit/
    /integration/
  Dockerfile
  requirements.txt
```

### React Native Mobile App
```
/mobile
  /app
    /(auth)
      login.tsx
    /(main)
      _layout.tsx
      index.tsx                       ← dashboard
      /farmers/
        index.tsx
        [id].tsx
        new.tsx
      /tasks/
      /profile/
  /components
    /ui/                              ← React Native Paper wrappers
    /forms/
    /maps/
  /hooks/
  /lib
    api.ts
    auth.ts
    sync.ts
  /store/
  /offline
    database.ts                       ← WatermelonDB schema + models
    sync-manager.ts
  /types/
```

---

## 3. Design System Rules (Web)

- **Color palette**: defined in `tailwind.config.ts` only. Never hardcode hex values in components.
- **Spacing**: use Tailwind spacing scale exclusively (`p-4`, `gap-6`, etc.). No inline `style` for spacing.
- **Typography**: use Tailwind typography classes. Font family set once in `globals.css`.
- **Radix UI usage**: always use Radix primitives unstyled, then apply Tailwind classes. Never override with inline styles.
- **Component variants**: use `class-variance-authority (cva)` for variant-based component styling.
- **Dark mode**: support from day one via Tailwind `dark:` classes. Use `next-themes` for toggling.
- **Responsive**: mobile-first breakpoints (`sm`, `md`, `lg`, `xl`). Every page must be usable on 375px width.
- **Accessibility**: all interactive Radix components are accessible by default — do not remove `aria-*` props or keyboard handlers.
- **Loading states**: every data-fetching component must have a skeleton loader (use `Skeleton` from `/components/ui/`).
- **Error states**: every data-fetching component must handle error state with a retry option.
- **Empty states**: every list/table must have a meaningful empty state illustration + CTA.

---

## 4. Coding Standards

### General
- TypeScript strict mode everywhere — no `any`, no `@ts-ignore` without a comment explaining why
- All functions must have explicit return types
- No magic numbers — use named constants
- No commented-out code in commits
- Every file has a single responsibility

### React / Next.js
- Use **Server Components** by default; add `"use client"` only when needed (event handlers, hooks, browser APIs)
- Data fetching in Server Components via TanStack Query's server-side prefetch pattern
- Forms: always use React Hook Form + Zod — never uncontrolled inputs or manual `useState` for form fields
- Never fetch data directly in a component — always go through a custom hook in `/hooks/`
- API calls only through the shared Axios instance in `lib/api.ts`
- No direct `localStorage` access — abstract through a utility

### FastAPI / Python
- All endpoints must have Pydantic v2 request and response schemas — no raw dicts
- All DB operations go through the repository layer — no raw SQL in routers or services
- Use `async def` for all route handlers and service methods
- All sensitive config via environment variables through `pydantic-settings` — never hardcoded
- Every router must be versioned under `/api/v1/`
- HTTP status codes must be explicit (`status_code=201`, etc.)
- All endpoints must be documented with `summary` and `description` in the decorator

### React Native
- Offline-first: every write operation must queue to WatermelonDB first, then sync
- Never block the UI thread — all heavy operations in background tasks
- Use Expo managed workflow — do not eject unless absolutely necessary and approved

---

## 5. API Contract Rules

- REST for CRUD operations; GraphQL only for complex nested queries (farmer + interactions + scores in one call)
- All REST responses follow this envelope:
```json
{
  "data": {},
  "pagination": { "page": 1, "limit": 20, "total": 500 },
  "meta": {}
}
```
- All error responses:
```json
{
  "error": {
    "code": "FARMER_NOT_FOUND",
    "message": "Human-readable message",
    "details": {}
  }
}
```
- Pagination: always cursor-based for mobile, offset-based acceptable for web admin tables
- All list endpoints support: `page`, `limit` (max 100), `sort`, `order`, `search`
- API versioning: `/api/v1/` — never break existing contracts, add new versions instead

---

## 6. Security Rules — Always Enforced

- JWT tokens must embed `role` and `permissions[]` — never re-query DB on every request for permissions
- Row-level security (RLS) in PostgreSQL for org isolation — every query must filter by `organization_id`
- Phone numbers masked in all logs: `***-***-1234`
- GPS coordinates: apply ±100m jitter before storing for privacy
- No PII in error messages or logs
- All S3 URLs must be pre-signed (never public bucket)
- TLS 1.3 only — no HTTP
- Mobile: certificate pinning enabled
- Secrets: AWS Secrets Manager or environment variables — never in code or git

---

## 7. Multilingual Rules

- All user-facing strings must go through the i18n system — no hardcoded English strings in components
- Web: use **next-intl**
- Mobile: use **i18next** with `react-i18next`
- Supported locales: `en`, `kn` (Kannada), `ta` (Tamil), `te` (Telugu), `hi` (Hindi)
- Translation files live in `/locales/{locale}/common.json`, `/locales/{locale}/{module}.json`
- AI-generated content (scripts, captions) must pass through the LLM with explicit language instruction

---

## 8. Offline / Sync Rules (Mobile)

- WatermelonDB is the single source of truth on device
- Sync strategy: pull changes from server on app open + every 15 minutes; push local changes immediately when online
- Conflict resolution: server wins for shared data (farmer master); local wins for user-created records (notes, photos) until synced
- Every model must have `is_synced: boolean` and `updated_at` fields
- Show sync status indicator in the app header at all times

---

## 9. Testing Rules

- Unit tests required for: all service layer functions, all Zod schemas, all utility functions
- Integration tests required for: all API endpoints (happy path + error cases)
- No PR merged with test coverage below 70% on new code
- Use `pytest` fixtures for DB setup/teardown — never use production DB
- Frontend: use **Vitest** + **React Testing Library** for component tests
- Mobile: use **Jest** + **React Native Testing Library**

---

## 10. Git & PR Rules

- Branch naming: `feature/`, `fix/`, `chore/`, `hotfix/`
- Commit messages: Conventional Commits (`feat:`, `fix:`, `chore:`, `docs:`, `refactor:`)
- Every PR must reference a task/issue
- No direct commits to `main` or `develop`
- PR must pass: lint, type-check, unit tests, integration tests before merge
- Database migrations must be reviewed separately — never auto-applied in CI to production

---

## 11. What NOT to Do — Hard Rules

| ❌ Never Do This | ✅ Do This Instead |
|-----------------|-------------------|
| Use `any` in TypeScript | Define proper types/interfaces |
| Use `useState` for form fields | Use React Hook Form |
| Use `useEffect` for data fetching | Use TanStack Query |
| Hardcode colors or spacing | Use Tailwind config tokens |
| Write raw SQL in routers | Use repository layer |
| Store secrets in code | Use env vars / AWS Secrets Manager |
| Use a new UI library not in the stack | Use Radix UI + Tailwind |
| Use `axios` directly in a component | Use the shared `lib/api.ts` instance |
| Create a new state management library | Use Zustand (client) or TanStack Query (server) |
| Use `moment.js` | Use `date-fns` |
| Use `class` components in React | Use functional components + hooks |
| Eject Expo without approval | Stay on managed workflow |
| Use `console.log` in production code | Use the structured logger |
| Skip loading/error/empty states | Always implement all three |
| Introduce a new library without updating this file | Update this file first, get approval |

---

## 12. Module-to-Platform Quick Reference

| Module | Web (Next.js) | Mobile (React Native) | Backend (FastAPI) |
|--------|--------------|----------------------|-------------------|
| Village Staff | ❌ | ✅ offline-first | ✅ |
| Panchayat Head | ✅ lite | ✅ | ✅ |
| Taluk / District / State | ✅ | ✅ | ✅ |
| HR / Admin / Accounts | ✅ primary | ✅ view-only | ✅ |
| R&D Field | ❌ | ✅ offline-first | ✅ |
| R&D Lab | ✅ primary | ❌ | ✅ |
| Marketing (all) | ✅ primary | ✅ view | ✅ |
| Telecalling | ✅ agent cockpit | ✅ light | ✅ + CTI |
| Retailers | ✅ back-office | ✅ primary | ✅ |

---

*Standards version: 1.0 — April 2026*
*This file must be updated before any new library or pattern is introduced into the project.*

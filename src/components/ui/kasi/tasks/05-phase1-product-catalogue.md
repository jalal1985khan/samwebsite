# Phase 1 — Product Catalogue API

**Phase:** 1 | **Weeks:** 9–10 | **Owner:** Backend Engineer
**Stack:** FastAPI, SQLAlchemy, PostgreSQL

---

## Context
The Product Catalogue is the second core data entity.
All sales, recommendations, inventory, and commission calculations reference products.
Must support hierarchical categories, pricing, and basic rule-based recommendations.

---

## Task Tracker

### Backend — Product API

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| PC-01 | Create `app/models/product.py` — ProductCategory + Product + ProductRecommendation models | 🔴 | P0 | |
| PC-02 | Create `app/schemas/product.py` — all Pydantic request/response schemas | 🔴 | P0 | |
| PC-03 | Create `app/repositories/product_repository.py` | 🔴 | P0 | |
| PC-04 | Create `app/services/product_service.py` | 🔴 | P0 | |
| PC-05 | `GET /api/v1/products` — list with filters: category_id, status, is_fast_mover, search | 🔴 | P0 | |
| PC-06 | `POST /api/v1/products` — create product (admin/marketing only) | 🔴 | P0 | |
| PC-07 | `GET /api/v1/products/:id` — product detail | 🔴 | P0 | |
| PC-08 | `PUT /api/v1/products/:id` — update product | 🔴 | P0 | |
| PC-09 | `DELETE /api/v1/products/:id` — soft delete (status = 'discontinued') | 🔴 | P0 | |
| PC-10 | `GET /api/v1/product-categories` — list all categories (tree structure) | 🔴 | P0 | |
| PC-11 | `POST /api/v1/product-categories` — create category | 🔴 | P0 | |
| PC-12 | `GET /api/v1/products/:id/recommendations` — get AI/rule-based recommendations for a farmer | 🔴 | P1 | Requires farmer_id query param |
| PC-13 | `POST /api/v1/products/:id/recommendations` — store recommendation result | 🔴 | P1 | |
| PC-14 | Implement rule-based recommendation engine: match product to crop + soil_type | 🔴 | P1 | Phase 1 basic version |
| PC-15 | Implement product image upload to S3 (pre-signed URL) | 🔴 | P1 | |
| PC-16 | Implement product search (name, code, SKU) | 🔴 | P0 | |
| PC-17 | Seed product catalogue: bio-fertilizer product categories + sample products | 🔴 | P0 | |
| PC-18 | Write unit tests for product service | 🔴 | P0 | |
| PC-19 | Write integration tests for all product endpoints | 🔴 | P0 | |

### Frontend — Product Management UI

| ID | Task | Status | Priority | Notes |
|----|------|--------|----------|-------|
| PC-20 | Create `hooks/useProducts.ts` — TanStack Query hooks | 🔴 | P0 | |
| PC-21 | Create `app/(dashboard)/products/page.tsx` — product list | 🔴 | P0 | |
| PC-22 | Create `app/(dashboard)/products/[id]/page.tsx` — product detail | 🔴 | P0 | |
| PC-23 | Create `app/(dashboard)/products/new/page.tsx` — create product form | 🔴 | P0 | |
| PC-24 | Create `components/forms/ProductForm.tsx` — reusable form | 🔴 | P0 | |
| PC-25 | Create category tree selector component | 🔴 | P1 | Radix UI Select + tree |
| PC-26 | Implement skeleton, empty, and error states | 🔴 | P0 | |

---

## Data Model Reference
```
product_categories: id, organization_id, name, code, description, parent_id
products: id, organization_id, category_id, name, code, sku, description,
          base_price, currency, tax_rate, unit, packaging_size,
          shelf_life_days, storage_conditions, status, is_fast_mover,
          images[], documents[]
product_recommendations: id, farmer_id, product_id, crop, soil_condition,
                         confidence_score, recommended_dosage, generated_by
```

---

## Acceptance Criteria
- [ ] Product CRUD works with correct permissions (admin/marketing can write, others read)
- [ ] Category tree renders correctly (parent → child hierarchy)
- [ ] Rule-based recommendations return relevant products for a given crop + soil type
- [ ] Product search returns results in < 200ms
- [ ] Fast-mover flag visible and filterable in list

---

## Dependencies
- DB-09 (product_categories), DB-10 (products)
- AUTH-03 (auth dependencies)

## Blocks
- Retailer module (stock management)
- Admin module (inventory)
- Accounts module (invoicing)

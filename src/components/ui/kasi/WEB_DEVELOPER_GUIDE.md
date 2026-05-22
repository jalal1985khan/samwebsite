# Web Admin Dashboard — Developer Quick Reference

## 🎯 Quick Start

```bash
cd web
npm install
npm run dev
```

Open http://localhost:3000 and log in with any role (mock auth).

---

## 📁 Project Structure

```
web/
├── app/
│   ├── (auth)/
│   │   └── login/page.tsx          ← Login page
│   ├── dashboard/
│   │   ├── page.tsx                ← Dashboard home
│   │   ├── farmers/
│   │   │   ├── page.tsx            ← Farmers list
│   │   │   ├── new/page.tsx        ← Create farmer
│   │   │   ├── [id]/page.tsx       ← Farmer detail
│   │   │   └── import/page.tsx     ← Bulk import (placeholder)
│   │   ├── products/
│   │   │   ├── page.tsx            ← Products list
│   │   │   ├── new/page.tsx        ← Create product
│   │   │   └── [id]/page.tsx       ← Product detail
│   │   ├── users/
│   │   │   ├── page.tsx            ← Users list
│   │   │   └── new/page.tsx        ← Create user
│   │   ├── audit/page.tsx          ← Audit log
│   │   ├── kpi/page.tsx            ← KPI & analytics
│   │   ├── hr/page.tsx             ← HR (coming soon)
│   │   ├── admin/page.tsx          ← Admin (coming soon)
│   │   ├── accounts/page.tsx       ← Accounts (coming soon)
│   │   ├── rd/page.tsx             ← R&D (coming soon)
│   │   ├── marketing/page.tsx      ← Marketing (coming soon)
│   │   ├── telecalling/page.tsx    ← Telecalling (coming soon)
│   │   ├── retailers/page.tsx      ← Retailers (coming soon)
│   │   ├── village/page.tsx        ← Village (coming soon)
│   │   └── layout.tsx              ← Dashboard layout
│   ├── layout.tsx                  ← Root layout
│   ├── page.tsx                    ← Home page
│   └── globals.css                 ← Global styles
├── components/
│   ├── dashboard/
│   │   ├── KPICard.tsx
│   │   ├── FarmerTrendChart.tsx
│   │   ├── StatusDistributionChart.tsx
│   │   ├── RevenueTrendChart.tsx
│   │   ├── RecentActivity.tsx
│   │   └── AtRiskFarmers.tsx
│   ├── farmers/
│   │   ├── FarmerForm.tsx          ← Reusable form
│   │   ├── FarmersTable.tsx        ← Table with edit/delete
│   │   └── LogInteractionDialog.tsx
│   ├── layout/
│   │   ├── Header.tsx              ← Page header
│   │   ├── Sidebar.tsx
│   │   └── Navigation.tsx
│   └── ui/
│       ├── button.tsx
│       ├── card.tsx
│       ├── badge.tsx
│       ├── dialog.tsx
│       ├── alert-dialog.tsx
│       ├── input.tsx
│       ├── select.tsx
│       ├── tabs.tsx
│       ├── tooltip.tsx
│       └── ... (other Radix UI primitives)
├── hooks/
│   └── (custom React hooks)
├── lib/
│   ├── api.ts                      ← Axios instance (for future API calls)
│   ├── auth.ts                     ← Auth helpers
│   ├── mock-data.ts                ← Mock data for all modules
│   ├── rbac.ts                     ← RBAC definitions
│   ├── types.ts                    ← TypeScript types
│   └── utils.ts                    ← Utility functions
├── store/
│   ├── authStore.ts                ← Auth + RBAC
│   ├── farmerStore.ts              ← Farmers + interactions
│   ├── productStore.ts             ← Products
│   ├── userStore.ts                ← Users
│   └── auditStore.ts               ← Audit logs
├── styles/
│   └── globals.css
├── tailwind.config.ts
├── next.config.ts
├── tsconfig.json
└── package.json
```

---

## 🔄 Common Patterns

### **1. Creating a New Page with CRUD**

```typescript
// app/dashboard/[module]/page.tsx
"use client";

import { useState } from "react";
import { Header } from "@/components/layout/Header";
import { useAuthStore } from "@/store/authStore";
import { use[Module]Store } from "@/store/[module]Store";

export default function [Module]Page() {
  const { can } = useAuthStore();
  const { items, updateItem, deleteItem } = use[Module]Store();
  const [search, setSearch] = useState("");

  // Filter, sort, etc.
  const filtered = items.filter(/* ... */);

  return (
    <div className="flex flex-1 flex-col overflow-hidden">
      <Header title="[Module]" subtitle="..." />
      <div className="flex-1 overflow-y-auto p-6">
        {/* Your content */}
      </div>
    </div>
  );
}
```

### **2. Using Zustand Store**

```typescript
import { use[Module]Store } from "@/store/[module]Store";

export function MyComponent() {
  const { items, addItem, updateItem, deleteItem } = use[Module]Store();

  // Read
  const item = items.find(i => i.id === "123");

  // Create
  addItem({ id: "new", name: "..." });

  // Update
  updateItem("123", { name: "Updated" });

  // Delete
  deleteItem("123");

  return <div>{/* ... */}</div>;
}
```

### **3. RBAC Permission Check**

```typescript
import { useAuthStore } from "@/store/authStore";

export function MyComponent() {
  const { can } = useAuthStore();

  return (
    <>
      {can("farmer:read") && <div>Can read farmers</div>}
      {can("farmer:write") && <Button>Edit</Button>}
      {can("farmer:delete") && <Button>Delete</Button>}
    </>
  );
}
```

### **4. Form with Validation**

```typescript
import { useState } from "react";
import { Input, FormField } from "@/components/ui/input";
import { Button } from "@/components/ui/button";

export function MyForm() {
  const [form, setForm] = useState({ name: "", email: "" });
  const [errors, setErrors] = useState<Partial<typeof form>>({});

  function validate() {
    const e: Partial<typeof form> = {};
    if (!form.name.trim()) e.name = "Name is required";
    if (!form.email.includes("@")) e.email = "Valid email required";
    return e;
  }

  function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    const errs = validate();
    if (Object.keys(errs).length > 0) {
      setErrors(errs);
      return;
    }
    // Submit
  }

  return (
    <form onSubmit={handleSubmit}>
      <FormField label="Name" required error={errors.name}>
        <Input
          value={form.name}
          onChange={(e) => {
            setForm(f => ({ ...f, name: e.target.value }));
            setErrors(e => ({ ...e, name: "" }));
          }}
          error={errors.name}
        />
      </FormField>
      <Button type="submit">Submit</Button>
    </form>
  );
}
```

### **5. Dialog with Form**

```typescript
import { Dialog, DialogContent, DialogHeader, DialogTitle } from "@/components/ui/dialog";

export function MyDialog() {
  const [open, setOpen] = useState(false);
  const [saving, setSaving] = useState(false);
  const [success, setSuccess] = useState(false);

  function handleSave() {
    setSaving(true);
    setTimeout(() => {
      // Update store
      setSaving(false);
      setSuccess(true);
      setTimeout(() => {
        setOpen(false);
        setSuccess(false);
      }, 900);
    }, 600);
  }

  return (
    <Dialog open={open} onOpenChange={setOpen}>
      <DialogContent>
        <DialogHeader>
          <DialogTitle>Edit Item</DialogTitle>
        </DialogHeader>
        {success ? (
          <div className="flex flex-col items-center gap-3 py-8">
            <div className="flex h-12 w-12 items-center justify-center rounded-full bg-green-100">
              <svg className="h-6 w-6 text-green-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
              </svg>
            </div>
            <p className="font-semibold">Saved!</p>
          </div>
        ) : (
          <form onSubmit={(e) => { e.preventDefault(); handleSave(); }}>
            {/* Form fields */}
            <Button type="submit" disabled={saving}>
              {saving ? "Saving..." : "Save"}
            </Button>
          </form>
        )}
      </DialogContent>
    </Dialog>
  );
}
```

### **6. AlertDialog for Confirmation**

```typescript
import { AlertDialog, AlertDialogAction, AlertDialogCancel, AlertDialogContent, AlertDialogDescription, AlertDialogFooter, AlertDialogHeader, AlertDialogTitle } from "@/components/ui/alert-dialog";

export function MyDeleteButton() {
  const [open, setOpen] = useState(false);

  function handleDelete() {
    // Delete from store
    setOpen(false);
  }

  return (
    <>
      <Button onClick={() => setOpen(true)}>Delete</Button>
      <AlertDialog open={open} onOpenChange={setOpen}>
        <AlertDialogContent>
          <AlertDialogHeader>
            <AlertDialogTitle>Delete Item?</AlertDialogTitle>
            <AlertDialogDescription>
              This action cannot be undone.
            </AlertDialogDescription>
          </AlertDialogHeader>
          <AlertDialogFooter>
            <AlertDialogCancel>Cancel</AlertDialogCancel>
            <AlertDialogAction
              className="bg-destructive text-destructive-foreground hover:bg-destructive/90"
              onClick={handleDelete}
            >
              Delete
            </AlertDialogAction>
          </AlertDialogFooter>
        </AlertDialogContent>
      </AlertDialog>
    </>
  );
}
```

---

## 🎨 Styling Guide

### **Tailwind Classes**

```typescript
// Spacing
<div className="p-4 m-2 gap-3">

// Colors
<div className="bg-primary text-white">
<div className="bg-muted text-muted-foreground">
<div className="bg-destructive text-destructive-foreground">

// Responsive
<div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3">

// Hover/Focus
<button className="hover:bg-muted focus:ring-2 focus:ring-primary">

// Transitions
<div className="transition-colors hover:bg-muted/80">
```

### **Design Tokens** (in `tailwind.config.ts`)

```typescript
// Colors
primary, secondary, destructive, warning, success, info
foreground, muted-foreground, border, background, card

// Spacing
0, 1, 2, 3, 4, 6, 8, 12, 16, 20, 24, 32

// Breakpoints
sm: 640px, md: 768px, lg: 1024px, xl: 1280px
```

---

## 🔗 Connecting to Real APIs

When backend APIs are ready:

1. **Update `lib/api.ts`** with real endpoints
2. **Replace mock data** with API calls using TanStack Query
3. **Update stores** to use API instead of mock data

Example:

```typescript
// Before (mock)
const { farmers } = useFarmerStore();

// After (API)
const { data: farmers } = useQuery({
  queryKey: ["farmers"],
  queryFn: () => api.get("/api/v1/farmers"),
});
```

---

## 🧪 Testing

```bash
# Run tests
npm run test

# Run tests in watch mode
npm run test:watch

# Run linter
npm run lint

# Type check
npm run type-check
```

---

## 📦 Dependencies

- **Next.js 16** — React framework
- **React 19** — UI library
- **TypeScript** — Type safety
- **Tailwind CSS** — Styling
- **Radix UI** — Accessible components
- **Zustand** — State management
- **React Hook Form** — Form handling
- **Zod** — Schema validation
- **date-fns** — Date formatting
- **Lucide React** — Icons
- **Axios** — HTTP client (for future API calls)

---

## 🚀 Deployment

```bash
# Build for production
npm run build

# Start production server
npm run start
```

---

## 📚 Resources

- [Next.js Docs](https://nextjs.org/docs)
- [React Docs](https://react.dev)
- [Tailwind CSS Docs](https://tailwindcss.com/docs)
- [Radix UI Docs](https://www.radix-ui.com/docs)
- [Zustand Docs](https://github.com/pmndrs/zustand)
- [React Hook Form Docs](https://react-hook-form.com)
- [Zod Docs](https://zod.dev)

---

## 🐛 Troubleshooting

### **Build fails**
```bash
rm -rf .next node_modules
npm install
npm run build
```

### **TypeScript errors**
```bash
npm run type-check
```

### **Styling issues**
- Check `tailwind.config.ts` for design tokens
- Ensure Tailwind CSS is imported in `globals.css`
- Use `@apply` for custom component styles

### **State not updating**
- Check Zustand store is imported correctly
- Verify store method is called (not just referenced)
- Check browser DevTools for store state

---

**Last Updated:** April 2026  
**Status:** Production Ready


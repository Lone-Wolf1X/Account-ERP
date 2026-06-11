# Nepal Anti-Fraud ERP - Ecosystem Tracker

This document tracks the deep execution steps for the entire project.

## Phase 1: Infrastructure & DevOps Setup
- [x] Initialize `docker-compose.yml` for local development.
- [x] Configure **PostgreSQL** container.
- [x] Configure **PgBouncer** container (Connection pooling for high concurrency).
- [x] Configure **Redis** container (for caching and background queues).

## Phase 2: Backend Foundation (FastAPI - Python)
- [x] Initialize Python Virtual Environment & `requirements.txt`.
- [x] Setup FastAPI core application structure (routers, dependencies, middleware).
- [ ] Setup **SQLAlchemy** (ORM) and **Alembic** (Migrations).
- [ ] Configure multi-tenant database connection strategy.
- [ ] Setup **Celery** for background task processing.

## Phase 3: Backend Core Engine (Auth & Tenancy)
- [ ] Implement JWT Authentication & User Management.
- [ ] Implement Role-Based Access Control (RBAC: Admin, Accountant, Cashier).
- [ ] Create Business/Tenant onboarding logic (PAN/VAT details).

## Phase 4: Backend Financial Engine (The Heart)
- [ ] Design Database Schema: `Accounts`, `JournalEntries`, `Transactions`.
- [ ] Implement strict Double-Entry accounting logic (Debits = Credits).
- [ ] Implement "Scenario" logic (Actuals vs. Draft/Provisional journals).
- [ ] Create API for generating Trial Balance, P&L, and Balance Sheet.
- [ ] Ensure strict Audit Logging (prevent hard deletes).

## Phase 5: Backend Billing & Inventory (IRD Compliance)
- [ ] Design Database Schema: `Products`, `InventoryBatches`, `Invoices`, `InvoiceItems`.
- [ ] Implement MRP and 13% VAT extraction mathematical functions.
- [ ] Implement POS Invoicing API (Inward/Outward tracking logic).
- [ ] Implement Annexure 13 Generation logic (Purchase/Sales Register).

## Phase 6: Frontend Foundation (Next.js - Web)
- [ ] Initialize Next.js project with Tailwind CSS & Shadcn UI.
- [ ] Setup Axios/React-Query for API communication with FastAPI.
- [ ] Implement Authentication screens (Login, Signup, JWT handling).
- [ ] Build the main Dashboard layout.

## Phase 7: Frontend Modules Development
- [ ] Build User & Role Management UI.
- [ ] Build Chart of Accounts & Ledger UI.
- [ ] Build POS / Billing UI (with MRP/VAT calculations).
- [ ] Build Inventory Management UI (Stock tracking, batches).
- [ ] Build Financial Reports UI (P&L, Balance Sheet viewing/export).

## Phase 8: Mobile App Foundation (React Native)
- [ ] Initialize React Native (Expo) project.
- [ ] Build Authentication & Basic Dashboard.
- [ ] Build Mobile POS Interface (for fast retail billing).

## Phase 9: AI & Fraud Detection (Future Scope)
- [ ] Setup Python ML environment inside the backend.
- [ ] Develop Import Cost vs MRP anomaly detection algorithms.

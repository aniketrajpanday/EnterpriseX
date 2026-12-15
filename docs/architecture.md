# Architecture

```mermaid
flowchart LR
  U[ERP users] --> W[Next.js App Router]
  W -->|JWT + REST| A[Express API]
  A --> P[(PostgreSQL)]
  A -. optional cache/jobs .-> R[(Redis)]
  A --> F[FastAPI Finance Service]
  A --> L[Audit log table]
```

## Boundaries
- Next.js: operator UI and API client.
- Express: authentication demo, RBAC checks, transactional procurement/sales workflows, validation and audit events.
- PostgreSQL: operational source of truth.
- Redis: provisioned for future queue/cache integration; current business writes do not depend on it.
- FastAPI: deterministic invoice arithmetic, independent of an LLM.

## Purchase-to-pay
1. Procurement officer creates a pending purchase order and item row in a transaction.
2. Authorized manager/finance/admin approves the PO.
3. Approval locks the PO row, changes state and increases product stock in the same database transaction.
4. Audit event is appended after commit.

## Order-to-cash
1. Sales user submits a customer, product and quantity.
2. API locks the product row and verifies available stock.
3. Sales order is created, stock is decremented and invoice is created in one transaction.
4. Finance officer marks invoice paid; event is audited.

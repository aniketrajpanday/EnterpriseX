# EnterpriseX — Integrated Finance, Procurement, Inventory & Sales ERP

A modular, demo-ready ERP MVP for the Orion LMS Project 08 assessment. It demonstrates operational workflows across procurement, inventory, sales, invoicing, reporting and audit events.

> **Important:** This is an educational MVP, not a production ERP or accounting system. See `docs/assessment-mapping.md`, `docs/security.md` and `KNOWN_LIMITATIONS.md`. The 15 assessment areas are not all complete.

## Stack
- Web: Next.js App Router, React, TypeScript
- API: Node.js, Express, Zod, JWT demo roles
- Data: PostgreSQL
- Cache/queue infrastructure: Redis provisioned in Compose (not yet used for business jobs)
- Finance microservice: Python, FastAPI, Pydantic, pytest
- Infrastructure: Docker Compose, GitHub Actions

## Run with Docker (recommended)
Install Docker Desktop and start it. Open a terminal in the `EnterpriseX` folder:

```bash
docker compose up --build
```

Wait for the services to start, then open:
- Web app: http://localhost:3000
- Express API health: http://localhost:4000/health
- FastAPI docs: http://localhost:8000/docs
- FastAPI health: http://localhost:8000/health

Stop services with `Ctrl+C`, then `docker compose down`. To also remove local database data, use `docker compose down -v` (this permanently deletes the demo database volume).

## Run without Docker
Requirements: Node.js 22+, PostgreSQL 16+, Python 3.12+.

1. Create database `enterprisex` and user/password matching `apps/api/.env.example` or set your own `DATABASE_URL`.
2. Start Redis if desired (currently optional for the API).
3. In `apps/api`, copy `.env.example` to `.env`, then run `npm install` and `npm run dev`.
4. In `apps/web`, run `npm install` and `npm run dev` with `NEXT_PUBLIC_API_URL=http://localhost:4000`.
5. In `services/finance`, run `python -m venv .venv`, activate it, `pip install -r requirements.txt`, then `uvicorn main:app --reload --port 8000`.

## Demo workflow
1. Open the web app. Choose a role from the role selector.
2. Open Vendors and note a vendor ID; add a vendor if needed.
3. Open Inventory and note a product ID and available quantity.
4. As `PROCUREMENT_OFFICER`, create a purchase order using vendor ID, product ID, quantity and unit price.
5. Switch to `DEPARTMENT_MANAGER` or `ERP_ADMIN`, open Procurement and approve the pending PO. Return to Inventory to verify stock increased.
6. Switch to `SALES_USER`, create a sales order with an available product and quantity. Verify inventory decreases and an invoice is created.
7. Switch to `FINANCE_OFFICER`, open Invoices and mark the invoice paid. Open Finance Reports and Audit Trail.
8. Show API health and FastAPI `/docs` as supporting evidence.

## API overview
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | API health and database check |
| POST | `/api/auth/demo` | Issue a demo JWT for an allowed role |
| GET | `/api/dashboard` | Dashboard counts |
| GET/POST | `/api/products` | Inventory catalogue |
| GET/POST | `/api/vendors` | Vendor directory |
| GET/POST | `/api/purchase-orders` | List/create purchase orders |
| POST | `/api/purchase-orders/:id/approve` | Approve PO and update stock |
| GET/POST | `/api/sales-orders` | List/create sales orders |
| GET | `/api/invoices` | List invoices |
| POST | `/api/invoices/:id/pay` | Mark invoice paid |
| GET | `/api/reports/summary` | Finance/stock summary |
| GET | `/api/audit-logs` | Recent audit events |

FastAPI: `POST /calculate-invoice` accepts line items and a decimal tax rate. It is a deterministic arithmetic example, not a statutory tax engine.

## Testing
```bash
npm install
npm test
cd services/finance
pip install -r requirements.txt
pytest -q
```

## Repository structure
```text
apps/web/              Next.js ERP dashboard
apps/api/              Express REST API + PostgreSQL schema init
services/finance/      FastAPI invoice calculation service
 docs/                  Architecture, data model, security, assessment map
 docker-compose.yml     Local multi-service stack
 .github/workflows/     CI tests
```

## Evidence to capture
- Dashboard with KPI cards and low-stock watchlist
- Create and approve a purchase order; show inventory quantity change
- Create sales order; show stock decrement and generated invoice
- Mark invoice paid; show Finance Reports and Audit Trail
- Docker Compose running services, API health and FastAPI docs
- Test output and GitHub Actions result

## License
Educational assessment project. Add an explicit license if redistribution is intended.

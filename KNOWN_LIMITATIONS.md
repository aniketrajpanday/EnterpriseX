# Known limitations

1. Demo authentication is deliberately insecure: no real users/passwords/MFA; absent bearer token is treated as a demo admin. Never deploy publicly as-is.
2. No tenant/company isolation, account provisioning, password reset, session revocation or fine-grained data-level permissions.
3. Inventory quantity is updated transactionally, but a complete immutable stock-movement ledger, reservations, warehouse/bin tracking and cycle counts are not built.
4. No double-entry chart of accounts, journal postings, reconciliation, tax compliance, multi-currency, credit notes or statutory payroll/accounting rules.
5. Procurement supports one line item per PO through the current UI/API; no RFQ, supplier contracts, three-way matching or goods-receipt workflow.
6. Sales supports one product per order; no customer master, shipping, returns, discounts, credit control or fulfillment tracking.
7. Redis is provisioned but queue workers, BullMQ and retry/dead-letter processing are not implemented.
8. FastAPI provides basic deterministic invoice arithmetic only; no AI model, embeddings, vector store, RAG or MCP tools.
9. Audit records are database rows, not tamper-evident/immutable; actor identity is a demo claim.
10. No Playwright UI tests, API integration test suite against a live database, load tests, security scan, tracing, metrics dashboard, backup/restore automation or production deployment pipeline.
11. API docs are summarized in README; Express OpenAPI/Swagger generation and Postman collection are pending.
12. The test suite is starter-level and must be expanded before claiming assessment completion.

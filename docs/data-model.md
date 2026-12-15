# Data model

```mermaid
erDiagram
 VENDORS ||--o{ PURCHASE_ORDERS : supplies
 PURCHASE_ORDERS ||--o{ PO_ITEMS : contains
 PRODUCTS ||--o{ PO_ITEMS : ordered
 SALES_ORDERS ||--o{ INVOICES : billed
 PRODUCTS ||--o{ SALES_ORDERS : fulfilled_by
 VENDORS { int id PK string name string email }
 PRODUCTS { int id PK string sku string name int quantity int reorder_level decimal unit_price }
 PURCHASE_ORDERS { int id PK int vendor_id FK string status decimal total }
 PO_ITEMS { int id PK int po_id FK int product_id FK int quantity decimal unit_price }
 SALES_ORDERS { int id PK string customer string status decimal total }
 INVOICES { int id PK int sales_order_id FK decimal amount string status }
 AUDIT_LOGS { int id PK string actor string action string entity json details }
```

The application creates these tables automatically at API startup. Monetary values use PostgreSQL `NUMERIC(12,2)`; quantities are integer units. A future production schema should add tenant/company IDs, currency, tax jurisdiction, immutable stock movement rows, account journal entries, idempotency keys, and stronger foreign-key/check constraints.

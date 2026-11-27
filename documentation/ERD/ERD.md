# RetailIQ – Entity Relationship Diagram
**Apex Retail Corporation | Database: retailiq.db**

---

## ERD (Text Notation)

```
┌─────────────┐          ┌─────────────────┐
│   Regions   │──1:N────▶│     Stores      │
│─────────────│          │─────────────────│
│ region_id PK│          │ store_id PK     │
│ region_name │          │ store_name      │
│ region_code │          │ region_id FK    │
└─────────────┘          │ city, state     │
       │                 │ store_size_sqft │
       │1:N              │ opened_date     │
       ▼                 │ is_active       │
┌─────────────────┐      └────────┬────────┘
│   Warehouses    │               │1:N
│─────────────────│               ▼
│ warehouse_id PK │      ┌─────────────────────┐
│ warehouse_name  │      │       Sales         │
│ region_id FK    │      │─────────────────────│
│ capacity_units  │      │ sale_id PK          │
└────────┬────────┘      │ sale_date           │
         │               │ store_id FK         │◀──────────────────┐
         │1:N            │ customer_id FK      │                   │
         ▼               │ channel             │                   │
┌─────────────────────┐  │ sale_status         │                   │
│  Stock_Transfers    │  │ net_amount          │                   │
│─────────────────────│  └──────────┬──────────┘                   │
│ transfer_id PK      │             │1:N                           │
│ from_warehouse_id FK│             ▼                              │
│ to_store_id FK      │  ┌──────────────────────┐                 │
│ product_id FK       │  │     Sales_Items       │                 │
│ quantity_transferred│  │──────────────────────│                 │
│ transfer_status     │  │ item_id PK           │                 │
└─────────────────────┘  │ sale_id FK           │                 │
                         │ product_id FK        │                 │
                         │ quantity             │                 │
                         │ unit_price           │                 │
                         │ discount_pct         │                 │
                         │ line_total           │                 │
                         │ cost_per_unit        │                 │
                         └────────┬─────────────┘                 │
                                  │1:N                            │
                                  ▼                               │
                         ┌──────────────────────┐                │
                         │       Returns        │                 │
                         │──────────────────────│                 │
                         │ return_id PK         │                 │
                         │ original_sale_id FK  │                 │
                         │ original_item_id FK  │                 │
                         │ product_id FK        │                 │
                         │ customer_id FK       │                 │
                         │ return_date          │                 │
                         │ quantity_returned    │                 │
                         │ return_reason        │                 │
                         │ refund_amount        │                 │
                         └──────────────────────┘                │
                                                                  │
┌─────────────┐          ┌─────────────────┐                      │
│  Customers  │──1:N────▶│     Sales       │◀─────────────────────┘
│─────────────│          └─────────────────┘
│customer_id PK│
│ first_name  │
│ last_name   │
│ email       │
│ join_date   │
│ customer_type│
│ loyalty_tier│
└─────────────┘

┌─────────────┐    1:N    ┌─────────────────────┐
│  Categories │──────────▶│      Products        │
│─────────────│           │─────────────────────│
│category_id PK│          │ product_id PK        │
│category_name│           │ product_name         │
│ department  │           │ category_id FK       │
└─────────────┘           │ supplier_id FK       │
                          │ cost_price           │
                          │ selling_price        │
┌─────────────┐    1:N    │ reorder_point        │
│  Suppliers  │──────────▶│ is_active            │
│─────────────│           └──────────────────────┘
│supplier_id PK│                   │1:N
│supplier_name│           ┌────────┴───────────────────┐
│lead_time_days│          ▼                             ▼
│ rating      │  ┌──────────────────────┐  ┌──────────────────────┐
└──────┬──────┘  │ Inventory_Snapshots  │  │  Purchase_Orders     │
       │1:N      │──────────────────────│  │──────────────────────│
       ▼         │ snapshot_id PK       │  │ po_id PK             │
┌──────────────┐ │ snapshot_date        │  │ supplier_id FK       │
│Purchase_Orders│ │ store_id FK         │  │ warehouse_id FK      │
└──────────────┘ │ product_id FK        │  │ product_id FK        │
                 │ quantity_on_hand     │  │ order_date           │
                 │ stock_out_flag       │  │ quantity_ordered     │
                 └──────────────────────┘  │ is_on_time           │
                                           │ is_in_full           │
                                           │ po_status            │
                                           └──────────────────────┘
```

---

## Relationship Summary Table

| Parent Table | Child Table | Relationship | FK Column |
|-------------|-------------|--------------|-----------|
| Regions | Stores | 1:N | store.region_id |
| Regions | Warehouses | 1:N | warehouse.region_id |
| Categories | Products | 1:N | product.category_id |
| Suppliers | Products | 1:N | product.supplier_id |
| Customers | Sales | 1:N | sales.customer_id |
| Stores | Sales | 1:N | sales.store_id |
| Sales | Sales_Items | 1:N | sales_items.sale_id |
| Products | Sales_Items | 1:N | sales_items.product_id |
| Sales_Items | Returns | 1:N | returns.original_item_id |
| Products | Returns | 1:N | returns.product_id |
| Customers | Returns | 1:N | returns.customer_id |
| Stores | Inventory_Snapshots | 1:N | inventory_snapshots.store_id |
| Products | Inventory_Snapshots | 1:N | inventory_snapshots.product_id |
| Suppliers | Purchase_Orders | 1:N | purchase_orders.supplier_id |
| Warehouses | Purchase_Orders | 1:N | purchase_orders.warehouse_id |
| Products | Purchase_Orders | 1:N | purchase_orders.product_id |
| Warehouses | Stock_Transfers | 1:N | stock_transfers.from_warehouse_id |
| Stores | Stock_Transfers | 1:N | stock_transfers.to_store_id |
| Products | Stock_Transfers | 1:N | stock_transfers.product_id |

---

## Notes

- All foreign keys are enforced at database level (`PRAGMA foreign_keys = ON`)
- The database was validated with `PRAGMA foreign_key_check` — zero violations found
- `Customers.customer_id = 1` is the Guest/Anonymous customer — a single record used for all unregistered transactions
- `Sales` is the central fact table; all analytics ultimately trace back to it

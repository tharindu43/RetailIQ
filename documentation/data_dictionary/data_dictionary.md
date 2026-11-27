# RetailIQ – Data Dictionary
**Apex Retail Corporation | Synthetic Dataset | Analysis Period: 2024-01-01 to 2025-12-31**

> All data described here is synthetically generated. Field names, types, and descriptions
> reflect a realistic retail business data model.

---

## Table 1: Regions

| Column | Data Type | Nullable | Description |
|--------|-----------|----------|-------------|
| region_id | INTEGER | No (PK) | Unique identifier for each region |
| region_name | TEXT | No | Region name: East, Midwest, South, West |
| region_code | TEXT | No | Short code: E, MW, S, W |

**Notes:** 4 regions covering the continental US. Regions are used to group stores and warehouses for regional performance comparison.

---

## Table 2: Stores

| Column | Data Type | Nullable | Description |
|--------|-----------|----------|-------------|
| store_id | INTEGER | No (PK) | Unique store identifier |
| store_name | TEXT | No | Store display name (e.g., "Apex East Boston") |
| store_code | TEXT | No | Alphanumeric store code (e.g., "E-01") |
| region_id | INTEGER | No (FK → Regions) | Region this store belongs to |
| city | TEXT | No | City where the store is located |
| state | TEXT | No | US state abbreviation |
| store_size_sqft | INTEGER | Yes | Store floor area in square feet |
| opened_date | DATE | No | Date the store opened |
| is_active | INTEGER | No | 1 = active, 0 = closed |

**Notes:** 25 stores, distributed roughly evenly across 4 regions (~6–7 per region). `store_size_sqft` is used to calculate sales density (revenue per sq ft).

---

## Table 3: Warehouses

| Column | Data Type | Nullable | Description |
|--------|-----------|----------|-------------|
| warehouse_id | INTEGER | No (PK) | Unique warehouse identifier |
| warehouse_name | TEXT | No | Warehouse display name |
| warehouse_code | TEXT | No | Short code (e.g., "WH-E") |
| region_id | INTEGER | No (FK → Regions) | Region this warehouse serves |
| city | TEXT | No | City location |
| state | TEXT | No | US state |
| capacity_units | INTEGER | No | Maximum storage capacity in units |

**Notes:** 1 warehouse per region. Warehouses receive stock from suppliers (via Purchase_Orders) and distribute to stores (via Stock_Transfers).

---

## Table 4: Categories

| Column | Data Type | Nullable | Description |
|--------|-----------|----------|-------------|
| category_id | INTEGER | No (PK) | Unique category identifier |
| category_name | TEXT | No | Category label (e.g., "Electronics", "Apparel") |
| category_code | TEXT | No | Short code (e.g., "ELEC") |
| department | TEXT | No | Broader department grouping |

**Notes:** ~12 product categories used to group products for analysis. Category-level margins and turnover are key analytical dimensions.

---

## Table 5: Suppliers

| Column | Data Type | Nullable | Description |
|--------|-----------|----------|-------------|
| supplier_id | INTEGER | No (PK) | Unique supplier identifier |
| supplier_name | TEXT | No | Supplier company name |
| supplier_code | TEXT | No | Alphanumeric code |
| country | TEXT | No | Supplier country (US, China, India, etc.) |
| city | TEXT | Yes | Supplier city |
| contact_name | TEXT | Yes | Primary contact person |
| contact_email | TEXT | Yes | Contact email |
| lead_time_days | INTEGER | No | Standard promised lead time in days |
| is_active | INTEGER | No | 1 = active supplier, 0 = inactive |
| rating | REAL | Yes | Internal supplier rating (1.0–5.0) |

**Notes:** 35 suppliers. Lead time is the promised delivery window. Actual delivery dates may differ, which feeds into OTIF calculations.

---

## Table 6: Products

| Column | Data Type | Nullable | Description |
|--------|-----------|----------|-------------|
| product_id | INTEGER | No (PK) | Unique SKU identifier |
| product_name | TEXT | No | Product display name |
| product_code | TEXT | No | SKU code (e.g., "ELEC-0042") |
| category_id | INTEGER | No (FK → Categories) | Product category |
| supplier_id | INTEGER | No (FK → Suppliers) | Primary supplier |
| cost_price | REAL | No | Unit cost (what Apex pays the supplier) |
| selling_price | REAL | No | Standard retail selling price |
| unit_of_measure | TEXT | No | Unit type: "Each", "Pack", "Box" |
| weight_kg | REAL | Yes | Product weight |
| is_active | INTEGER | No | 1 = active SKU, 0 = discontinued |
| reorder_point | INTEGER | Yes | Minimum stock level before reorder (may be NULL if not set) |
| reorder_quantity | INTEGER | Yes | Standard order quantity when reorder is triggered |
| launch_date | DATE | No | Date product was added to catalogue |

**Notes:** 1,200 active SKUs. `selling_price` is the standard price; actual transaction prices may differ due to discounts. `cost_price` is used for all profit and margin calculations.

---

## Table 7: Customers

| Column | Data Type | Nullable | Description |
|--------|-----------|----------|-------------|
| customer_id | INTEGER | No (PK) | Unique customer identifier |
| first_name | TEXT | Yes | Customer first name |
| last_name | TEXT | Yes | Customer last name |
| email | TEXT | Yes | Email address |
| phone | TEXT | Yes | Phone number |
| city | TEXT | Yes | Customer city |
| state | TEXT | Yes | Customer state |
| join_date | DATE | No | Date customer registered |
| customer_type | TEXT | No | "Registered" or "Guest" |
| gender | TEXT | Yes | M, F, or NULL (not collected) |
| age_group | TEXT | Yes | Age bracket: 18-24, 25-34, 35-44, 45-54, 55+ |
| loyalty_tier | TEXT | Yes | Bronze, Silver, Gold, Platinum |

**Notes:** 10,500 customers including 1 Guest record (customer_id = 1). Guest record is used for all in-store and online transactions where no account was used. Missing demographic fields are acceptable for Guest records.

---

## Table 8: Sales

| Column | Data Type | Nullable | Description |
|--------|-----------|----------|-------------|
| sale_id | INTEGER | No (PK) | Unique transaction identifier |
| sale_date | DATE | No | Date the sale occurred |
| sale_time | TIME | Yes | Time of transaction |
| store_id | INTEGER | No (FK → Stores) | Store where the sale occurred |
| customer_id | INTEGER | No (FK → Customers) | Customer (or Guest = 1) |
| channel | TEXT | No | "In-Store" or "E-Commerce" |
| payment_method | TEXT | Yes | Cash, Card, Digital Wallet |
| sale_status | TEXT | No | "Completed", "Cancelled", "Refunded" |
| total_amount | REAL | No | Total sale value before discount |
| discount_amount | REAL | No | Total discount applied to this transaction |
| net_amount | REAL | No | total_amount − discount_amount |
| notes | TEXT | Yes | Optional notes |

**Notes:** 100,000+ transactions covering Jan 2024–Dec 2025. `total_amount` and `net_amount` are pre-calculated denormalised fields for convenience but should always be verified against Sales_Items aggregations.

---

## Table 9: Sales_Items

| Column | Data Type | Nullable | Description |
|--------|-----------|----------|-------------|
| item_id | INTEGER | No (PK) | Unique line item identifier |
| sale_id | INTEGER | No (FK → Sales) | Parent transaction |
| product_id | INTEGER | No (FK → Products) | Product sold |
| quantity | INTEGER | No | Number of units sold (always ≥ 1) |
| unit_price | REAL | No | Actual selling price per unit at time of sale |
| discount_pct | REAL | No | Discount percentage applied (0.0–1.0) |
| line_total | REAL | No | unit_price × quantity × (1 − discount_pct) |
| cost_per_unit | REAL | No | Product cost at time of sale (from Products.cost_price) |

**Notes:** Average ~2.5 items per transaction → ~250,000 rows. `unit_price` reflects the actual price charged, which may differ from the standard `selling_price` due to promotions. Returns are NOT negative quantities here — they are in the Returns table.

---

## Table 10: Returns

| Column | Data Type | Nullable | Description |
|--------|-----------|----------|-------------|
| return_id | INTEGER | No (PK) | Unique return identifier |
| original_sale_id | INTEGER | No (FK → Sales) | The original sale transaction |
| original_item_id | INTEGER | No (FK → Sales_Items) | The specific line item being returned |
| product_id | INTEGER | No (FK → Products) | Product being returned |
| customer_id | INTEGER | No (FK → Customers) | Customer initiating the return |
| return_date | DATE | No | Date the return was processed |
| quantity_returned | INTEGER | No | Units returned (always ≥ 1) |
| return_reason | TEXT | No | Reason: Defective, Wrong Item, Changed Mind, Damaged, Other |
| refund_amount | REAL | No | Amount refunded to customer |
| restocked | INTEGER | No | 1 = item returned to stock, 0 = written off |

**Notes:** Returns are processed separately and not deducted from Sales_Items quantities. Return rate = Returns rows / Sales_Items rows. Defective returns feed into supplier defect rate analysis.

---

## Table 11: Inventory_Snapshots

| Column | Data Type | Nullable | Description |
|--------|-----------|----------|-------------|
| snapshot_id | INTEGER | No (PK) | Unique snapshot identifier |
| snapshot_date | DATE | No | First day of each month (snapshot date) |
| store_id | INTEGER | No (FK → Stores) | Store for this snapshot |
| product_id | INTEGER | No (FK → Products) | Product being tracked |
| quantity_on_hand | INTEGER | No | Units physically in store on snapshot date |
| quantity_reserved | INTEGER | No | Units reserved for pending orders |
| reorder_flag | INTEGER | No | 1 = stock below reorder point, 0 = adequate |
| stock_out_flag | INTEGER | No | 1 = zero stock on hand, 0 = stock available |

**Notes:** Monthly snapshots for each store × product combination. With 25 stores × 1,200 products × 24 months = up to 720,000 rows. In practice, not all products are stocked in all stores, so actual rows ≈ 360,000.

---

## Table 12: Purchase_Orders

| Column | Data Type | Nullable | Description |
|--------|-----------|----------|-------------|
| po_id | INTEGER | No (PK) | Unique PO identifier |
| po_number | TEXT | No | Human-readable PO reference (e.g., "PO-2024-00001") |
| supplier_id | INTEGER | No (FK → Suppliers) | Supplier being ordered from |
| warehouse_id | INTEGER | No (FK → Warehouses) | Destination warehouse |
| product_id | INTEGER | No (FK → Products) | Product being ordered |
| order_date | DATE | No | Date the PO was raised |
| promised_delivery_date | DATE | No | Supplier's committed delivery date |
| actual_delivery_date | DATE | Yes | Actual date delivered (NULL if not yet delivered) |
| quantity_ordered | INTEGER | No | Units ordered |
| quantity_received | INTEGER | Yes | Units actually received (may differ from ordered) |
| unit_cost | REAL | No | Cost per unit on this PO |
| po_status | TEXT | No | Pending, Delivered, Partial, Cancelled |
| is_on_time | INTEGER | Yes | 1 = delivered on or before promised date, 0 = late |
| is_in_full | INTEGER | Yes | 1 = full quantity received, 0 = short |

**Notes:** ~8,000 POs across all suppliers, products, and warehouses. `is_on_time` and `is_in_full` are pre-calculated flags. OTIF = both flags = 1.

---

## Table 13: Stock_Transfers

| Column | Data Type | Nullable | Description |
|--------|-----------|----------|-------------|
| transfer_id | INTEGER | No (PK) | Unique transfer identifier |
| transfer_date | DATE | No | Date transfer was initiated |
| from_warehouse_id | INTEGER | No (FK → Warehouses) | Source warehouse |
| to_store_id | INTEGER | No (FK → Stores) | Destination store |
| product_id | INTEGER | No (FK → Products) | Product being transferred |
| quantity_transferred | INTEGER | No | Units transferred |
| transfer_status | TEXT | No | Completed, In-Transit, Cancelled |
| requested_by | TEXT | Yes | Store manager or system-triggered |

**Notes:** ~5,000 stock transfer records. These represent the replenishment flow from warehouses to stores. Transfer analysis shows which stores rely most on warehouse replenishment and which warehouses are most active.

---

## Relationships Summary

```
Regions ──< Stores
Regions ──< Warehouses
Categories ──< Products
Suppliers ──< Products
Customers ──< Sales
Stores ──< Sales
Sales ──< Sales_Items
Products ──< Sales_Items
Sales_Items ──< Returns
Customers ──< Returns
Products ──< Returns
Stores ──< Inventory_Snapshots
Products ──< Inventory_Snapshots
Suppliers ──< Purchase_Orders
Warehouses ──< Purchase_Orders
Products ──< Purchase_Orders
Warehouses ──< Stock_Transfers
Stores ──< Stock_Transfers
Products ──< Stock_Transfers
```

-- ============================================================
-- RetailIQ – SQL Cleaning & Data Quality Validation Checks
-- File: database/cleaning/03_cleaning_validation.sql
-- Database: retailiq.db (SQLite)
-- ============================================================
-- Purpose:
--   Validates data integrity, domain rules, and known quality
--   patterns in retailiq.db to cross-check Notebook 1 results.
-- ============================================================

PRAGMA foreign_keys = ON;

-- 1. Table row counts
SELECT 'Regions' AS table_name, COUNT(*) AS row_count FROM Regions
UNION ALL SELECT 'Stores', COUNT(*) FROM Stores
UNION ALL SELECT 'Warehouses', COUNT(*) FROM Warehouses
UNION ALL SELECT 'Categories', COUNT(*) FROM Categories
UNION ALL SELECT 'Suppliers', COUNT(*) FROM Suppliers
UNION ALL SELECT 'Products', COUNT(*) FROM Products
UNION ALL SELECT 'Customers', COUNT(*) FROM Customers
UNION ALL SELECT 'Sales', COUNT(*) FROM Sales
UNION ALL SELECT 'Sales_Items', COUNT(*) FROM Sales_Items
UNION ALL SELECT 'Returns', COUNT(*) FROM Returns
UNION ALL SELECT 'Inventory_Snapshots', COUNT(*) FROM Inventory_Snapshots
UNION ALL SELECT 'Purchase_Orders', COUNT(*) FROM Purchase_Orders
UNION ALL SELECT 'Stock_Transfers', COUNT(*) FROM Stock_Transfers;

-- 2. Sales status breakdown (Completed vs Cancelled)
SELECT
    sale_status,
    COUNT(*) AS transaction_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM Sales), 2) AS pct_of_total
FROM Sales
GROUP BY sale_status;

-- 3. Check for invalid prices or inverted margins in Products
SELECT
    SUM(CASE WHEN cost_price <= 0 THEN 1 ELSE 0 END) AS non_positive_cost,
    SUM(CASE WHEN selling_price <= 0 THEN 1 ELSE 0 END) AS non_positive_price,
    SUM(CASE WHEN cost_price >= selling_price THEN 1 ELSE 0 END) AS inverted_margin_count,
    SUM(CASE WHEN reorder_point IS NULL THEN 1 ELSE 0 END) AS null_reorder_point_count
FROM Products;

-- 4. Check Sales_Items domain validity
SELECT
    SUM(CASE WHEN quantity < 1 THEN 1 ELSE 0 END) AS invalid_quantity,
    SUM(CASE WHEN discount_pct < 0 OR discount_pct >= 1 THEN 1 ELSE 0 END) AS invalid_discount,
    SUM(CASE WHEN line_total < 0 THEN 1 ELSE 0 END) AS negative_line_total,
    SUM(CASE WHEN ABS(line_total - ROUND(unit_price * quantity * (1 - discount_pct), 2)) > 0.01 THEN 1 ELSE 0 END) AS rounding_discrepancies
FROM Sales_Items;

-- 5. Check Sales date boundaries (2024-01-01 to 2025-12-31)
SELECT
    COUNT(*) AS out_of_range_sales
FROM Sales
WHERE sale_date < '2024-01-01' OR sale_date > '2025-12-31';

-- 6. Check impossible returns (return_date before original sale_date)
SELECT
    COUNT(*) AS impossible_returns
FROM Returns r
JOIN Sales s ON r.original_sale_id = s.sale_id
WHERE r.return_date < s.sale_date;

-- 7. Check Inventory_Snapshots for negative stock
SELECT
    COUNT(*) AS negative_stock_snapshots
FROM Inventory_Snapshots
WHERE quantity_on_hand < 0;

-- 8. Check Purchase_Orders marked Delivered without actual_delivery_date
SELECT
    COUNT(*) AS delivered_without_date
FROM Purchase_Orders
WHERE po_status = 'Delivered' AND actual_delivery_date IS NULL;

-- 9. Check Customer missing contact info and Guest account presence
SELECT
    COUNT(*) AS total_customers,
    SUM(CASE WHEN customer_id = 1 AND customer_type = 'Guest' THEN 1 ELSE 0 END) AS guest_account_ok,
    SUM(CASE WHEN email IS NULL THEN 1 ELSE 0 END) AS missing_email,
    SUM(CASE WHEN phone IS NULL THEN 1 ELSE 0 END) AS missing_phone
FROM Customers;

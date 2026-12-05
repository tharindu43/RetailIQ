-- ============================================================
-- RetailIQ – KPI Calculations
-- File: database/kpis/04_kpi_calculations.sql
-- Database: retailiq.db (SQLite)
-- ============================================================
-- Run this after the database has been loaded.
-- Use DB Browser for SQLite or the Python sqlite3 module.
-- ============================================================

PRAGMA foreign_keys = ON;

-- ─────────────────────────────────────────────────────────────
-- SECTION 1: SALES KPIs
-- ─────────────────────────────────────────────────────────────

-- KPI 1: Gross Revenue (before discounts, completed sales only)
SELECT
    'Gross Revenue' AS kpi,
    ROUND(SUM(si.unit_price * si.quantity), 2) AS value,
    '$' AS unit
FROM Sales_Items si
JOIN Sales s ON si.sale_id = s.sale_id
WHERE s.sale_status = 'Completed';

-- KPI 2: Net Revenue (after discounts applied to line items)
SELECT
    'Net Revenue' AS kpi,
    ROUND(SUM(si.line_total), 2) AS value,
    '$' AS unit
FROM Sales_Items si
JOIN Sales s ON si.sale_id = s.sale_id
WHERE s.sale_status = 'Completed';

-- KPI 3: Total Discount Given
SELECT
    'Total Discount Amount' AS kpi,
    ROUND(SUM(si.unit_price * si.quantity * si.discount_pct), 2) AS value,
    '$' AS unit
FROM Sales_Items si
JOIN Sales s ON si.sale_id = s.sale_id
WHERE s.sale_status = 'Completed';

-- KPI 4: Discount Rate %
SELECT
    'Discount Rate' AS kpi,
    ROUND(
        SUM(si.unit_price * si.quantity * si.discount_pct) /
        SUM(si.unit_price * si.quantity) * 100,
        2
    ) AS value,
    '%' AS unit
FROM Sales_Items si
JOIN Sales s ON si.sale_id = s.sale_id
WHERE s.sale_status = 'Completed';

-- KPI 5: COGS (Cost of Goods Sold)
SELECT
    'COGS' AS kpi,
    ROUND(SUM(si.cost_per_unit * si.quantity), 2) AS value,
    '$' AS unit
FROM Sales_Items si
JOIN Sales s ON si.sale_id = s.sale_id
WHERE s.sale_status = 'Completed';

-- KPI 6: Gross Profit
SELECT
    'Gross Profit' AS kpi,
    ROUND(
        SUM(si.line_total) - SUM(si.cost_per_unit * si.quantity),
        2
    ) AS value,
    '$' AS unit
FROM Sales_Items si
JOIN Sales s ON si.sale_id = s.sale_id
WHERE s.sale_status = 'Completed';

-- KPI 7: Gross Profit Margin %
SELECT
    'Gross Profit Margin' AS kpi,
    ROUND(
        (SUM(si.line_total) - SUM(si.cost_per_unit * si.quantity)) /
        SUM(si.line_total) * 100,
        2
    ) AS value,
    '%' AS unit
FROM Sales_Items si
JOIN Sales s ON si.sale_id = s.sale_id
WHERE s.sale_status = 'Completed';

-- KPI 8: Total Completed Transactions
SELECT
    'Total Orders' AS kpi,
    COUNT(*) AS value,
    'transactions' AS unit
FROM Sales
WHERE sale_status = 'Completed';

-- KPI 9: Average Order Value (AOV)
SELECT
    'Average Order Value' AS kpi,
    ROUND(SUM(net_amount) * 1.0 / COUNT(*), 2) AS value,
    '$' AS unit
FROM Sales
WHERE sale_status = 'Completed';

-- KPI 10: Return Rate (line items)
SELECT
    'Return Rate' AS kpi,
    ROUND(
        CAST(COUNT(r.return_id) AS REAL) /
        CAST((SELECT COUNT(*) FROM Sales_Items si2
              JOIN Sales s2 ON si2.sale_id = s2.sale_id
              WHERE s2.sale_status = 'Completed') AS REAL) * 100,
        2
    ) AS value,
    '%' AS unit
FROM Returns r;

-- KPI 11: Total Refund Amount
SELECT
    'Total Refunds' AS kpi,
    ROUND(SUM(refund_amount), 2) AS value,
    '$' AS unit
FROM Returns;

-- KPI 12: Net Revenue after Refunds
SELECT
    'Net Revenue after Returns' AS kpi,
    ROUND(
        (SELECT SUM(si.line_total)
         FROM Sales_Items si
         JOIN Sales s ON si.sale_id = s.sale_id
         WHERE s.sale_status = 'Completed')
        -
        (SELECT SUM(refund_amount) FROM Returns),
        2
    ) AS value,
    '$' AS unit;


-- ─────────────────────────────────────────────────────────────
-- SECTION 2: YEAR-OVER-YEAR COMPARISON
-- ─────────────────────────────────────────────────────────────

SELECT
    strftime('%Y', s.sale_date) AS year,
    ROUND(SUM(si.line_total), 2)                             AS net_revenue,
    ROUND(SUM(si.cost_per_unit * si.quantity), 2)            AS cogs,
    ROUND(SUM(si.line_total - si.cost_per_unit * si.quantity), 2) AS gross_profit,
    ROUND(
        (SUM(si.line_total) - SUM(si.cost_per_unit * si.quantity)) /
        SUM(si.line_total) * 100,
        2
    )                                                         AS gross_margin_pct,
    COUNT(DISTINCT s.sale_id)                                 AS total_orders,
    ROUND(SUM(si.line_total) / COUNT(DISTINCT s.sale_id), 2)  AS aov,
    COUNT(DISTINCT s.customer_id)                             AS unique_customers
FROM Sales s
JOIN Sales_Items si ON s.sale_id = si.sale_id
WHERE s.sale_status = 'Completed'
GROUP BY year
ORDER BY year;


-- ─────────────────────────────────────────────────────────────
-- SECTION 3: INVENTORY KPIs
-- ─────────────────────────────────────────────────────────────

-- KPI: Stock-out Rate (all snapshots)
SELECT
    'Overall Stock-out Rate' AS kpi,
    ROUND(
        CAST(SUM(stock_out_flag) AS REAL) /
        CAST(COUNT(*) AS REAL) * 100,
        2
    ) AS value,
    '%' AS unit
FROM Inventory_Snapshots;

-- KPI: Reorder flag rate (% of snapshots below ROP)
SELECT
    'Reorder Flag Rate' AS kpi,
    ROUND(
        CAST(SUM(reorder_flag) AS REAL) /
        CAST(COUNT(*) AS REAL) * 100,
        2
    ) AS value,
    '%' AS unit
FROM Inventory_Snapshots;

-- KPI: Inventory Value (latest snapshot – December 2025)
SELECT
    'Closing Inventory Value (Dec 2025)' AS kpi,
    ROUND(SUM(inv.quantity_on_hand * p.cost_price), 2) AS value,
    '$' AS unit
FROM Inventory_Snapshots inv
JOIN Products p ON inv.product_id = p.product_id
WHERE strftime('%Y-%m', inv.snapshot_date) = '2025-12';

-- KPI: Deadstock Count (products with stock but zero sales in last 90 days)
-- Note: This is a simplified version. Full deadstock analysis is in Notebook 3.
SELECT
    'Deadstock Products (90-day)' AS kpi,
    COUNT(DISTINCT inv.product_id) AS value,
    'products' AS unit
FROM Inventory_Snapshots inv
WHERE inv.quantity_on_hand > 0
  AND strftime('%Y-%m', inv.snapshot_date) = '2025-12'
  AND inv.product_id NOT IN (
      SELECT DISTINCT si.product_id
      FROM Sales_Items si
      JOIN Sales s ON si.sale_id = s.sale_id
      WHERE s.sale_date >= date('2025-12-31', '-90 days')
        AND s.sale_status = 'Completed'
  );


-- ─────────────────────────────────────────────────────────────
-- SECTION 4: SUPPLIER KPIs
-- ─────────────────────────────────────────────────────────────

-- KPI: Overall OTIF Rate
SELECT
    'Overall OTIF Rate' AS kpi,
    ROUND(
        CAST(SUM(CASE WHEN is_on_time = 1 AND is_in_full = 1 THEN 1 ELSE 0 END) AS REAL) /
        CAST(COUNT(*) AS REAL) * 100,
        2
    ) AS value,
    '%' AS unit
FROM Purchase_Orders
WHERE po_status IN ('Delivered', 'Partial');

-- KPI: Average Lead Time (actual)
SELECT
    'Average Actual Lead Time' AS kpi,
    ROUND(
        AVG(julianday(actual_delivery_date) - julianday(order_date)),
        1
    ) AS value,
    'days' AS unit
FROM Purchase_Orders
WHERE po_status IN ('Delivered', 'Partial')
  AND actual_delivery_date IS NOT NULL;

-- KPI: Total PO Spend
SELECT
    'Total Purchase Order Spend' AS kpi,
    ROUND(SUM(unit_cost * quantity_ordered), 2) AS value,
    '$' AS unit
FROM Purchase_Orders;

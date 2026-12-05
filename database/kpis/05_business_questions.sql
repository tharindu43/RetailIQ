-- ============================================================
-- RetailIQ – Business Question Analysis
-- File: database/kpis/05_business_questions.sql
-- ============================================================
-- Answers the 10 core business questions using SQL.
-- All queries can be run in DB Browser for SQLite against retailiq.db
-- ============================================================

PRAGMA foreign_keys = ON;


-- ─────────────────────────────────────────────────────────────
-- Q1: Which region generates the highest revenue?
-- ─────────────────────────────────────────────────────────────
SELECT
    r.region_name,
    ROUND(SUM(si.line_total), 2)                              AS net_revenue,
    ROUND(SUM(si.line_total - si.cost_per_unit * si.quantity), 2) AS gross_profit,
    ROUND(
        (SUM(si.line_total) - SUM(si.cost_per_unit * si.quantity)) /
        SUM(si.line_total) * 100, 2
    )                                                          AS margin_pct,
    COUNT(DISTINCT s.sale_id)                                  AS total_orders,
    ROUND(SUM(si.line_total) / COUNT(DISTINCT s.sale_id), 2)   AS aov
FROM Sales s
JOIN Sales_Items si ON s.sale_id = si.sale_id
JOIN Stores st ON s.store_id = st.store_id
JOIN Regions r ON st.region_id = r.region_id
WHERE s.sale_status = 'Completed'
GROUP BY r.region_name
ORDER BY net_revenue DESC;


-- ─────────────────────────────────────────────────────────────
-- Q2: Which stores perform best?
-- ─────────────────────────────────────────────────────────────
SELECT
    st.store_name,
    r.region_name,
    ROUND(SUM(si.line_total), 2)                              AS net_revenue,
    ROUND(SUM(si.line_total - si.cost_per_unit * si.quantity), 2) AS gross_profit,
    ROUND(
        (SUM(si.line_total) - SUM(si.cost_per_unit * si.quantity)) /
        SUM(si.line_total) * 100, 2
    )                                                          AS margin_pct,
    COUNT(DISTINCT s.sale_id)                                  AS total_orders,
    ROUND(SUM(si.line_total) / st.store_size_sqft, 2)          AS sales_per_sqft
FROM Sales s
JOIN Sales_Items si ON s.sale_id = si.sale_id
JOIN Stores st ON s.store_id = st.store_id
JOIN Regions r ON st.region_id = r.region_id
WHERE s.sale_status = 'Completed'
GROUP BY st.store_id, st.store_name, r.region_name, st.store_size_sqft
ORDER BY net_revenue DESC
LIMIT 10;


-- ─────────────────────────────────────────────────────────────
-- Q3: Which products generate the highest revenue and gross profit?
-- ─────────────────────────────────────────────────────────────
SELECT
    p.product_name,
    c.category_name,
    ROUND(SUM(si.line_total), 2)                                 AS net_revenue,
    ROUND(SUM(si.line_total - si.cost_per_unit * si.quantity), 2) AS gross_profit,
    ROUND(
        (SUM(si.line_total) - SUM(si.cost_per_unit * si.quantity)) /
        SUM(si.line_total) * 100, 2
    )                                                             AS margin_pct,
    SUM(si.quantity)                                              AS units_sold
FROM Sales_Items si
JOIN Sales s ON si.sale_id = s.sale_id
JOIN Products p ON si.product_id = p.product_id
JOIN Categories c ON p.category_id = c.category_id
WHERE s.sale_status = 'Completed'
GROUP BY p.product_id, p.product_name, c.category_name
ORDER BY net_revenue DESC
LIMIT 20;


-- ─────────────────────────────────────────────────────────────
-- Q4: Which products have low sales AND excess inventory?
--     (Deadstock candidates: stock > 0, zero recent sales)
-- ─────────────────────────────────────────────────────────────
SELECT
    p.product_name,
    c.category_name,
    SUM(inv.quantity_on_hand)                                       AS total_stock,
    ROUND(SUM(inv.quantity_on_hand) * p.cost_price, 2)              AS inventory_value,
    COALESCE(recent.units_sold, 0)                                  AS units_sold_90d
FROM Inventory_Snapshots inv
JOIN Products p ON inv.product_id = p.product_id
JOIN Categories c ON p.category_id = c.category_id
LEFT JOIN (
    -- Sales in the last 90 days
    SELECT si.product_id, SUM(si.quantity) AS units_sold
    FROM Sales_Items si
    JOIN Sales s ON si.sale_id = s.sale_id
    WHERE s.sale_date >= date('2025-12-31', '-90 days')
      AND s.sale_status = 'Completed'
    GROUP BY si.product_id
) recent ON inv.product_id = recent.product_id
WHERE strftime('%Y-%m', inv.snapshot_date) = '2025-12'
  AND inv.quantity_on_hand > 0
  AND COALESCE(recent.units_sold, 0) = 0
GROUP BY p.product_id, p.product_name, c.category_name, p.cost_price, recent.units_sold
ORDER BY inventory_value DESC
LIMIT 25;


-- ─────────────────────────────────────────────────────────────
-- Q5: Which suppliers have the best OTIF performance?
-- ─────────────────────────────────────────────────────────────
SELECT
    sup.supplier_name,
    sup.country,
    COUNT(po.po_id)                                              AS total_delivered,
    SUM(CASE WHEN po.is_on_time = 1 AND po.is_in_full = 1 THEN 1 ELSE 0 END) AS otif_count,
    ROUND(
        CAST(SUM(CASE WHEN po.is_on_time = 1 AND po.is_in_full = 1 THEN 1 ELSE 0 END) AS REAL) /
        COUNT(po.po_id) * 100, 2
    )                                                             AS otif_pct,
    ROUND(
        CAST(SUM(CASE WHEN po.is_on_time = 1 THEN 1 ELSE 0 END) AS REAL) /
        COUNT(po.po_id) * 100, 2
    )                                                             AS on_time_pct,
    ROUND(
        CAST(SUM(CASE WHEN po.is_in_full = 1 THEN 1 ELSE 0 END) AS REAL) /
        COUNT(po.po_id) * 100, 2
    )                                                             AS in_full_pct
FROM Purchase_Orders po
JOIN Suppliers sup ON po.supplier_id = sup.supplier_id
WHERE po.po_status IN ('Delivered', 'Partial')
GROUP BY sup.supplier_id, sup.supplier_name, sup.country
HAVING total_delivered >= 10          -- minimum 10 POs to be meaningful
ORDER BY otif_pct DESC;


-- ─────────────────────────────────────────────────────────────
-- Q6: Which suppliers have the longest lead times?
-- ─────────────────────────────────────────────────────────────
SELECT
    sup.supplier_name,
    sup.country,
    sup.lead_time_days                                            AS promised_lead_days,
    ROUND(
        AVG(julianday(po.actual_delivery_date) - julianday(po.order_date)),
        1
    )                                                             AS actual_avg_lead_days,
    ROUND(
        AVG(julianday(po.actual_delivery_date) - julianday(po.order_date)) -
        sup.lead_time_days,
        1
    )                                                             AS avg_delay_days,
    COUNT(po.po_id)                                               AS total_pos
FROM Purchase_Orders po
JOIN Suppliers sup ON po.supplier_id = sup.supplier_id
WHERE po.po_status IN ('Delivered', 'Partial')
  AND po.actual_delivery_date IS NOT NULL
GROUP BY sup.supplier_id, sup.supplier_name, sup.country, sup.lead_time_days
HAVING total_pos >= 5
ORDER BY actual_avg_lead_days DESC
LIMIT 15;


-- ─────────────────────────────────────────────────────────────
-- Q7: Which products experience frequent stock-outs?
-- ─────────────────────────────────────────────────────────────
SELECT
    p.product_name,
    c.category_name,
    COUNT(inv.snapshot_id)                                       AS total_snapshots,
    SUM(inv.stock_out_flag)                                      AS stockout_months,
    ROUND(
        CAST(SUM(inv.stock_out_flag) AS REAL) /
        CAST(COUNT(inv.snapshot_id) AS REAL) * 100, 1
    )                                                             AS stockout_rate_pct
FROM Inventory_Snapshots inv
JOIN Products p ON inv.product_id = p.product_id
JOIN Categories c ON p.category_id = c.category_id
GROUP BY p.product_id, p.product_name, c.category_name
HAVING stockout_months >= 3           -- products that stocked out in 3+ months
ORDER BY stockout_rate_pct DESC
LIMIT 20;


-- ─────────────────────────────────────────────────────────────
-- Q8: Which customers are in the highest-value RFM segments?
-- ─────────────────────────────────────────────────────────────
-- Note: Full RFM segmentation is calculated in Notebook 3 using Python.
-- This SQL query identifies high-value customers based on RFM-like criteria.

SELECT
    c.customer_id,
    c.first_name || ' ' || c.last_name                           AS customer_name,
    c.loyalty_tier,
    COUNT(DISTINCT s.sale_id)                                     AS total_orders,
    ROUND(SUM(s.net_amount), 2)                                   AS total_spend,
    ROUND(SUM(s.net_amount) / COUNT(DISTINCT s.sale_id), 2)       AS aov,
    MAX(s.sale_date)                                              AS last_purchase_date,
    julianday('2025-12-31') - julianday(MAX(s.sale_date))         AS days_since_purchase
FROM Sales s
JOIN Customers c ON s.customer_id = c.customer_id
WHERE s.sale_status = 'Completed'
  AND s.customer_id != 1                -- exclude Guest
GROUP BY c.customer_id, c.first_name, c.last_name, c.loyalty_tier
ORDER BY total_spend DESC
LIMIT 25;


-- ─────────────────────────────────────────────────────────────
-- Q9: Which sales channels perform best?
-- ─────────────────────────────────────────────────────────────
SELECT
    s.channel,
    strftime('%Y', s.sale_date)                                   AS year,
    COUNT(DISTINCT s.sale_id)                                     AS total_orders,
    ROUND(SUM(si.line_total), 2)                                  AS net_revenue,
    ROUND(SUM(si.line_total - si.cost_per_unit * si.quantity), 2) AS gross_profit,
    ROUND(
        (SUM(si.line_total) - SUM(si.cost_per_unit * si.quantity)) /
        SUM(si.line_total) * 100, 2
    )                                                              AS margin_pct,
    ROUND(SUM(si.line_total) / COUNT(DISTINCT s.sale_id), 2)        AS aov,
    ROUND(
        SUM(si.unit_price * si.quantity * si.discount_pct) /
        SUM(si.unit_price * si.quantity) * 100, 2
    )                                                              AS discount_rate_pct
FROM Sales s
JOIN Sales_Items si ON s.sale_id = si.sale_id
WHERE s.sale_status = 'Completed'
GROUP BY s.channel, year
ORDER BY s.channel, year;


-- ─────────────────────────────────────────────────────────────
-- Q10: Monthly revenue trend (for dashboard and report)
-- ─────────────────────────────────────────────────────────────
SELECT
    strftime('%Y-%m', s.sale_date)                                AS month,
    COUNT(DISTINCT s.sale_id)                                     AS orders,
    ROUND(SUM(si.line_total), 2)                                  AS net_revenue,
    ROUND(SUM(si.line_total - si.cost_per_unit * si.quantity), 2) AS gross_profit,
    ROUND(
        (SUM(si.line_total) - SUM(si.cost_per_unit * si.quantity)) /
        SUM(si.line_total) * 100, 2
    )                                                              AS margin_pct
FROM Sales s
JOIN Sales_Items si ON s.sale_id = si.sale_id
WHERE s.sale_status = 'Completed'
GROUP BY month
ORDER BY month;

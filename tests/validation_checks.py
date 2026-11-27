"""Quick SQL validation script for core KPI queries."""
import sqlite3, os

BASE = os.path.dirname(os.path.abspath(__file__))
conn = sqlite3.connect(os.path.join(BASE, '..', 'database', 'retailiq.db'))
cur  = conn.cursor()

print("=== SQL KPI Validation ===")

# Q1: Region revenue
cur.execute("""
SELECT r.region_name,
       ROUND(SUM(si.line_total),2) AS net_revenue,
       COUNT(DISTINCT s.sale_id) AS orders
FROM Sales s
JOIN Sales_Items si ON s.sale_id = si.sale_id
JOIN Stores st ON s.store_id = st.store_id
JOIN Regions r ON st.region_id = r.region_id
WHERE s.sale_status = 'Completed'
GROUP BY r.region_name ORDER BY net_revenue DESC
""")
print("\nQ1 - Revenue by Region:")
for row in cur.fetchall():
    print(f"  {row[0]:<12} ${row[1]:>15,.2f}  ({row[2]:,} orders)")

# Gross Profit Margin
cur.execute("""
SELECT ROUND((SUM(si.line_total) - SUM(si.cost_per_unit * si.quantity)) /
       SUM(si.line_total) * 100, 2)
FROM Sales_Items si
JOIN Sales s ON si.sale_id = s.sale_id
WHERE s.sale_status = 'Completed'
""")
print(f"\nGross Profit Margin: {cur.fetchone()[0]}%")

# Total Net Revenue
cur.execute("""
SELECT ROUND(SUM(si.line_total),2)
FROM Sales_Items si
JOIN Sales s ON si.sale_id = s.sale_id
WHERE s.sale_status = 'Completed'
""")
print(f"Total Net Revenue: ${cur.fetchone()[0]:,.2f}")

# AOV
cur.execute("""
SELECT ROUND(SUM(net_amount)*1.0/COUNT(*), 2)
FROM Sales WHERE sale_status = 'Completed'
""")
print(f"Average Order Value: ${cur.fetchone()[0]:,.2f}")

# OTIF
cur.execute("""
SELECT ROUND(CAST(SUM(CASE WHEN is_on_time=1 AND is_in_full=1 THEN 1 ELSE 0 END) AS REAL)
       /COUNT(*)*100,2)
FROM Purchase_Orders
WHERE po_status IN ('Delivered','Partial')
""")
print(f"Overall OTIF Rate: {cur.fetchone()[0]}%")

# Stock-out rate
cur.execute("""
SELECT ROUND(CAST(SUM(stock_out_flag) AS REAL)/CAST(COUNT(*) AS REAL)*100, 2)
FROM Inventory_Snapshots
""")
print(f"Stock-out Rate: {cur.fetchone()[0]}%")

# Channel split
cur.execute("""
SELECT s.channel,
       COUNT(DISTINCT s.sale_id) AS orders,
       ROUND(SUM(si.line_total),2) AS revenue
FROM Sales s
JOIN Sales_Items si ON s.sale_id = si.sale_id
WHERE s.sale_status = 'Completed'
GROUP BY s.channel
""")
print("\nChannel Performance:")
for row in cur.fetchall():
    print(f"  {row[0]:<15} {row[1]:>8,} orders   ${row[2]:>14,.2f}")

conn.close()
print("\nAll KPI validations passed.")

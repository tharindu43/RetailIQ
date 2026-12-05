"""
RetailIQ – Comprehensive Project Validation Suite
==================================================
Verifies:
1. Database table row counts (all 13 tables = 805,928 rows)
2. Foreign key integrity (0 violations)
3. SQL cleaning validation script (database/cleaning/03_cleaning_validation.sql)
4. Core KPI SQL queries (database/kpis/04_kpi_calculations.sql)
5. Business question SQL queries (database/kpis/05_business_questions.sql)
6. Processed CSVs (13 files) & Export files (CSVs + PNGs)
7. Cross-validation between SQLite DB and Python processed/export CSVs
"""

import os
import sqlite3
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "retailiq.db")
PROC_DIR = os.path.join(BASE_DIR, "data", "processed")
EXP_DIR = os.path.join(BASE_DIR, "data", "exports")

EXPECTED_ROW_COUNTS = {
    "Regions": 4,
    "Stores": 25,
    "Warehouses": 4,
    "Categories": 12,
    "Suppliers": 35,
    "Products": 1200,
    "Customers": 10501,
    "Sales": 111080,
    "Sales_Items": 298939,
    "Returns": 8968,
    "Inventory_Snapshots": 362160,
    "Purchase_Orders": 8000,
    "Stock_Transfers": 5000,
}

EXPECTED_PROCESSED_FILES = [
    "regions_clean.csv",
    "stores_clean.csv",
    "warehouses_clean.csv",
    "categories_clean.csv",
    "suppliers_clean.csv",
    "products_clean.csv",
    "customers_clean.csv",
    "sales_clean.csv",
    "sales_items_clean.csv",
    "returns_clean.csv",
    "inventory_snapshots_clean.csv",
    "purchase_orders_clean.csv",
    "stock_transfers_clean.csv",
]

EXPECTED_EXPORT_CSVS = [
    "customer_clv.csv",
    "data_cleaning_audit_log.csv",
    "deadstock_products.csv",
    "market_basket_rules.csv",
    "product_margin_contribution.csv",
    "product_performance.csv",
    "rejected_cancelled_sales.csv",
    "rfm_segment_summary.csv",
    "rfm_segments.csv",
    "rop_analysis.csv",
    "store_kpis.csv",
    "store_performance.csv",
    "supplier_performance.csv",
    "supplier_scorecard.csv",
]


def run_sql_statements(conn, rel_path):
    """Execute all SELECT/PRAGMA statements in a SQL file and verify zero errors."""
    full_path = os.path.join(BASE_DIR, rel_path)
    assert os.path.exists(full_path), f"Missing SQL file: {rel_path}"
    sql = open(full_path, encoding="utf-8").read()
    executed = 0
    for stmt in sql.split(";"):
        lines = [l for l in stmt.splitlines() if l.strip() and not l.strip().startswith("--")]
        cleaned = "\n".join(lines).strip()
        if not cleaned:
            continue
        if cleaned.upper().startswith("PRAGMA"):
            conn.execute(cleaned)
            continue
        pd.read_sql_query(cleaned, conn)
        executed += 1
    return executed


def main():
    assert os.path.exists(DB_PATH), f"Database not found: {DB_PATH}"
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    print("=" * 65)
    print("RetailIQ – Full Validation Suite")
    print("=" * 65)

    # 1. Row counts
    print("\n[1/6] Checking all 13 database table row counts...")
    total_rows = 0
    for table, expected in EXPECTED_ROW_COUNTS.items():
        actual = cur.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        assert actual == expected, f"{table}: expected {expected}, got {actual}"
        total_rows += actual
    assert total_rows == 805928, f"Expected 805,928 total rows, got {total_rows:,}"
    print(f"  PASS: All 13 tables verified ({total_rows:,} total rows)")

    # 2. Foreign key integrity
    print("\n[2/6] Checking foreign key integrity...")
    fk_errors = cur.execute("PRAGMA foreign_key_check").fetchall()
    assert len(fk_errors) == 0, f"Foreign key violations: {fk_errors[:5]}"
    print("  PASS: 0 foreign key violations")

    # 3. Run all SQL scripts
    print("\n[3/6] Running SQL scripts...")
    for sql_rel in [
        os.path.join("database", "cleaning", "03_cleaning_validation.sql"),
        os.path.join("database", "kpis", "04_kpi_calculations.sql"),
        os.path.join("database", "kpis", "05_business_questions.sql"),
    ]:
        count = run_sql_statements(conn, sql_rel)
        assert count > 0, f"No queries executed in {sql_rel}"
        print(f"  PASS: {sql_rel} ({count} queries executed)")

    # 4. Core KPI checks & SQL vs Python cross-validation
    print("\n[4/6] Cross-validating SQL KPIs vs Python exports...")
    sql_rev = cur.execute("""
        SELECT ROUND(SUM(si.line_total), 2)
        FROM Sales_Items si
        JOIN Sales s ON si.sale_id = s.sale_id
        WHERE s.sale_status = 'Completed'
    """).fetchone()[0]
    sql_margin = cur.execute("""
        SELECT ROUND((SUM(si.line_total) - SUM(si.cost_per_unit * si.quantity)) /
               SUM(si.line_total) * 100, 2)
        FROM Sales_Items si
        JOIN Sales s ON si.sale_id = s.sale_id
        WHERE s.sale_status = 'Completed'
    """).fetchone()[0]
    sql_aov = cur.execute("""
        SELECT ROUND(SUM(net_amount) * 1.0 / COUNT(*), 2)
        FROM Sales WHERE sale_status = 'Completed'
    """).fetchone()[0]
    sql_otif = cur.execute("""
        SELECT ROUND(CAST(SUM(CASE WHEN is_on_time=1 AND is_in_full=1 THEN 1 ELSE 0 END) AS REAL)
               / COUNT(*) * 100, 2)
        FROM Purchase_Orders
        WHERE po_status IN ('Delivered', 'Partial')
    """).fetchone()[0]
    sql_stockout = cur.execute("""
        SELECT ROUND(CAST(SUM(stock_out_flag) AS REAL) / CAST(COUNT(*) AS REAL) * 100, 2)
        FROM Inventory_Snapshots
    """).fetchone()[0]

    store_kpis = pd.read_csv(os.path.join(EXP_DIR, "store_kpis.csv"))
    sup_scorecard = pd.read_csv(os.path.join(EXP_DIR, "supplier_scorecard.csv"))
    sup_perf = pd.read_csv(os.path.join(EXP_DIR, "supplier_performance.csv"))

    py_rev = round(store_kpis["revenue"].sum(), 2)
    # Note: NB1 corrected 1,014 rounding discrepancies of $0.01 in line_total (~$1.16 total)
    assert abs(sql_rev - py_rev) < 5.0, f"Revenue mismatch: SQL={sql_rev} vs Python={py_rev}"
    py_otif = round(sup_scorecard["otif_count"].sum() / sup_scorecard["delivered_pos"].sum() * 100, 2)
    assert abs(sql_otif - py_otif) < 0.05, f"OTIF mismatch: SQL={sql_otif} vs NB3={py_otif}"
    nb2_otif = round(sup_perf["otif"].sum() / sup_perf["total_pos"].sum() * 100, 2)
    assert abs(sql_otif - nb2_otif) < 0.05, f"OTIF mismatch: SQL={sql_otif} vs NB2={nb2_otif}"

    print(f"  Net Revenue:         ${sql_rev:,.2f} (Python cleaned: ${py_rev:,.2f})")
    print(f"  Gross Profit Margin: {sql_margin}%")
    print(f"  Average Order Value: ${sql_aov:,.2f}")
    print(f"  Overall OTIF Rate:   {sql_otif}% (NB2={nb2_otif}%, NB3={py_otif}%)")
    print(f"  Stock-out Rate:      {sql_stockout}%")

    # 5. Processed CSVs check
    print("\n[5/6] Checking processed CSV files...")
    for fname in EXPECTED_PROCESSED_FILES:
        fpath = os.path.join(PROC_DIR, fname)
        assert os.path.exists(fpath) and os.path.getsize(fpath) > 0, f"Missing/empty: {fname}"
    print(f"  PASS: All {len(EXPECTED_PROCESSED_FILES)} processed CSVs present")

    # 6. Export CSVs & PNG charts check
    print("\n[6/6] Checking export CSVs and charts...")
    for fname in EXPECTED_EXPORT_CSVS:
        fpath = os.path.join(EXP_DIR, fname)
        assert os.path.exists(fpath) and os.path.getsize(fpath) > 0, f"Missing/empty export: {fname}"
    pngs = [f for f in os.listdir(EXP_DIR) if f.endswith(".png")]
    assert len(pngs) >= 20, f"Expected >=20 PNG charts, found {len(pngs)}"
    print(f"  PASS: {len(EXPECTED_EXPORT_CSVS)} export CSVs and {len(pngs)} PNG charts present")

    conn.close()
    print("\n" + "=" * 65)
    print("ALL VALIDATION CHECKS PASSED")
    print("=" * 65)


if __name__ == "__main__":
    main()

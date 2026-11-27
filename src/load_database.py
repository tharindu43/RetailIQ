"""
RetailIQ – Database Loader
===========================
Reads all 13 raw CSV files and loads them into retailiq.db (SQLite).
Applies the schema from database/schema/01_create_schema.sql first.

Usage:
    python src/load_database.py

Pre-requisite:
    Run python src/generate_data.py first to create the raw CSV files.

Output:
    database/retailiq.db
"""

import os
import sqlite3
import pandas as pd
import time

BASE_DIR  = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR   = os.path.join(BASE_DIR, "data", "raw")
DB_PATH   = os.path.join(BASE_DIR, "database", "retailiq.db")
SCHEMA_SQL = os.path.join(BASE_DIR, "database", "schema", "01_create_schema.sql")

print("=" * 60)
print("RetailIQ – Database Loader")
print(f"Database: {DB_PATH}")
print("=" * 60)

# ── Connect ───────────────────────────────────────────────────────────────────
conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON")
conn.execute("PRAGMA journal_mode = WAL")   # faster writes
cursor = conn.cursor()

# ── Apply schema ──────────────────────────────────────────────────────────────
print("\nStep 1: Applying schema...")
with open(SCHEMA_SQL, "r") as f:
    schema_sql = f.read()
conn.executescript(schema_sql)
conn.commit()
print("  ✓ Schema created successfully")

# ── Table load order (respects FK dependencies) ───────────────────────────────
# (parent tables before child tables)
load_config = [
    ("01_regions.csv",             "Regions",             None),
    ("02_stores.csv",              "Stores",              None),
    ("03_warehouses.csv",          "Warehouses",          None),
    ("04_categories.csv",          "Categories",          None),
    ("05_suppliers.csv",           "Suppliers",           None),
    ("06_products.csv",            "Products",            None),
    ("07_customers.csv",           "Customers",           None),
    ("08_sales.csv",               "Sales",               None),
    ("09_sales_items.csv",         "Sales_Items",         None),
    ("10_returns.csv",             "Returns",             None),
    ("11_inventory_snapshots.csv", "Inventory_Snapshots", None),
    ("12_purchase_orders.csv",     "Purchase_Orders",     None),
    ("13_stock_transfers.csv",     "Stock_Transfers",     None),
]

print("\nStep 2: Loading tables...")
row_counts = {}

for filename, table_name, _ in load_config:
    filepath = os.path.join(RAW_DIR, filename)
    if not os.path.exists(filepath):
        print(f"  ✗ MISSING: {filename} – run generate_data.py first")
        continue

    start = time.time()
    df = pd.read_csv(filepath, low_memory=False)

    # SQLite has a 999-variable limit per statement.
    # Safe chunk size = floor(999 / number_of_columns)
    max_vars   = 999
    n_cols     = len(df.columns)
    chunk_size = max(1, max_vars // n_cols)
    df.to_sql(table_name, conn, if_exists="append", index=False,
              chunksize=chunk_size)
    conn.commit()

    elapsed = time.time() - start
    row_counts[table_name] = len(df)
    print(f"  ✓ {table_name:<25} {len(df):>12,} rows  ({elapsed:.1f}s)")

# ── Validation ────────────────────────────────────────────────────────────────
print("\nStep 3: Validating row counts...")
all_ok = True
for table_name, expected in row_counts.items():
    actual = cursor.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]
    status = "✓" if actual == expected else "✗ MISMATCH"
    if actual != expected:
        all_ok = False
    print(f"  {status} {table_name:<25} expected={expected:,}  loaded={actual:,}")

# ── Foreign key check ─────────────────────────────────────────────────────────
print("\nStep 4: Foreign key integrity check...")
fk_violations = cursor.execute("PRAGMA foreign_key_check").fetchall()
if fk_violations:
    print(f"  ✗ {len(fk_violations)} foreign key violations found:")
    for v in fk_violations[:10]:
        print(f"    {v}")
else:
    print("  ✓ No foreign key violations")

# ── Summary ───────────────────────────────────────────────────────────────────
conn.close()
total = sum(row_counts.values())
print("\n" + "=" * 60)
if all_ok and not fk_violations:
    print("DATABASE LOADED SUCCESSFULLY")
else:
    print("DATABASE LOADED WITH WARNINGS – check output above")
print(f"Total rows loaded: {total:,}")
print(f"Database file: {DB_PATH}")
print("=" * 60)

import sqlite3, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
conn = sqlite3.connect(os.path.join(BASE, 'database', 'retailiq.db'))
cur  = conn.cursor()
tables = cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
print('Tables in DB:')
for t in tables:
    cnt = cur.execute(f"SELECT COUNT(*) FROM {t[0]}").fetchone()[0]
    print(f"  {t[0]:<30} {cnt:>12,} rows")
conn.close()
print("DB check complete.")

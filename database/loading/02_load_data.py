"""
RetailIQ – Database Loader Entry Point
=======================================
Delegates to src/load_database.py to create schema and load all 13 raw CSVs
into database/retailiq.db.

Usage:
    python database/loading/02_load_data.py
"""

import os
import runpy

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOADER_SCRIPT = os.path.join(ROOT_DIR, "src", "load_database.py")

if __name__ == "__main__":
    runpy.run_path(LOADER_SCRIPT, run_name="__main__")

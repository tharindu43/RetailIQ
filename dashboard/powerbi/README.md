# Power BI Dashboard Guide

> **Note:** `.pbix` is a proprietary binary file format created exclusively by Microsoft Power BI Desktop on Windows. Because Power BI Desktop is not installed in this environment, no binary `.pbix` file is committed here. Instead, this repository includes:
> - **`../dax_measures/dax_measures.txt`** — Complete, copy-paste-ready DAX measure definitions and page-by-page build specifications.
> - **`../RetailIQ_Interactive_Dashboard.html`** — Live, offline-capable interactive HTML BI dashboard built directly from `database/retailiq.db` and `data/exports/*.csv`.
> - **`../screenshots/`** — 5 high-resolution dashboard preview images generated from the validated dataset.

## How to Build `RetailIQ.pbix` in Power BI Desktop

1. Install **Power BI Desktop** and the **SQLite ODBC Driver** (64-bit).
2. Open Power BI Desktop → **Get Data → ODBC** (or SQLite connector) and point to `database/retailiq.db`.
3. Load all 13 tables (`Regions` through `Stock_Transfers`) and verify relationships match `documentation/ERD/ERD.md`.
4. Create a blank measures table (`_Measures`) and paste the measures from `dashboard/dax_measures/dax_measures.txt`.
5. Build the dashboard pages following the specifications in `dax_measures.txt` and save as `dashboard/powerbi/RetailIQ.pbix`.

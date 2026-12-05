<div align="center">

# 🛒 RetailIQ
### Retail Sales & Inventory Performance Analytics

**Client:** Apex Retail Corporation &nbsp;|&nbsp; **Analyst:** Tharindu Perera &nbsp;|&nbsp; **Period:** Jan 2024 – Dec 2025

[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)](https://python.org)
[![SQLite](https://img.shields.io/badge/SQLite-3-lightblue?logo=sqlite)](https://sqlite.org)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter)](https://jupyter.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Data: Synthetic](https://img.shields.io/badge/Data-Synthetic-yellow)](data/raw/)

</div>

---

> ⚠️ **Synthetic Data Notice**  
> Every dataset in this project is **artificially generated** for educational and analytical purposes.  
> No real customers, products, or financial figures were used. The data is designed to reflect realistic retail patterns — seasonality, regional differences, supplier variability, and customer behaviour.

---

## 📋 Table of Contents

- [Project Overview](#-project-overview)
- [Business Problems](#-business-problems-addressed)
- [Key Results](#-key-results)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Quick Start](#-quick-start)
- [Notebooks](#-notebooks)
- [Database](#-database)
- [Key Outputs](#-key-outputs)
- [Weekly Progress](#-weekly-progress)

---

## 🔍 Project Overview

**RetailIQ** is an end-to-end data analytics and business intelligence project built during an individual internship at Apex Retail Corporation. The project turns raw transactional data from **25 retail stores across 4 US regions** into actionable business insights.

The analysis covers:
- 2 years of sales data (Jan 2024 – Dec 2025)
- 805,928 database records across 13 tables
- \$48.51M in total net revenue analysed (\$19.25M gross profit, 39.68% margin)
- 10,499 active registered customers segmented using RFM methodology

---

## 🎯 Business Problems Addressed

| # | Problem | Analytics Solution |
|---|---------|-------------------|
| 1 | Stock-outs in some stores while others hold excess inventory | ROP Analysis + Inventory Snapshots |
| 2 | Slow-moving products tying up working capital (deadstock) | 90-day Deadstock Identification |
| 3 | Supplier delays and inconsistent reliability | OTIF Supplier Scorecard |
| 4 | Delayed and unreliable sales/inventory reporting | SQLite database + SQL KPI queries |
| 5 | Limited visibility into customer purchasing behaviour | RFM Segmentation + CLV |
| 6 | Difficulty identifying profitable products, stores, and channels | Pareto Analysis + Margin Contribution |

---

## 📊 Key Results

<table>
<tr>
<td align="center"><strong>$48.51M</strong><br>Total Net Revenue</td>
<td align="center"><strong>39.68%</strong><br>Gross Profit Margin</td>
<td align="center"><strong>$438.94</strong><br>Avg Order Value</td>
<td align="center"><strong>73.72%</strong><br>Overall OTIF Rate</td>
</tr>
<tr>
<td align="center"><strong>8.02%</strong><br>Stock-out Rate</td>
<td align="center"><strong>10,499</strong><br>Active Customers</td>
<td align="center"><strong>110,524</strong><br>Completed Orders</td>
<td align="center"><strong>34</strong><br>Output Files</td>
</tr>
</table>

### Revenue by Region
| Region | Revenue | Orders | Top Store |
|--------|---------|--------|-----------|
| 🏆 East | \$15.56M | 31,261 | Apex East Philadelphia |
| South | \$14.16M | 30,999 | Apex South Houston |
| Midwest | \$9.64M | 26,130 | — |
| West | \$9.15M | 22,134 | — |

### RFM Customer Segments
| Segment | Customers | Revenue Share |
|---------|-----------|---------------|
| 🥇 Loyal Customers | 2,298 | \$9.86M |
| ⚠️ At Risk | 1,279 | \$5.77M |
| 🌟 Champions | 845 | \$4.64M |
| 💀 Lost | 1,781 | \$4.27M |

---

## 🛠️ Technology Stack

| Tool | Version | Purpose |
|------|---------|---------|
| **Python** | 3.12 | Data generation, cleaning, analysis |
| **pandas** | 2.2.2 | Data manipulation |
| **numpy** | 1.26.4 | Numerical computing |
| **matplotlib / seaborn** | 3.10.8 / 0.13.2 | Data visualisation |
| **mlxtend** | 0.23.1 | Market Basket Analysis (Apriori) |
| **scikit-learn** | 1.4.2 | Supporting ML utilities |
| **SQLite** | 3 | Relational database (via sqlite3) |
| **SQLAlchemy** | 2.0.44 | Python–DB ORM layer |
| **Jupyter Notebook** | 7.3.2 | Interactive analysis environment |
| **Power BI Desktop** | — | Interactive dashboard |
| **DAX** | — | Power BI calculated measures |
| **Git / GitHub** | — | Version control |

---

## 📁 Project Structure

```
RetailIQ/
│
├── 📂 data/
│   ├── raw/                    ← 13 synthetic CSV files (never modified)
│   ├── processed/              ← Cleaned datasets (output of Notebook 1)
│   └── exports/                ← Analysis outputs: 14 CSVs + 20 PNG charts
│
├── 📂 database/
│   ├── schema/                 ← 01_create_schema.sql (13-table DDL)
│   ├── loading/                ← 02_load_data.py (database loader)
│   ├── cleaning/               ← 03_cleaning_validation.sql (9 DQ audit queries)
│   ├── kpis/                   ← 04_kpi_calculations.sql & 05_business_questions.sql
│   └── retailiq.db             ← SQLite database (~68 MB, 805,928 rows)
│
├── 📂 notebooks/
│   ├── 01_data_quality_audit.ipynb         ← Data cleaning & profiling
│   ├── 02_exploratory_data_analysis.ipynb  ← EDA & visualisations
│   └── 03_advanced_analytics.ipynb         ← RFM, ROP, Market Basket, CLV
│
├── 📂 dashboard/
│   ├── RetailIQ_Interactive_Dashboard.html ← Live offline-ready BI dashboard
│   ├── powerbi/                ← Power BI Desktop setup guide (README.md)
│   ├── screenshots/            ← 5 dashboard page preview PNGs
│   └── dax_measures/           ← 32 DAX measures documented
│
├── 📂 reports/
│   ├── executive_report/       ← Executive Report (PDF + Markdown)
│   └── presentation/           ← Presentation Deck (PDF + Speaker Script)
│
├── 📂 documentation/
│   ├── ERD/                    ← Entity Relationship Diagram
│   ├── data_dictionary/        ← Full column-level data dictionary
│   ├── KPI_definitions/        ← 29 KPIs with formulas & assumptions
│   └── weekly_progress/        ← Week-by-week project logs
│
├── 📂 src/
│   ├── generate_data.py        ← Synthetic data generator (seed=42)
│   └── load_database.py        ← Database builder & validator
│
├── 📂 tests/
│   └── validation_checks.py   ← SQL cross-validation script
│
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+ installed
- Git installed
- (Optional) Power BI Desktop for the dashboard

### 1 — Clone the Repository

```bash
git clone https://github.com/tharindu43/RetailIQ.git
cd RetailIQ
```

### 2 — Install Dependencies

```bash
pip install -r requirements.txt
```

### 3 — Generate Synthetic Data

```bash
python src/generate_data.py
```
> Creates all 13 raw CSV files in `data/raw/`. Uses fixed seed (42) — always produces identical output.

### 4 — Build the Database

```bash
python src/load_database.py
```
> Creates `database/retailiq.db` with all 13 tables and 805,928 rows loaded and validated (alternatively run `python database/loading/02_load_data.py`).

### 5 — Run the Notebooks (in order)

```bash
jupyter notebook
```

| Notebook | Purpose | Runtime |
|----------|---------|---------|
| `01_data_quality_audit.ipynb` | Data cleaning & profiling | ~1 min |
| `02_exploratory_data_analysis.ipynb` | EDA, charts, trends | ~2 min |
| `03_advanced_analytics.ipynb` | RFM, ROP, Market Basket, CLV | ~2 min |

### 6 — Run SQL KPI Validation

```bash
python tests/validation_checks.py
```

### 7 — Dashboard & Reports

- **Interactive BI Dashboard:** Open `dashboard/RetailIQ_Interactive_Dashboard.html` in any web browser (no server or license required), or view the 5 page previews in `dashboard/screenshots/`.
- **Power BI Desktop:** Follow `dashboard/powerbi/README.md` to connect Power BI Desktop to `database/retailiq.db` and import the 32 measures from `dashboard/dax_measures/dax_measures.txt`.
- **Executive Report & Presentation:** View `reports/executive_report/RetailIQ_Executive_Report.pdf` and `reports/presentation/RetailIQ_Presentation.pdf`.

---

## 📓 Notebooks

### Notebook 1 — Data Quality Audit
**Goal:** Profile all 13 raw datasets and produce clean versions.

Covers: missing values, duplicate detection, data type validation, outlier flagging, referential integrity checks. All cleaning decisions are logged to `data/exports/data_cleaning_audit_log.csv`.

**Output:** 13 cleaned CSVs → `data/processed/`

---

### Notebook 2 — Exploratory Data Analysis
**Goal:** Understand patterns and trends across sales, inventory, customers, suppliers, and stores.

Charts produced (12 EDA PNGs, plus 4 DQ PNGs in NB1 and 4 Advanced PNGs in NB3 = 20 total):
- Monthly and annual revenue trends
- Seasonality analysis
- Regional and store performance
- Channel split (In-Store vs E-Commerce)
- Category performance
- Customer behaviour
- Supplier OTIF comparison
- Returns analysis
- Discount effectiveness
- Inventory overview

---

### Notebook 3 — Advanced Analytics
**Goal:** Implement 8 advanced analytical models to answer the key business questions.

| Analysis | Method | Output |
|----------|--------|--------|
| RFM Customer Segmentation | Quartile scoring | `rfm_segments.csv` |
| Customer Lifetime Value | Historical CLV formula | `customer_clv.csv` |
| Reorder Point Analysis | Z-score safety stock model | `rop_analysis.csv` |
| Deadstock Identification | 90-day zero-sales filter | `deadstock_products.csv` |
| Market Basket Analysis | Apriori algorithm (mlxtend) | `market_basket_rules.csv` |
| Product Margin Contribution | Pareto / gross profit % | `product_margin_contribution.csv` |
| Supplier Scorecard | OTIF + defect + lead time | `supplier_scorecard.csv` |
| Store Performance | Revenue, density, margin | `store_kpis.csv` |

---

## 🗄️ Database

**Engine:** SQLite 3 (file: `database/retailiq.db`, ~68 MB)

### Schema (13 tables)

```
Regions (4) ──< Stores (25)
Regions (4) ──< Warehouses (4)
Categories (12) ──< Products (1,200)
Suppliers (35) ──< Products (1,200)
Customers (10,501) ──< Sales (111,080)
Stores (25) ──< Sales (111,080)
Sales ──< Sales_Items (298,939)
Products ──< Sales_Items (298,939)
Sales_Items ──< Returns (8,968)
Stores ──< Inventory_Snapshots (362,160)
Products ──< Inventory_Snapshots (362,160)
Suppliers ──< Purchase_Orders (8,000)
Warehouses ──< Purchase_Orders (8,000)
Warehouses ──< Stock_Transfers (5,000)
Stores ──< Stock_Transfers (5,000)
```

### SQL Scripts
| File | Purpose |
|------|---------|
| `database/schema/01_create_schema.sql` | Full DDL — creates all 13 tables with FK constraints |
| `database/kpis/04_kpi_calculations.sql` | All 29 KPI queries |
| `database/kpis/05_business_questions.sql` | 10 executive business questions answered in SQL |

---

## 📦 Key Outputs

### Analysis Exports (`data/exports/`)

| File | Description |
|------|-------------|
| `rfm_segments.csv` | 10,499 customers with RFM scores and segment labels |
| `rfm_segment_summary.csv` | Segment-level aggregates |
| `customer_clv.csv` | Historical CLV estimate per customer |
| `rop_analysis.csv` | Calculated vs set reorder points for all 1,142 products |
| `deadstock_products.csv` | Products with zero sales in last 90 days |
| `market_basket_rules.csv` | Category association rules (Apriori) |
| `product_margin_contribution.csv` | Pareto + gross margin by product |
| `supplier_scorecard.csv` | OTIF, lead time, defect rate by supplier |
| `store_kpis.csv` | Revenue, margin %, AOV, sales density per store |
| `data_cleaning_audit_log.csv` | Every cleaning decision documented |

### Charts (`data/exports/`)
20 PNG charts covering data quality (4), EDA (12), and advanced analytics (4), plus 5 BI dashboard preview PNGs in `dashboard/screenshots/`.

---

## 📅 Weekly Progress

| Week | Focus | Status |
|------|-------|--------|
| 1 | Planning, ERD, schema design, data dictionary | ✅ Complete |
| 2 | Data generation, database build, SQL KPIs | ✅ Complete |
| 3 | Data Quality Audit (Notebook 1) | ✅ Complete |
| 4 | EDA and visualisations (Notebook 2) | ✅ Complete |
| 5 | Advanced analytics — RFM, ROP, Market Basket (Notebook 3) | ✅ Complete |
| 6 | Power BI dashboard development | ✅ Complete |
| 7 | Executive report and presentation | ✅ Complete |
| 8 | Final validation, documentation, GitHub submission | ✅ Complete |

---

## 📌 Important Notes

1. **Raw data is never modified.** The `data/raw/` CSVs are the source of truth. All transformations happen in notebooks and are saved to `data/processed/`.
2. **Returns are not negative sales.** They live in a separate `Returns` table with their own records.
3. **Guest customer** uses `customer_id = 1` — excluded from RFM and CLV analyses.
4. **Exit code 1 from nbconvert** on Windows is caused by harmless zmq/IPython warnings — the notebooks execute and save successfully.
5. **Power BI** requires Power BI Desktop on Windows to generate a binary `.pbix` file; `dashboard/RetailIQ_Interactive_Dashboard.html` provides an immediate cross-platform browser dashboard alongside `dashboard/dax_measures/dax_measures.txt`.

---

## 🪪 License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.  
All data is synthetic and free to use for educational purposes.

---

<div align="center">

**Built with 💙 by Tharindu Perera**  
Data Analytics Internship Project | Apex Retail Corporation | 2026

</div>

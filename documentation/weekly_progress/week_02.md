# Week 2 Progress Log
**RetailIQ | Apex Retail Corporation**  
**Week:** 2 of 8  
**Focus:** Synthetic data generation, database loading, initial validation

---

## Work Completed This Week

### Synthetic Data Generator (`src/generate_data.py`)
- Wrote and tested the data generator with fixed random seed (42)
- Implemented realistic business logic:
  - Seasonal demand multipliers (Christmas peak ×1.6, January slump ×0.75)
  - Weekend sales boost (×1.20)
  - Regional revenue differences (East highest, Midwest lowest)
  - Market basket affinity (60% same-category items per basket)
  - Supplier delay patterns (18% late delivery rate using Poisson distribution)
  - 8% stock-out pattern in inventory snapshots
  - 3% return rate on completed line items
  - Guest checkout (Customer ID 1) for anonymous transactions

### Dataset Generated (All Synthetic)

| Table | Rows |
|-------|------|
| Regions | 4 |
| Stores | 25 |
| Warehouses | 4 |
| Categories | 12 |
| Suppliers | 35 |
| Products | 1,200 |
| Customers | 10,501 |
| Sales | 111,080 |
| Sales_Items | 298,939 |
| Returns | 8,968 |
| Inventory_Snapshots | 362,160 |
| Purchase_Orders | 8,000 |
| Stock_Transfers | 5,000 |
| **TOTAL** | **805,928** |

### Database Loader (`src/load_database.py`)
- Wrote the database loading script
- Fixed SQLite "too many SQL variables" error (chunk size calculation)
- Successfully loaded all 805,928 rows into `database/retailiq.db`
- Row count validation: all 13 tables passed ✅
- Foreign key integrity check: 0 violations ✅

---

## KPI Validation Results (SQL against live database)

| KPI | Value |
|-----|-------|
| Total Net Revenue (2024–2025) | \$48,513,942 |
| Gross Profit Margin | 39.68% |
| Average Order Value | \$438.94 |
| Overall OTIF Rate | 73.72% |
| Stock-out Rate | 8.02% |
| East Region Revenue | \$15,562,017 (highest) |
| Midwest Revenue | \$9,644,758 (lowest) |
| E-Commerce share | 35% of orders |

---

## Technical Issues and Solutions

| Issue | Solution |
|-------|---------|
| `too many SQL variables` error when loading with pandas `to_sql` | Calculated safe chunk size as `floor(999 / columns)` |
| PowerShell `&&` not valid statement separator | Used `;` instead |
| Notebook 1 execution slow (362K rows inventory export) | Expected — large table, runs correctly |

---

## Deliverables Produced

| File | Location | Status |
|------|---------|--------|
| Data generator | `src/generate_data.py` | ✅ Tested and working |
| Database loader | `src/load_database.py` | ✅ Tested and working |
| SQLite database | `database/retailiq.db` | ✅ 805,928 rows loaded |
| Raw CSV files (13) | `data/raw/` | ✅ All generated |
| SQL schema | `database/schema/01_create_schema.sql` | ✅ Complete |
| KPI queries | `database/kpis/04_kpi_calculations.sql` | ✅ Validated |
| Business questions | `database/kpis/05_business_questions.sql` | ✅ Written |
| Validation script | `tests/validation_checks.py` | ✅ All passed |

---

## Next Week Plan (Week 3)

- Run Notebook 1: Data Quality Audit and Cleaning
- Document all data quality issues found
- Export cleaned datasets to `data/processed/`
- Create data quality visualisations

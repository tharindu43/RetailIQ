# Week 1 Progress Log
**RetailIQ | Apex Retail Corporation**  
**Week:** 1 of 8  
**Focus:** Project planning, folder structure, ERD design, data dictionary

---

## Work Completed This Week

### Day 1–2: Project Understanding and Planning
- Read the CCA Data Analyst Internship Project Brief
- Analysed the business problems facing Apex Retail Corporation
- Identified the 10 core business questions to answer
- Drafted the project architecture and 8-week schedule

### Day 3: Repository and Folder Structure
- Created `RetailIQ/` project root on local machine
- Established the full folder structure (data, database, notebooks, dashboard, reports, documentation, src, tests)
- Wrote `README.md` with setup and usage instructions
- Created `requirements.txt` with all Python dependencies
- Installed missing package: `mlxtend` (for Market Basket Analysis)

### Day 4: Database Design
- Designed the 13-table relational database schema
- Defined all primary keys and foreign keys
- Created `database/schema/01_create_schema.sql` with SQLite-compatible DDL
- Added performance indexes for common analytical queries
- Verified schema logic and relationship integrity

### Day 5: Data Dictionary and KPI Definitions
- Wrote the complete data dictionary (`documentation/data_dictionary/data_dictionary.md`)
  - 13 tables documented with column-level descriptions
  - Business context for every field
  - Notes on nullable fields and data quality expectations
- Wrote the KPI definitions reference (`documentation/KPI_definitions/kpi_definitions.md`)
  - 29 KPIs defined with formula, business meaning, source fields, assumptions, and limitations
  - Honestly documented which KPIs cannot be calculated from available data

---

## Deliverables Produced

| File | Location | Status |
|------|---------|--------|
| Project folder structure | `RetailIQ/` | ✅ Complete |
| README.md | `RetailIQ/README.md` | ✅ Complete |
| requirements.txt | `RetailIQ/requirements.txt` | ✅ Complete |
| Database schema | `database/schema/01_create_schema.sql` | ✅ Complete |
| Data dictionary | `documentation/data_dictionary/data_dictionary.md` | ✅ Complete |
| KPI definitions | `documentation/KPI_definitions/kpi_definitions.md` | ✅ Complete |
| Week 1 progress log | `documentation/weekly_progress/week_01.md` | ✅ This file |

---

## Technical Decisions Made

1. **Database:** SQLite chosen for simplicity, portability, and Windows compatibility
2. **Dataset:** Synthetic data generation confirmed (no real data available)
3. **Random seed:** Fixed at 42 for reproducibility
4. **Analysis period:** 2024-01-01 to 2025-12-31 (2 full years)
5. **Return handling:** Separate Returns table, NOT negative sales quantities
6. **Guest customer:** Customer ID = 1 reserved for Guest/Anonymous transactions

---

## Issues and Notes

- No existing project files found in workspace — starting fresh ✓
- Python 3.12.10 confirmed working
- All required packages installed except `mlxtend` (installed this week)
- Power BI Desktop needs to be installed separately — cannot be automated

---

## Next Week Plan (Week 2)

- Run synthetic data generator to create all 13 raw CSVs
- Load data into SQLite database
- Validate row counts and foreign key integrity
- Begin data quality assessment

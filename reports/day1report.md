# Day 1 Data Quality Summary

## Project Overview

The objective of Day 1 was to set up the project environment, ingest the provided datasets, fetch live NAV data from MFAPI, perform initial data exploration, and validate the consistency of AMFI codes across datasets.

---

# 1. Project Setup

### Folder Structure Created

* data/raw
* data/processed
* notebooks
* sql
* dashboard
* reports

### Dependencies Installed

* pandas
* numpy
* matplotlib
* seaborn
* plotly
* sqlalchemy
* requests
* scipy
* jupyter

### Version Control

* Git repository initialized
* GitHub repository connected
* Initial project commit completed

---

# 2. Dataset Exploration

## Dataset 1: 01_fund_master.csv

Rows: 40

Columns: 15

Key Columns:

* amfi_code               int64
* fund_house             object
* scheme_name            object
* category               object
* sub_category           object
* plan                   object
* launch_date            object
* benchmark              object
* expense_ratio_pct     float64
* exit_load_pct         float64
* min_sip_amount          int64
* min_lumpsum_amount      int64
* fund_manager           object
* risk_category          object
* sebi_category_code     object
* dtype: object


Observations:

* Total missing values: 0
* Duplicate rows: 0
* Data types verified
* No critical issues found

---

## Dataset 2: 02_nav_history.csv

Rows: 4600

Columns: 3

Key Columns:

* amfi_code
* nav
* date

Observations:

* Missing values: 0
* Duplicate rows: 0
* Date column requires formatting: No
* No critical issues found

---

## Dataset 3: 03_aum_by_fund_house.csv

Rows: 90

Columns: 5

Key Columns:

* date               object
* fund_house         object
* aum_lakh_crore    float64
* aum_crore           int64
* num_schemes         int64

Observations:

* Missing values: 0
* Duplicate rows: 0
* Date column requires formatting: No
* No critical issues found

---

## Dataset 4: 04_monthly_sip_inflows.csv

Rows: 48

Columns: 6

Key Columns:

* month                         object
* sip_inflow_crore               int64
* active_sip_accounts_crore    float64
* new_sip_accounts_lakh        float64
* sip_aum_lakh_crore           float64
* yoy_growth_pct               float64

Observations:

* Missing values: 0
* Duplicate rows: 0
* Date column requires formatting: No
* No critical issues found

---


## Dataset 5: 05_category_inflows.csv

Rows: 144

Columns: 3

Key Columns:

* month                object
* category             object
* net_inflow_crore    float64

Observations:

* Missing values: 0
* Duplicate rows: 0
* Date column requires formatting: No
* No critical issues found


---


## Dataset 6: 06_industry_folio_count.csv

Rows: 21

Columns: 6

Key Columns:

* month                   object
* total_folios_crore     float64
* equity_folios_crore    float64
* debt_folios_crore      float64
* hybrid_folios_crore    float64
* others_folios_crore    float64

Observations:

* Missing values: 0
* Duplicate rows: 0
* Date column requires formatting: No
* No critical issues found

---


## Dataset 7: 07_scheme_performance.csv

Rows: 40

Columns: 19

Key Columns:

* amfi_code               int64
* scheme_name            object
* fund_house             object
* category               object
* plan                   object
* return_1yr_pct        float64
* return_3yr_pct        float64
* return_5yr_pct        float64
* benchmark_3yr_pct     float64
* alpha                 float64
* beta                  float64
* sharpe_ratio          float64
* sortino_ratio         float64
* std_dev_ann_pct       float64
* max_drawdown_pct      float64
* aum_crore               int64
* expense_ratio_pct     float64
* morningstar_rating      int64
* risk_grade             object

Observations:

* Missing values: 0
* Duplicate rows: 0
* Date column requires formatting: No
* No critical issues found

---


## Dataset 8: 08_investor_transactions.csv

Rows: 32778

Columns: 13

Key Columns:

* investor_id            object
* transaction_date       object
* amfi_code               int64
* transaction_type       object
* amount_inr              int64
* state                  object
* city                   object
* city_tier              object
* age_group              object
* gender                 object
* annual_income_lakh    float64
* kyc_status             object

Observations:

* Missing values: 0
* Duplicate rows: 0
* Date column requires formatting: No
* No critical issues found

---


## Dataset 9: 09_portfolio_holdings.csv

Rows: 322

Columns: 8

Key Columns:

* amfi_code              int64
* stock_symbol          object
* stock_name            object
* sector                object
* weight_pct           float64
* market_value_cr      float64
* current_price_inr    float64
* portfolio_date        object

Observations:

* Missing values: 0
* Duplicate rows: 0
* Date column requires formatting: No
* No critical issues found

---


## Dataset 10: 10_benchmark_indices.csv

Rows: 8050

Columns: 3

Key Columns:

* date            object
* index_name      object
* close_value    float64

Observations:

* Missing values: 0
* Duplicate rows: 0
* Date column requires formatting: No
* No critical issues found

---



---

# 3. Fund Master Analysis

## Fund Houses

Total Unique Fund Houses: 10

Examples:

* HDFC Mutual Fund
* SBI Mutual Fund
* ICICI Prudential Mutual Fund
* Nippon India Mutual Fund
* Kotak Mutual Fund

## Categories

Total Categories: 2

Examples:

* Equity
* Debt

## Sub Categories

Total Sub Categories: 12

Examples:

* Large Cap Fund
* Mid Cap Fund
* Small Cap Fund
* ELSS
* Flexi Cap Fund

## Risk Grades

Unique Risk Levels:

* Low
* Moderate
* Moderately High
* High
* Very High  

---

# 4. Live NAV Data Collection

Data Source:

MFAPI

Schemes Downloaded:

1. HDFC Top 100 Direct Growth
2. SBI Bluechip Fund
3. ICICI Prudential Bluechip Fund
4. Nippon India Large Cap Fund
5. Axis Bluechip Fund
6. Kotak Bluechip Fund

Result:

* API response successfully fetched
* JSON data converted to CSV
* Files stored in data/raw

---

# 5. AMFI Code Validation

Validation Objective:

Verify that all AMFI codes available in fund_master are present in nav_history.

Results:

Total AMFI Codes in fund_master: 40

Total AMFI Codes in nav_history: 40

Matching Codes: All

Missing Codes: 0



---

# 6. Data Quality Findings

### Missing Values

None

### Duplicate Records

None


### Data Type Issues

* None

---

# 7. Conclusion

Day 1 successfully completed the project setup and data ingestion phase.

Achievements:

* Project structure created.
* Dependencies installed.
* Datasets loaded and inspected.
* Live NAV data collected through API.
* Fund master explored.
* AMFI code validation performed.
* Initial data quality assessment completed.

Next Steps:

* Data cleaning and preprocessing.
* Missing value treatment.
* NAV return calculations.
* Performance metric computation.
* Dashboard development.
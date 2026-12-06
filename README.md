# Medicaid Enrollment & Eligibility Analytics DataMart

## Project Overview

An independent exploratory healthcare analytics project designed to develop practical experience in data analysis, healthcare reporting, dimensional modeling, data quality management, statistical modeling, and business intelligence.

The project uses publicly available Centers for Medicare & Medicaid Services (CMS) Medicaid and CHIP datasets to develop a MySQL DataMart supported by Python ETL processes, SQL analytics, Tableau dashboards, and technical documentation.

## Project Motivation

With an academic background in Computer Science and Applied Mathematics and professional experience in software engineering and healthcare operations, I developed this project to explore the application of my technical skills to healthcare analytics.

The project provides hands-on experience with the analytical lifecycle, from raw data extraction and transformation to database design, reporting, statistical evaluation, and functional testing.

## Technologies Used

| Technology | Application |
|---|---|
| Python | ETL and statistical analysis |
| Pandas | Data profiling, cleaning, and transformation |
| NumPy | Numerical calculations and model evaluation |
| MySQL | Relational database and DataMart |
| SQL | Data extraction, validation, and analytics |
| SQLAlchemy | Python-to-database integration |
| PyMySQL | MySQL database connectivity |
| Tableau | Interactive visualization and reporting |
| Scikit-learn | Linear regression modeling |
| Matplotlib | Statistical model visualization |
| Git | Version control |

## Data Sources

Publicly available CMS datasets covering Medicaid and CHIP enrollment and eligibility.

- Medicaid enrollment and application reporting data.
- Medicaid enrollment by eligibility group.

Source: https://data.medicaid.gov/

### Dataset Summary

| Dataset | Source Records | Processed Records |
|---|---:|---:|
| Enrollment | 11,322 | 5,712 |
| Eligibility | 31,164 | 31,164 |
| Total | 42,486 | 36,876 |

A total of 5,610 superseded enrollment reporting records were removed to prevent double counting.

## Project Architecture

CMS Source Datasets → Python Data Profiling → ETL Pipeline → MySQL DataMart → SQL Analytics and Validation → Tableau Dashboards and Statistical Modeling

## Dimensional Data Model

The DataMart uses a fact constellation schema consisting of two fact tables and two shared dimension tables.

| Table | Type | Records |
|---|---|---:|
| dim_state | Dimension | 53 |
| dim_date | Dimension | 156 |
| fact_enrollment | Fact | 5,712 |
| fact_eligibility | Fact | 31,164 |

Primary keys, composite keys, and foreign key constraints support record uniqueness and referential integrity.

Enrollment and eligibility fact tables are maintained separately to preserve their respective levels of granularity and prevent inaccurate aggregation.

## ETL Pipeline

The Python ETL process includes:

- Source data extraction and profiling.
- Column and data type standardization.
- Reporting period transformation.
- Superseded reporting version resolution.
- Geographic identifier standardization.
- Missing and suppressed value handling.
- Data quality flag preservation.
- MySQL database loading.
- Record-count reconciliation.
- Reporting dataset extraction.

## SQL Analytics and Data Mining

SQL queries were developed to support:

- Historical Medicaid enrollment analysis.
- Year-over-year enrollment comparisons.
- Month-over-month enrollment comparisons.
- Eligibility group analysis.
- Reporting status identification.
- Data quality assessment.
- Threshold-based anomaly screening.

Monthly enrollment changes of at least 10% in absolute value were flagged for further investigation.

This threshold was established for exploratory analysis and does not represent an official CMS reporting standard.

## Key Analytical Findings

### New York Medicaid Enrollment

- August 2026 enrollment: 5,657,017.
- August 2026 year-over-year change: -3.85%.
- Historical enrollment peak in the analyzed New York records: 7,098,089 in June 2023.
- August 2026 reporting status: Preliminary.

### Eligibility Data Quality

| Quality Classification | Records |
|---|---:|
| No flag | 25,970 |
| High Concern | 3,850 |
| Not assessed | 1,176 |
| Unusable | 168 |

Additional findings:

- 530 suppressed eligibility records.
- 5,194 eligibility records with source quality flags.
- 44 missing historical enrollment reporting months.
- 51 retained preliminary enrollment reports.

Suppressed and quality-flagged records may overlap.

### Potential Enrollment Anomaly

Rhode Island reported zero Medicaid enrollment in December 2024 following a previous-month enrollment of 273,400.

The observation was flagged through SQL anomaly screening and retained pending source verification.

It has not been confirmed as a reporting error.

## Tableau Dashboards
[Download Tableau Workbook](tableau/medicaid_analytics.twb)

The workbook uses the CSV reporting datasets
available in the tableau/ directory.

### Medicaid Enrollment Analytics

The enrollment dashboard supports:

- Latest Medicaid enrollment reporting.
- Year-over-year enrollment growth.
- Historical monthly enrollment trends.
- Geographic filtering.
- Preliminary reporting status identification.

### Medicaid Eligibility and Data Quality

The eligibility dashboard supports:

- Total eligibility record reporting.
- Suppressed record monitoring.
- Quality-flagged record monitoring.
- Data quality distribution analysis.
- Enrollment analysis by eligibility group.
- Historical eligibility trends.

## Statistical Modeling

An exploratory multiple linear regression model was developed to estimate monthly New York Medicaid enrollment.

Predictor variables included:

- Previous month's enrollment.
- Enrollment from the same month in the previous year.

The model was trained using 86 historical observations and evaluated against 12 subsequent monthly observations.

A previous-month persistence baseline was used as a performance benchmark.

### Model Evaluation Results

| Model | MAE | RMSE |
|---|---:|---:|
| Linear Regression | 18,942.54 | 24,267.83 |
| Previous Month Baseline | 18,774.92 | 23,426.29 |

The previous-month baseline achieved lower prediction errors than linear regression during the evaluation period.

This finding demonstrates the importance of benchmarking statistical models rather than assuming that greater model complexity improves predictive performance.

The model is exploratory and is not intended for official Medicaid forecasting.

![Statistical Model Evaluation](analysis/model_evaluation.png)

## Data Quality and Validation

Validation checks included:

- Duplicate reporting key identification.
- Referential integrity checks.
- Negative enrollment count checks.
- Enrollment component reconciliation.
- Suppression indicator validation.
- Source-to-database record-count reconciliation.
- Database-to-reporting-export reconciliation.

These checks assess structural integrity and logical consistency rather than independently verifying every source observation.

## Functional and Acceptance-Style Testing

Twelve test cases were developed to evaluate dashboard functionality, reporting accuracy, and usability.

Initial testing results:

- 10 passed.
- 2 failed.
- Initial pass rate: 83.33%.

Identified issues involved monthly date granularity and preliminary reporting status visibility.

Corrective actions and retesting are documented in the testing directory.

Testing was performed as part of an independent project rather than formal organizational stakeholder acceptance testing.

## Technical Documentation

- [Business Requirements](documentation/business_requirements.md)
- [Data Dictionary](documentation/data_dictionary.md)
- [Data Quality Report](documentation/data_quality_report.md)
- [Statistical Model Evaluation](documentation/model_evaluation.md)
- [Acceptance Test Cases](testing/test_cases.md)
- [Issue Resolution Log](testing/issue_log.md)

## Repository Structure

- analysis/ — Statistical model results and visualizations
- data/ — Source and processed data directories
- python/ — Python ETL and analytical scripts
- sql/ — Database schema, validation, and analytical queries
- tableau/ — Tableau reporting datasets
- documentation/ — Business and technical documentation
- testing/ — Acceptance test cases and issue tracking
- requirements.txt — Python dependencies
- README.md — Project overview

## Limitations

- Analysis relies on publicly reported CMS data.
- Source data may contain revisions, missing observations, and unresolved reporting concerns.
- Suppressed values limit certain eligibility analyses.
- Statistical modeling is limited to New York and a small evaluation period.
- Testing was conducted by the project developer.
- The DataMart is an educational implementation rather than a production enterprise system.

## Future Improvements

- Automated data refresh processes.
- Expanded statistical analysis across geographic areas.
- Rolling-window time-series validation.
- Investigation of unresolved source-data anomalies.
- Additional reporting functionality.
- Independent representative-user acceptance testing.

## Learning Outcomes

This project provided practical experience in:

- Healthcare data analytics.
- ETL pipeline development.
- Relational database design.
- Dimensional modeling and data warehousing.
- SQL-based analytical reporting.
- Exploratory data mining.
- Data quality assessment.
- Tableau dashboard development.
- Statistical modeling and evaluation.
- Requirements documentation.
- Functional testing and issue resolution.

## Disclaimer

This is an independent educational and exploratory healthcare analytics project using publicly available data.

It is not affiliated with, commissioned by, or endorsed by CMS or the New York State Department of Health.

## Author

Matthew Cole

Bachelor of Science in Computer Science and Applied Mathematics — University at Albany

Incoming Master of Science in Data Science Student — CUNY School of Professional Studies

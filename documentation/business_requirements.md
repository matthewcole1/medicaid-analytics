# Medicaid DataMart — Business Requirements Document

## 1. Project Overview

**Project Name:** Medicaid Enrollment & Eligibility Analytics DataMart

**Project Developer:** Matthew Cole

**Project Type:** Independent Exploratory Healthcare Analytics Project

## 2. Business Objective

Develop a centralized analytical DataMart using publicly available CMS Medicaid and CHIP datasets to support enrollment analysis, eligibility reporting, data quality monitoring, and statistical exploration.

The project is intended to provide practical experience in healthcare analytics, dimensional modeling, data integration, reporting, and functional testing.

## 3. Project Scope

### In Scope

- Extraction and profiling of publicly available CMS datasets.
- Python-based data cleaning and transformation.
- Dimensional database modeling using MySQL.
- SQL-based data extraction and analytical reporting.
- Medicaid enrollment trend analysis.
- Eligibility group analysis.
- Data quality assessment and validation.
- Tableau dashboard development.
- Exploratory statistical modeling.
- Functional and acceptance-style testing.
- Technical documentation and issue tracking.

### Out of Scope

- Individual patient or beneficiary-level analysis.
- Protected health information.
- Medicaid claims processing.
- Production-level enterprise deployment.
- Official Medicaid enrollment forecasting.

## 4. Functional Requirements

| ID | Requirement |
|---|---|
| BR-01 | Process publicly available CMS enrollment and eligibility datasets. |
| BR-02 | Resolve superseded enrollment reporting versions. |
| BR-03 | Store processed data in a dimensional MySQL DataMart. |
| BR-04 | Display monthly Medicaid enrollment trends. |
| BR-05 | Calculate year-over-year enrollment changes. |
| BR-06 | Identify unusual monthly enrollment changes. |
| BR-07 | Display enrollment by eligibility group. |
| BR-08 | Identify suppressed and quality-flagged records. |
| BR-09 | Distinguish preliminary and final enrollment reports. |
| BR-10 | Allow geographic filtering of applicable visualizations. |
| BR-11 | Evaluate historical enrollment using an exploratory statistical model. |
| BR-12 | Reconcile dashboard reporting datasets against MySQL records. |

## 5. Data Quality Requirements

| ID | Requirement |
|---|---|
| DQ-01 | Maintain unique reporting keys within fact tables. |
| DQ-02 | Maintain referential integrity between fact and dimension tables. |
| DQ-03 | Preserve suppressed enrollment values as null rather than zero. |
| DQ-04 | Identify missing reporting periods. |
| DQ-05 | Identify invalid negative enrollment counts. |
| DQ-06 | Preserve source data quality indicators. |
| DQ-07 | Prevent double counting of superseded reporting versions. |
| DQ-08 | Reconcile record counts throughout the ETL pipeline. |
| DQ-09 | Document unresolved data quality concerns. |

## 6. Technical Requirements

- Python for data extraction, transformation, and statistical analysis.
- Pandas for structured data manipulation.
- NumPy for numerical calculations.
- MySQL for relational data storage.
- SQL for data extraction, validation, and analysis.
- Tableau for dashboard development.
- Scikit-learn for exploratory statistical modeling.
- Git and GitHub for version control and project documentation.

## 7. Acceptance Criteria

- Processed record counts reconcile with source data and documented exclusions.
- Fact and dimension tables maintain valid relational constraints.
- Dashboard KPIs match corresponding SQL query results.
- Enrollment trends are displayed at the monthly reporting level.
- Preliminary reporting status is clearly identified.
- Suppressed and quality-flagged records are accurately represented.
- Statistical model performance is evaluated against a baseline.
- Identified functional defects are documented and retested.

## 8. Assumptions and Limitations

- Analysis is limited to the available publicly reported CMS datasets.
- Preliminary enrollment reports may be revised.
- Suppressed values cannot be interpreted as zero enrollment.
- Missing reporting periods may limit historical comparisons.
- Statistical modeling is exploratory and is not intended for operational forecasting.
- Requirements are self-defined for educational purposes and do not represent official requirements established by CMS or the New York State Department of Health.

## 9. Deliverables

- Python ETL pipeline.
- Dimensional MySQL database schema.
- SQL analytical and validation queries.
- Tableau enrollment and eligibility dashboards.
- Statistical model and evaluation results.
- Data dictionary.
- Data quality report.
- Acceptance test cases.
- Issue resolution log.
- GitHub project repository.
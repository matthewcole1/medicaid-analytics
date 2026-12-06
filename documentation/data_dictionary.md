# Medicaid DataMart — Data Dictionary

## 1. Overview

**Project:** Medicaid Enrollment & Eligibility Analytics DataMart

**Developer:** Matthew Cole

**Database:** medicaid_datamart

**Database Management System:** MySQL

**Data Model:** Dimensional Model — Fact Constellation Schema

**Data Source:** Publicly available Centers for Medicare & Medicaid Services (CMS) datasets.

## 2. Database Table Inventory

| Table | Table Type | Record Count | Description |
|---|---|---:|---|
| dim_state | Dimension | 53 | Geographic identifiers and descriptions |
| dim_date | Dimension | 156 | Monthly reporting periods and calendar attributes |
| fact_enrollment | Fact | 5,712 | Monthly Medicaid and CHIP enrollment and reporting metrics |
| fact_eligibility | Fact | 31,164 | Enrollment by eligibility group and associated quality indicators |

Total fact records: 36,876.

Record counts reflect the current project dataset snapshot.

## 3. Dimension Tables

### dim_state

Stores standardized geographic information shared across the enrollment and eligibility fact tables.

**Grain:** One record per geographic area.

| Column | Data Type | Key | Description |
|---|---|---|---|
| state_code | CHAR(2) | PK | Unique geographic abbreviation |
| state_name | VARCHAR(100) | UNIQUE | Full geographic area name |
| geography_type | VARCHAR(30) | — | Geographic classification |

The geographic dimension accommodates the geographic areas represented across both source datasets, including Puerto Rico and the Virgin Islands.

### dim_date

Stores standardized calendar attributes used for chronological reporting and historical comparisons.

**Grain:** One record per calendar month.

| Column | Data Type | Key | Description |
|---|---|---|---|
| reporting_period | DATE | PK | Monthly reporting period |
| year | SMALLINT | — | Calendar year |
| month | TINYINT | — | Calendar month, 1–12 |
| quarter | TINYINT | — | Calendar quarter, 1–4 |

The date dimension preserves calendar continuity, allowing missing reporting periods to be identified.

## 4. Fact Tables

### fact_enrollment

Stores monthly Medicaid and CHIP enrollment observations and associated reporting metrics.

**Grain:** One selected reporting record per geographic area and reporting month.

**Composite Primary Key:** state_code, reporting_period.

**Foreign Keys:**

- state_code references dim_state.
- reporting_period references dim_date.

### Business Field Definitions

| Field or Metric | Description |
|---|---|
| State Code | Geographic identifier |
| Reporting Period | Month associated with the enrollment report |
| Medicaid Enrollment | Reported number of Medicaid beneficiaries |
| CHIP Enrollment | Reported number of CHIP beneficiaries |
| Total Enrollment | Reported combined Medicaid and CHIP enrollment |
| New Applications | Reported applications received during the reporting period |
| Eligibility Determinations | Reported eligibility determination activity |
| Report Type | Source reporting version |
| Final Report Indicator | Indicates whether the report is designated as final |
| Source Row | Reference to the originating source record |

Enrollment counts are stored as numerical values. Missing values must not automatically be interpreted as zero.

### fact_eligibility

Stores Medicaid enrollment observations categorized by eligibility group.

**Grain:** One record per geographic area, reporting month, and eligibility group.

**Composite Primary Key:** state_code, reporting_period, eligibility_group.

**Foreign Keys:**

- state_code references dim_state.
- reporting_period references dim_date.

### Business Field Definitions

| Field or Metric | Description |
|---|---|
| State Code | Geographic identifier |
| Reporting Period | Month associated with the eligibility observation |
| Eligibility Group | Category describing the basis of Medicaid eligibility |
| Enrollment Count | Reported enrollment for the eligibility group |
| Data Quality Flag | Source-provided assessment of data quality |
| Suppression Indicator | Identifies records containing suppressed enrollment values |
| Quality Review Indicator | Identifies records requiring additional quality assessment |
| Source Row | Reference to the originating source record |

## 5. Eligibility Group Definitions

| Eligibility Group | Description |
|---|---|
| Adult | Adult Medicaid eligibility category |
| Adult expansion group | Adults classified under Medicaid expansion eligibility |
| Aged | Beneficiaries classified under age-related eligibility |
| Children | Beneficiaries classified under child eligibility |
| COVID newly-eligible | Source-defined COVID-related eligibility category |
| Persons with disabilities | Beneficiaries classified under disability-related eligibility |
| Unknown | Records without a specified eligibility classification |

These are simplified reporting definitions, not official legal eligibility criteria.

## 6. Data Quality Classification

| Quality Status | Record Count | Interpretation |
|---|---:|---|
| No flag | 25,970 | No source quality flag reported |
| High Concern | 3,850 | Potential data quality concerns requiring review |
| Not assessed | 1,176 | Data quality has not been assessed |
| Unusable | 168 | Source identifies data as unusable |
| Total | 31,164 | Total eligibility records |

The absence of a quality flag does not guarantee accuracy.

## 7. Eligibility Analysis Status

| Analysis Status | Record Count |
|---|---:|
| Included in Default Analysis | 25,508 |
| Requires Review | 5,126 |
| Suppressed | 530 |
| Total | 31,164 |

Suppressed values and quality flags are separate concepts and may overlap.

Suppressed numerical values are represented as null while retaining the original record and suppression indicator.

## 8. Enrollment Reporting Status

| Reporting Status | Record Count | Description |
|---|---:|---|
| Final | 5,661 | Records designated as final |
| Preliminary | 51 | Records that may be revised |
| Total | 5,712 | Retained enrollment records |

Preliminary reports are retained when an appropriate final replacement is unavailable.

## 9. Analytical Metric Definitions

### Year-over-Year Enrollment Growth

Compares Medicaid enrollment against the same reporting month in the previous calendar year.

Formula:

(Current Enrollment - Previous Year Enrollment) / Previous Year Enrollment × 100

### Month-over-Month Enrollment Growth

Compares Medicaid enrollment against the immediately preceding calendar month.

Formula:

(Current Enrollment - Previous Month Enrollment) / Previous Month Enrollment × 100

### Potential Enrollment Anomaly

A monthly enrollment change with an absolute percentage change of at least 10%.

This threshold is an exploratory screening rule established for the project and is not an official CMS anomaly classification.

### Flagged Record Count

Number of eligibility records with a reported quality status other than No flag.

Current result: 5,194 records.

### Suppressed Record Count

Number of eligibility records identified as containing suppressed enrollment values.

Current result: 530 records.

### Latest Medicaid Enrollment

Reported Medicaid enrollment for the selected geography and latest applicable reporting month.

Current New York result: 5,657,017 for August 2026, designated as preliminary.

## 10. Statistical Model Variables

| Variable | Definition |
|---|---|
| lag_1 | Medicaid enrollment from the previous calendar month |
| lag_12 | Medicaid enrollment from the same month in the previous calendar year |
| actual_enrollment | Observed enrollment during the evaluation period |
| predicted_enrollment | Enrollment estimated by linear regression |
| baseline_prediction | Previous-month enrollment used as a prediction |
| prediction_error | Actual enrollment minus predicted enrollment |
| MAE | Mean absolute prediction error |
| RMSE | Root mean squared prediction error |

## 11. Database Relationships

The two fact tables share geographic and date dimensions.

Primary keys enforce record uniqueness. Foreign keys enforce valid geographic and calendar references.

The fact tables are maintained separately because they contain different levels of granularity.

Directly joining the fact tables without accounting for granularity may multiply enrollment observations and produce inaccurate totals.

## 12. Reporting and Interpretation Rules

- Enrollment represents a count for a specific reporting period.
- Monthly enrollment should not be summed across time and interpreted as unique beneficiaries.
- Missing and suppressed enrollment values must not be interpreted as zero.
- Preliminary reports may be revised.
- Superseded reporting versions must not be double counted.
- Eligibility records requiring quality review should be evaluated before inclusion in default reporting.
- Historical comparisons must use equivalent calendar periods.
- Potential anomalies require investigation before being classified as confirmed errors.

## 13. Maintenance

The data dictionary should be updated whenever database structures, reporting definitions, source datasets, validation rules, or analytical metrics change.

Physical column names, data types, nullability, and constraints should be reconciled against the MySQL schema metadata following structural changes.
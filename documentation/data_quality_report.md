# Medicaid DataMart — Data Quality Report

## 1. Overview

**Project:** Medicaid Enrollment & Eligibility Analytics DataMart

**Developer:** Matthew Cole

**Project Type:** Independent Exploratory Healthcare Analytics Project

**Data Sources:** Publicly available CMS Medicaid and CHIP enrollment and eligibility datasets.

## 2. Objective

Assess the completeness, consistency, validity, uniqueness, and structural integrity of Medicaid enrollment and eligibility data throughout the ETL pipeline, MySQL DataMart, and Tableau reporting process.

## 3. Source Data Profiling

| Dataset | Source Records | Retained Records | Removed Records |
|---|---:|---:|---:|
| Medicaid Enrollment | 11,322 | 5,712 | 5,610 |
| Medicaid Eligibility | 31,164 | 31,164 | 0 |
| Total | 42,486 | 36,876 | 5,610 |

Initial profiling examined dataset dimensions, missing values, duplicate records, reporting periods, numerical fields, geographic identifiers, and source quality indicators.

## 4. Data Quality Issues and Corrective Actions

### DQI-001 — Superseded Enrollment Reports

**Issue:** Multiple reporting versions existed for the same geographic area and reporting month.

**Affected Records:** 5,610 superseded records.

**Impact:** Retaining multiple reporting versions could result in duplicate observations and inaccurate enrollment totals.

**Corrective Action:** Implemented reporting-version prioritization to retain the preferred report for each geographic area and reporting period.

**Result:** Enrollment records were reduced from 11,322 to 5,712.

**Status:** Resolved.

### DQI-002 — Suppressed Eligibility Values

**Issue:** Certain enrollment values were represented using source suppression indicators rather than numerical counts.

**Affected Records:** 530.

**Impact:** Treating suppressed values as zero could produce misleading enrollment totals and analytical results.

**Corrective Action:** Converted suppressed numerical values to null while retaining the original records and suppression indicators.

**Status:** Handled through transformation and reporting rules.

### DQI-003 — Missing Reporting Periods

**Issue:** Enrollment data contained 44 missing calendar months between October 2013 and May 2017.

**Impact:** Missing reporting periods could affect historical trend analysis and comparisons between consecutive observations.

**Corrective Action:**
- Maintained a continuous monthly date dimension.
- Preserved missing reporting periods rather than imputing values.
- Focused primary enrollment trend analysis on June 2017 onward.
- Used exact calendar-date matching for historical comparisons.

**Status:** Documented and mitigated.

### DQI-004 — Geographic Coverage Differences

**Issue:** Puerto Rico and the Virgin Islands were initially unmatched during geographic mapping.

**Impact:** Unmatched geographic identifiers could prevent successful integration with the geographic dimension.

**Corrective Action:** Added standardized geographic identifiers for Puerto Rico and the Virgin Islands.

**Status:** Resolved.

### DQI-005 — Source Data Quality Flags

**Issue:** Eligibility records contained source-provided quality indicators requiring consideration before analytical use.

| Quality Classification | Records |
|---|---:|
| No flag | 25,970 |
| High Concern | 3,850 |
| Not assessed | 1,176 |
| Unusable | 168 |
| Total | 31,164 |

**Corrective Action:**
- Preserved source quality classifications.
- Implemented analytical status classifications.
- Excluded records requiring review or containing suppressed values from default eligibility analysis.

**Status:** Managed through reporting classifications.

### DQI-006 — Preliminary Enrollment Reports

**Issue:** The latest reporting period contained preliminary enrollment figures that may be revised.

**Affected Records:** 51.

**Corrective Action:** Retained preliminary records where final replacements were unavailable and incorporated reporting status into the Tableau enrollment KPI.

**Status:** Documented and disclosed.

### DQI-007 — Potential Rhode Island Enrollment Anomaly

**Issue:** Rhode Island reported Medicaid enrollment of zero in December 2024 following a previous-month enrollment of 273,400.

**Calculated Monthly Change:** -100%.

**Impact:** The observation could significantly distort enrollment trends and historical comparisons.

**Corrective Action:** Identified the observation through threshold-based SQL anomaly screening and retained the original reported value pending further investigation.

**Status:** Open — source verification required.

The observation has not been confirmed as a reporting error.

## 5. Eligibility Analysis Classification

| Analysis Status | Records |
|---|---:|
| Included in Default Analysis | 25,508 |
| Requires Review | 5,126 |
| Suppressed | 530 |
| Total | 31,164 |

These classifications support consistent analytical filtering while preserving the source records for further investigation.

## 6. Data Validation Results

| Validation Check | Result |
|---|---|
| Duplicate enrollment reporting keys | PASS |
| Duplicate eligibility reporting keys | PASS |
| Geographic and date referential integrity | PASS |
| Negative enrollment count checks | PASS |
| Comparable enrollment component reconciliation | PASS |
| Suppressed numerical value validation | PASS |
| Source-to-processed record-count reconciliation | PASS |
| Processed-to-MySQL record-count reconciliation | PASS |
| MySQL-to-Tableau export reconciliation | PASS |

These checks assess structural integrity and logical consistency. They do not independently establish the factual accuracy of every source observation.

## 7. Exploratory Anomaly Screening

A threshold-based SQL screening method was implemented to identify absolute month-over-month Medicaid enrollment changes of at least 10%.

| Geographic Area | Reporting Period | Monthly Change |
|---|---|---:|
| Rhode Island | December 2024 | -100.00% |
| Virginia | January 2019 | +20.41% |
| Idaho | January 2020 | +18.14% |
| Oklahoma | July 2021 | +16.32% |
| North Carolina | December 2023 | +15.52% |
| New Hampshire | April 2023 | -10.81% |
| Idaho | June 2023 | -10.37% |

Flagged observations require investigation before being classified as confirmed data errors.

The 10% threshold is an exploratory project rule and is not an official CMS reporting standard.

## 8. Dashboard Quality Assurance

Acceptance-style testing was conducted to verify Tableau dashboard functionality, reporting accuracy, and usability.

The initial testing phase identified two dashboard defects:

- Incorrect date granularity.
- Missing preliminary reporting status.

Corrective actions and retesting are documented in:

- testing/test_cases.md
- testing/issue_log.md

## 9. Ongoing Data Quality Recommendations

- Repeat validation checks after every source data refresh.
- Monitor preliminary reports for updated reporting versions.
- Investigate unusual enrollment changes using source documentation.
- Preserve missing and suppressed values.
- Review eligibility quality classifications before analytical use.
- Reconcile database and reporting dataset record counts.
- Maintain documentation of transformation rules and unresolved issues.
- Repeat dashboard functional testing following changes.

## 10. Limitations

- The project relies on publicly reported CMS data.
- Source data may contain inaccuracies, revisions, and incomplete reporting.
- Quality flags do not independently establish whether individual observations are accurate.
- Anomaly screening identifies unusual changes but does not establish their causes.
- Validation is limited to the rules and checks implemented within this independent project.

## 11. Conclusion

The data quality assessment identified several challenges involving superseded reporting versions, suppressed enrollment values, geographic inconsistencies, missing reporting periods, and source quality indicators.

The ETL pipeline, relational constraints, SQL validation queries, and reporting classifications were designed to address these challenges while preserving transparency and source-data traceability.

Remaining source-data concerns require further investigation and should not be considered resolved solely because the DataMart passed structural validation.
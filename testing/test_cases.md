# Medicaid DataMart — Acceptance Test Results

## 1. Testing Overview

**Project:** Medicaid Enrollment & Eligibility Analytics DataMart  
**Project Developer:** Matthew Cole  
**Environment:** MySQL, Python, Tableau Public  
**Testing Type:** Functional and Acceptance-Style Testing

### Objective

Verify that the Medicaid DataMart dashboards meet defined functional, analytical, data quality, and reporting requirements.

Testing was conducted as part of an independent exploratory healthcare analytics project.

## 2. Initial Acceptance Testing

### UAT-01 — Dashboard Accessibility
- Expected: Dashboard loads and visualizations are visible.
- Actual: Dashboard loaded successfully and visualizations were displayed.
- Status: PASS

### UAT-02 — Medicaid Enrollment KPI
- Expected: New York Medicaid enrollment of 5,657,017 for August 2026.
- Actual: KPI displayed 5,657,017.
- Status: PASS

### UAT-03 — Year-over-Year Growth KPI
- Expected: New York year-over-year enrollment change of -3.85%.
- Actual: KPI displayed -3.85%.
- Status: PASS

### UAT-04 — Monthly Enrollment Chart
- Expected: Enrollment displayed as chronological monthly observations.
- Actual: Chart did not initially satisfy the monthly reporting requirement.
- Status: FAIL
- Issue Reference: BUG-001

### UAT-05 — Reporting Status
- Expected: August 2026 enrollment identified as preliminary.
- Actual: Preliminary reporting status was not displayed.
- Status: FAIL
- Issue Reference: BUG-002

### UAT-06 — Eligibility Record Count
- Expected: 31,164 eligibility records.
- Actual: Dashboard displayed 31,164 records.
- Status: PASS

### UAT-07 — Suppressed Records
- Expected: 530 suppressed eligibility records.
- Actual: Dashboard displayed 530 suppressed records.
- Status: PASS

### UAT-08 — Flagged Records
- Expected: 5,194 flagged eligibility records.
- Actual: Dashboard displayed 5,194 flagged records.
- Status: PASS

### UAT-09 — Data Quality Distribution
- Expected: Quality category counts match MySQL validation results.
- Actual: Dashboard quality category counts matched the validation results.
- Status: PASS

### UAT-10 — State Filter Functionality
- Expected: Relevant visualizations and KPIs update when the selected state changes.
- Actual: Relevant dashboard components updated according to the selected state.
- Status: PASS

### UAT-11 — Eligibility Group Reporting
- Expected: Enrollment displayed using the selected state, reporting month, and data quality criteria.
- Actual: Eligibility visualization reflected the selected reporting criteria.
- Status: PASS

### UAT-12 — Dashboard Readability
- Expected: Chart labels, KPIs, and reporting periods are understandable.
- Actual: Dashboard visualizations and labels were readable.
- Status: PASS

## 3. Initial Testing Summary

| Metric | Result |
|---|---:|
| Total Test Cases | 12 |
| Passed | 10 |
| Failed | 2 |
| Initial Pass Rate | 83.33% |
| Defects Identified | 2 |

## 4. Defect Resolution and Retesting

### UAT-04 — Monthly Enrollment Chart

- Issue Reference: BUG-001
- Corrective Action: Configured Reporting Period as a continuous monthly date in Tableau.
- Expected Result: Individual monthly enrollment observations displayed chronologically.
- Actual Result: Monthly enrollment observations were displayed using a continuous date axis.
- Retest Status: PASS

### UAT-05 — Reporting Status

- Issue Reference: BUG-002
- Corrective Action: Added the aggregated Reporting Status field to the KPI text label.
- Expected Result: The latest enrollment KPI identifies August 2026 as preliminary.
- Actual Result: Preliminary reporting status was displayed alongside the enrollment KPI.
- Retest Status: PASS

## 5. Final Testing Summary

| Metric | Result |
|---|---:|
| Total Test Cases | 12 |
| Initial Tests Passed | 10 |
| Initial Tests Failed | 2 |
| Defects Identified | 2 |
| Defects Resolved | 2 |
| Final Tests Passed | 12 |
| Outstanding Defects | 0 |
| Final Pass Rate | 100% |

## 6. Testing Limitations

- Testing was performed by the project developer rather than independent business stakeholders.
- Validation was limited to the available CMS source datasets, MySQL DataMart, and Tableau dashboards.
- Successful functional testing does not guarantee the accuracy of all underlying CMS source values.
- Additional regression testing should be conducted following future data refreshes or changes to dashboard functionality.

## 7. Conclusion

Initial acceptance testing identified two dashboard issues involving date granularity and reporting status visibility. Both issues were documented, corrective actions were implemented, and the affected functionality was retested.

The testing process demonstrated the importance of translating functional requirements into measurable test cases, identifying and documenting defects, implementing corrective actions, and verifying reporting functionality.
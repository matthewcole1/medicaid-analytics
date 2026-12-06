# Medicaid DataMart — Issue Log

## Overview

This document tracks functional and reporting issues identified during acceptance-style testing of the Medicaid Enrollment and Eligibility Analytics DataMart.

**Project Developer:** Matthew Cole  

## Issue Summary

| Issue ID | Description | Severity | Status |
|---|---|---|---|
| BUG-001 | Incorrect date granularity | High | Resolved |
| BUG-002 | Missing preliminary reporting status | Medium | Resolved |

## BUG-001 — Incorrect Date Granularity

- **Related Test Case:** UAT-04
- **Affected Component:** Medicaid Enrollment Trend
- **Severity:** High
- **Expected Behavior:** Display individual monthly Medicaid enrollment observations chronologically.
- **Actual Behavior:** The visualization did not initially satisfy monthly reporting requirements.
- **Identified Cause:** Incorrect date granularity configuration in Tableau.
- **Business Impact:** Incorrect aggregation could misrepresent monthly enrollment trends and produce misleading interpretations.
- **Corrective Action:** Configured the Reporting Period field as a continuous monthly date.
- **Verification:** Reviewed the corrected visualization and verified monthly reporting granularity.
- **Retest Result:** PASS
- **Status:** Resolved

## BUG-002 — Missing Preliminary Reporting Status

- **Related Test Case:** UAT-05
- **Affected Component:** Latest Medicaid Enrollment KPI
- **Severity:** Medium
- **Expected Behavior:** Clearly identify August 2026 enrollment as preliminary.
- **Actual Behavior:** The KPI displayed enrollment without its reporting status.
- **Identified Cause:** Reporting Status was not correctly incorporated into the KPI text label.
- **Business Impact:** Users could incorrectly interpret preliminary enrollment figures as final.
- **Corrective Action:** Added the aggregated Reporting Status field to the Marks card and inserted the dynamic field into the KPI text label.
- **Verification:** Confirmed that the KPI displayed the preliminary reporting status.
- **Retest Result:** PASS
- **Status:** Resolved

## Resolution Summary

- Total dashboard defects identified: 2
- Resolved defects: 2
- Outstanding dashboard defects: 0

## Recommendations

- Repeat functional testing after each data refresh.
- Verify reporting dates and preliminary or final reporting status.
- Reconcile dashboard metrics against MySQL query results.
- Document newly discovered issues before implementing corrective actions.
- Conduct independent representative-user testing in future project iterations.
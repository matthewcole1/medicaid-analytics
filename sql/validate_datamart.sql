
USE medicaid_datamart;

-- TEST 1: Duplicate enrollment keys
SELECT
    state_code,
    reporting_period,
    COUNT(*) AS duplicate_count
FROM fact_enrollment
GROUP BY state_code, reporting_period
HAVING COUNT(*) > 1;

-- TEST 2: Duplicate eligibility keys
SELECT
    state_code,
    reporting_period,
    eligibility_group,
    COUNT(*) AS duplicate_count
FROM fact_eligibility
GROUP BY
    state_code,
    reporting_period,
    eligibility_group
HAVING COUNT(*) > 1;

-- TEST 3: Negative enrollment values
SELECT *
FROM fact_enrollment
WHERE medicaid_enrollment < 0
   OR chip_enrollment < 0
   OR total_enrollment < 0;

-- TEST 4: Enrollment total discrepancies
SELECT
    state_code,
    reporting_period,
    medicaid_enrollment,
    chip_enrollment,
    total_enrollment,
    total_enrollment -
        (medicaid_enrollment + chip_enrollment)
        AS discrepancy
FROM fact_enrollment
WHERE total_enrollment <>
      medicaid_enrollment + chip_enrollment;

-- TEST 5: Suppressed values incorrectly populated
SELECT *
FROM fact_eligibility
WHERE is_suppressed = TRUE
AND enrollment_count IS NOT NULL;

-- TEST 6: Data quality flag distribution
SELECT
    COALESCE(data_quality_flag, 'No flag')
        AS quality_status,
    COUNT(*) AS record_count
FROM fact_eligibility
GROUP BY quality_status
ORDER BY record_count DESC;

-- TEST 7: Eligibility group categories
SELECT
    eligibility_group,
    COUNT(*) AS record_count
FROM fact_eligibility
GROUP BY eligibility_group;

-- TEST 8: Selected reporting versions
SELECT
    report_type,
    final_report,
    COUNT(*) AS record_count
FROM fact_enrollment
GROUP BY report_type, final_report;

-- TEST 9: Missing reporting months
SELECT d.reporting_period
FROM dim_date d
LEFT JOIN fact_enrollment e
    ON d.reporting_period = e.reporting_period
WHERE e.reporting_period IS NULL
ORDER BY d.reporting_period;

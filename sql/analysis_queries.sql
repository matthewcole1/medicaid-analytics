-- New York Medicaid enrollment over time
USE medicaid_datamart;

SELECT
    reporting_period,
    medicaid_enrollment,
    chip_enrollment,
    total_enrollment
FROM fact_enrollment
WHERE state_code = 'NY'
ORDER BY reporting_period;

-- Identify missing reporting months
SELECT
    d.reporting_period
FROM dim_date d
LEFT JOIN fact_enrollment e
    ON d.reporting_period = e.reporting_period
WHERE e.reporting_period IS NULL
ORDER BY d.reporting_period;

-- Investigate eligibility data quality

SELECT
    COALESCE(data_quality_flag, 'No flag') AS quality_status,
    COUNT(*) AS record_count
FROM fact_eligibility
GROUP BY quality_status
ORDER BY record_count DESC;

-- Identify preliminary reports still in the DataMart

SELECT
    reporting_period,
    report_type,
    final_report,
    COUNT(*) AS record_count
FROM fact_enrollment
GROUP BY
    reporting_period,
    report_type,
    final_report
HAVING final_report = 'N'
ORDER BY reporting_period;

-- New York enrollment by eligibility group

SELECT
    reporting_period,
    eligibility_group,
    enrollment_count,
    data_quality_flag
FROM fact_eligibility
WHERE state_code = 'NY'
    AND is_suppressed = FALSE
    AND data_quality_flag IS NULL
ORDER BY
    reporting_period,
    eligibility_group;

-- New York's latest reported Medicaid enrollment

USE medicaid_datamart;

SELECT
    reporting_period,
    medicaid_enrollment,
    chip_enrollment,
    total_enrollment
FROM fact_enrollment
WHERE state_code = 'NY'
AND medicaid_enrollment IS NOT NULL
ORDER BY reporting_period DESC
LIMIT 1;

-- Year-over-year Medicaid enrollment growth

SELECT
    current_data.state_code,
    current_data.reporting_period,
    current_data.medicaid_enrollment,
    previous_data.medicaid_enrollment
        AS previous_year_enrollment,

    ROUND(
        100.0 *
        (current_data.medicaid_enrollment -
         previous_data.medicaid_enrollment)
        / NULLIF(previous_data.medicaid_enrollment, 0),
        2
    ) AS yoy_growth_pct

FROM fact_enrollment current_data

JOIN fact_enrollment previous_data
    ON current_data.state_code = previous_data.state_code

    AND previous_data.reporting_period =
        DATE_SUB(
            current_data.reporting_period,
            INTERVAL 1 YEAR
        )

WHERE current_data.state_code = 'NY'

ORDER BY current_data.reporting_period;

-- Rank states by Medicaid enrollment

WITH latest_month AS (
    SELECT MAX(reporting_period) AS period
    FROM fact_enrollment
    WHERE medicaid_enrollment IS NOT NULL
)

SELECT
    s.state_name,
    e.reporting_period,
    e.medicaid_enrollment,

    RANK() OVER (
        ORDER BY e.medicaid_enrollment DESC
    ) AS enrollment_rank

FROM fact_enrollment e

JOIN dim_state s
    ON e.state_code = s.state_code

JOIN latest_month l
    ON e.reporting_period = l.period

WHERE e.medicaid_enrollment IS NOT NULL

ORDER BY enrollment_rank;
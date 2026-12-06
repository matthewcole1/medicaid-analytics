-- Year-over-year enrollment changes

USE medicaid_datamart;

SELECT
    s.state_name,
    e.reporting_period,
    e.medicaid_enrollment,
    p.medicaid_enrollment AS previous_year_enrollment,

    ROUND(
        100.0 * (
            e.medicaid_enrollment -
            p.medicaid_enrollment
        ) / NULLIF(p.medicaid_enrollment, 0),
        2
    ) AS yoy_growth_pct

FROM fact_enrollment e

JOIN dim_state s
    ON e.state_code = s.state_code

JOIN fact_enrollment p
    ON e.state_code = p.state_code
    AND p.reporting_period =
        DATE_SUB(e.reporting_period, INTERVAL 1 YEAR)

WHERE e.state_code = 'NY'
    AND e.medicaid_enrollment IS NOT NULL
    AND p.medicaid_enrollment IS NOT NULL

ORDER BY e.reporting_period;

-- Identify unusual monthly enrollment changes

WITH monthly_changes AS (
    SELECT
        e.state_code,
        e.reporting_period,
        e.medicaid_enrollment,
        p.medicaid_enrollment AS previous_enrollment,

        ROUND(
            100.0 * (
                e.medicaid_enrollment -
                p.medicaid_enrollment
            ) / NULLIF(p.medicaid_enrollment, 0),
            2
        ) AS monthly_change_pct

    FROM fact_enrollment e

    JOIN fact_enrollment p
        ON e.state_code = p.state_code
        AND p.reporting_period =
            DATE_SUB(e.reporting_period, INTERVAL 1 MONTH)
)

SELECT
    s.state_name,
    m.reporting_period,
    m.medicaid_enrollment,
    m.previous_enrollment,
    m.monthly_change_pct

FROM monthly_changes m

JOIN dim_state s
    ON m.state_code = s.state_code

WHERE ABS(m.monthly_change_pct) >= 10

ORDER BY ABS(m.monthly_change_pct) DESC;

-- Investigate preliminary reports

SELECT
    reporting_period,
    report_type,
    final_report,
    COUNT(*) AS record_count
FROM fact_enrollment
WHERE final_report = 'N'
GROUP BY
    reporting_period,
    report_type,
    final_report;
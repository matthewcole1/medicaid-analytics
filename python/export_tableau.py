
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from getpass import getpass

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "tableau"

OUTPUT_DIR.mkdir(exist_ok=True)

# Connect to MySQL

password = getpass("Enter MySQL password: ")

engine = create_engine(
    URL.create(
        drivername="mysql+pymysql",
        username="root",
        password=password,
        host="127.0.0.1",
        port=3306,
        database="medicaid_datamart"
    )
)

# Enrollment reporting dataset

enrollment_query = """
SELECT
    e.*,
    s.state_name,
    s.geography_type,
    d.year,
    d.month,
    d.quarter,

    p.medicaid_enrollment AS previous_year_enrollment,

    ROUND(
        100.0 * (
            e.medicaid_enrollment -
            p.medicaid_enrollment
        ) / NULLIF(p.medicaid_enrollment, 0),
        2
    ) AS yoy_growth_pct,

    m.medicaid_enrollment AS previous_month_enrollment,

    ROUND(
        100.0 * (
            e.medicaid_enrollment -
            m.medicaid_enrollment
        ) / NULLIF(m.medicaid_enrollment, 0),
        2
    ) AS monthly_change_pct,

    CASE
        WHEN e.final_report = 'Y' THEN 'Final'
        ELSE 'Preliminary'
    END AS reporting_status

FROM fact_enrollment e

JOIN dim_state s
    ON e.state_code = s.state_code

JOIN dim_date d
    ON e.reporting_period = d.reporting_period

LEFT JOIN fact_enrollment p
    ON e.state_code = p.state_code
    AND p.reporting_period =
        DATE_SUB(e.reporting_period, INTERVAL 1 YEAR)

LEFT JOIN fact_enrollment m
    ON e.state_code = m.state_code
    AND m.reporting_period =
        DATE_SUB(e.reporting_period, INTERVAL 1 MONTH)

ORDER BY e.state_code, e.reporting_period
"""

# Eligibility reporting dataset

eligibility_query = """
SELECT
    e.*,
    s.state_name,
    s.geography_type,
    d.year,
    d.month,
    d.quarter,

    COALESCE(e.data_quality_flag, 'No flag')
        AS quality_status,

    CASE
        WHEN e.is_suppressed = TRUE
            THEN 'Suppressed'
        WHEN e.data_quality_flag IS NOT NULL
            THEN 'Requires Review'
        WHEN e.enrollment_count IS NULL
            THEN 'Missing'
        ELSE 'Included in Default Analysis'
    END AS analysis_status

FROM fact_eligibility e

JOIN dim_state s
    ON e.state_code = s.state_code

JOIN dim_date d
    ON e.reporting_period = d.reporting_period

ORDER BY
    e.state_code,
    e.reporting_period,
    e.eligibility_group
"""

with engine.connect() as connection:

    enrollment = pd.read_sql_query(
        text(enrollment_query),
        connection
    )

    eligibility = pd.read_sql_query(
        text(eligibility_query),
        connection
    )

    # Reconcile export counts with database counts

    enrollment_count = connection.execute(
        text("SELECT COUNT(*) FROM fact_enrollment")
    ).scalar_one()

    eligibility_count = connection.execute(
        text("SELECT COUNT(*) FROM fact_eligibility")
    ).scalar_one()

    assert len(enrollment) == enrollment_count
    assert len(eligibility) == eligibility_count

# Validate unique reporting keys

assert not enrollment.duplicated([
    "state_code",
    "reporting_period"
]).any()

assert not eligibility.duplicated([
    "state_code",
    "reporting_period",
    "eligibility_group"
]).any()

# Export datasets

enrollment.to_csv(
    OUTPUT_DIR / "tableau_enrollment.csv",
    index=False
)

eligibility.to_csv(
    OUTPUT_DIR / "tableau_eligibility.csv",
    index=False
)

print("\n===== TABLEAU EXPORT SUMMARY =====")

print(f"Enrollment records: {len(enrollment):,}")
print(f"Eligibility records: {len(eligibility):,}")

print("\nEligibility analysis status:")
print(eligibility["analysis_status"].value_counts())

print("\nEnrollment reporting status:")
print(enrollment["reporting_status"].value_counts())

print("\nExport validation passed.")
print(f"Files saved to: {OUTPUT_DIR}")

engine.dispose()

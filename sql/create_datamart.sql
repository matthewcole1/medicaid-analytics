
CREATE DATABASE IF NOT EXISTS medicaid_datamart;

USE medicaid_datamart;

-- Geographic dimension

CREATE TABLE IF NOT EXISTS dim_state (
    state_code CHAR(2) PRIMARY KEY,
    state_name VARCHAR(100) NOT NULL UNIQUE,
    geography_type VARCHAR(30) NOT NULL
);

-- Reporting date dimension

CREATE TABLE IF NOT EXISTS dim_date (
    reporting_period DATE PRIMARY KEY,
    year SMALLINT NOT NULL,
    month TINYINT NOT NULL,
    quarter TINYINT NOT NULL
);

-- Monthly enrollment fact table

CREATE TABLE IF NOT EXISTS fact_enrollment (
    state_code CHAR(2) NOT NULL,
    reporting_period DATE NOT NULL,

    medicaid_expansion VARCHAR(20),
    report_type CHAR(1),
    final_report CHAR(1),

    new_applications BIGINT,
    total_determinations BIGINT,
    medicaid_determinations BIGINT,
    chip_determinations BIGINT,

    child_enrollment BIGINT,
    total_enrollment BIGINT,
    medicaid_enrollment BIGINT,
    chip_enrollment BIGINT,
    adult_enrollment BIGINT,

    processed_under_24_hours BIGINT,
    processed_1_to_7_days BIGINT,
    processed_8_to_30_days BIGINT,
    processed_31_to_45_days BIGINT,
    processed_over_45_days BIGINT,

    source_row INT NOT NULL,

    PRIMARY KEY (state_code, reporting_period),

    FOREIGN KEY (state_code)
        REFERENCES dim_state(state_code),

    FOREIGN KEY (reporting_period)
        REFERENCES dim_date(reporting_period)
);

-- Monthly eligibility fact table

CREATE TABLE IF NOT EXISTS fact_eligibility (
    state_code CHAR(2) NOT NULL,
    reporting_period DATE NOT NULL,
    eligibility_group VARCHAR(100) NOT NULL,

    enrollment_count BIGINT,
    data_quality_flag VARCHAR(50),
    is_suppressed BOOLEAN NOT NULL,
    requires_quality_review BOOLEAN NOT NULL,
    source_row INT NOT NULL,

    PRIMARY KEY (
        state_code,
        reporting_period,
        eligibility_group
    ),

    FOREIGN KEY (state_code)
        REFERENCES dim_state(state_code),

    FOREIGN KEY (reporting_period)
        REFERENCES dim_date(reporting_period)
);

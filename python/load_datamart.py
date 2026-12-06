
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from getpass import getpass

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data/processed"

# Load cleaned datasets

enrollment = pd.read_csv(
    DATA_DIR / "clean_enrollment.csv",
    dtype=str
)

eligibility = pd.read_csv(
    DATA_DIR / "clean_eligibility.csv",
    dtype=str
)

# Resolve missing geographic codes

territory_codes = {
    "Puerto Rico": "PR",
    "Virgin Islands": "VI"
}

eligibility["state_code"] = (
    eligibility["state_code"].fillna(
        eligibility["state_name"].map(territory_codes)
    )
)

assert eligibility["state_code"].notna().all(), \
    "Unresolved geographic codes"

# BUILD STATE DIMENSION

dim_state = pd.concat([
    enrollment[["state_code", "state_name"]],
    eligibility[["state_code", "state_name"]]
]).drop_duplicates()

assert dim_state["state_code"].is_unique
assert dim_state["state_name"].is_unique

dim_state["geography_type"] = "State"

dim_state.loc[
    dim_state["state_code"] == "DC",
    "geography_type"
] = "Federal District"

dim_state.loc[
    dim_state["state_code"].isin(["PR", "VI"]),
    "geography_type"
] = "Territory"


# BUILD DATE DIMENSION

dates = pd.to_datetime(pd.concat([
    enrollment["reporting_period"],
    eligibility["reporting_period"]
]))

dim_date = pd.DataFrame({
    "reporting_period": pd.date_range(
        start=dates.min(),
        end=dates.max(),
        freq="MS"
    )
})

dim_date["year"] = dim_date["reporting_period"].dt.year
dim_date["month"] = dim_date["reporting_period"].dt.month
dim_date["quarter"] = dim_date["reporting_period"].dt.quarter

dim_date["reporting_period"] = (
    dim_date["reporting_period"].dt.date
)

# BUILD ENROLLMENT FACT TABLE

numeric_columns = [
    "new_applications",
    "total_determinations",
    "medicaid_determinations",
    "chip_determinations",
    "child_enrollment",
    "total_enrollment",
    "medicaid_enrollment",
    "chip_enrollment",
    "adult_enrollment",
    "processed_under_24_hours",
    "processed_1_to_7_days",
    "processed_8_to_30_days",
    "processed_31_to_45_days",
    "processed_over_45_days"
]

enrollment_columns = [
    "state_code",
    "reporting_period",
    "medicaid_expansion",
    "report_type",
    "final_report",
    *numeric_columns,
    "source_row"
]

fact_enrollment = enrollment[
    enrollment_columns
].copy()

for col in numeric_columns + ["source_row"]:
    fact_enrollment[col] = pd.to_numeric(
        fact_enrollment[col],
        errors="raise"
    ).astype("Int64")

fact_enrollment["reporting_period"] = (
    pd.to_datetime(
        fact_enrollment["reporting_period"]
    ).dt.date
)

# BUILD ELIGIBILITY FACT TABLE

fact_eligibility = eligibility[[
    "state_code",
    "reporting_period",
    "eligibility_group",
    "enrollment_count",
    "data_quality_flag",
    "is_suppressed",
    "requires_quality_review",
    "source_row"
]].copy()

fact_eligibility["reporting_period"] = (
    pd.to_datetime(
        fact_eligibility["reporting_period"]
    ).dt.date
)

for col in ["enrollment_count", "source_row"]:
    fact_eligibility[col] = pd.to_numeric(
        fact_eligibility[col],
        errors="raise"
    ).astype("Int64")

for col in [
    "is_suppressed",
    "requires_quality_review"
]:
    fact_eligibility[col] = (
        fact_eligibility[col]
        .str.lower()
        .map({"true": True, "false": False})
    )

    assert fact_eligibility[col].notna().all()

# CONNECT TO MYSQL

password = getpass("Enter MySQL password: ")

connection_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password=password,
    host="127.0.0.1",
    port=3306,
    database="medicaid_datamart"
)

engine = create_engine(connection_url)

# LOAD AND VALIDATE TABLES

tables = {
    "dim_state": dim_state,
    "dim_date": dim_date,
    "fact_enrollment": fact_enrollment,
    "fact_eligibility": fact_eligibility
}

with engine.begin() as connection:

    # Prevent accidental duplicate loads
    for table in tables:
        count = connection.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        ).scalar()

        if count != 0:
            raise RuntimeError(
                f"{table} already contains data."
            )

    # Load dimensions before fact tables
    for table, dataframe in tables.items():

        dataframe.to_sql(
            name=table,
            con=connection,
            if_exists="append",
            index=False,
            chunksize=1000
        )

        actual_count = connection.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        ).scalar()

        assert actual_count == len(dataframe), \
            f"Record count mismatch: {table}"

        print(f"{table}: {actual_count:,} records loaded")

print("\nDataMart loaded and validated successfully.")

engine.dispose()

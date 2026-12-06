
import pandas as pd
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = BASE_DIR / "data/raw"
PROCESSED_DIR = BASE_DIR / "data/processed"
DOC_DIR = BASE_DIR / "documentation"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
DOC_DIR.mkdir(parents=True, exist_ok=True)

issues = []
report = []

# 1. LOAD SOURCE DATA

enrollment = pd.read_csv(
    RAW_DIR / "medicaid_enrollment.csv",
    dtype=str
)

eligibility = pd.read_csv(
    RAW_DIR / "medicaid_eligibility.csv",
    dtype=str
)

# Normalize whitespace in column names
enrollment.columns = enrollment.columns.str.strip()
eligibility.columns = eligibility.columns.str.strip()

enrollment["source_row"] = enrollment.index + 2
eligibility["source_row"] = eligibility.index + 2

report.append(f"Raw enrollment records: {len(enrollment):,}")
report.append(f"Raw eligibility records: {len(eligibility):,}")

# 2. RENAME ENROLLMENT COLUMNS

column_map = {
    "State Abbreviation": "state_code",
    "State Name": "state_name",
    "Reporting Period": "reporting_period",
    "State Expanded Medicaid": "medicaid_expansion",
    "Preliminary or Updated": "report_type",
    "Final Report": "final_report",
    "New Applications Submitted to Medicaid and CHIP Agencies":
        "new_applications",
    "Total Medicaid and CHIP Determinations":
        "total_determinations",
    "Individuals Determined Eligible for Medicaid at Application":
        "medicaid_determinations",
    "Individuals Determined Eligible for CHIP at Application":
        "chip_determinations",
    "Medicaid and CHIP Child Enrollment":
        "child_enrollment",
    "Total Medicaid and CHIP Enrollment":
        "total_enrollment",
    "Total Medicaid Enrollment":
        "medicaid_enrollment",
    "Total CHIP Enrollment":
        "chip_enrollment",
    "Total Adult Medicaid Enrollment":
        "adult_enrollment",
    "Total Medicaid and CHIP Determinations Processed in Less than 24 Hours":
        "processed_under_24_hours",
    "Total Medicaid and CHIP Determinations Processed Between 24 Hours and 7 Days":
        "processed_1_to_7_days",
    "Total Medicaid and CHIP Determinations Processed Between 8 Days and 30 Days":
        "processed_8_to_30_days",
    "Total Medicaid and CHIP Determinations Processed between 31 days and 45 days":
        "processed_31_to_45_days",
    "Total Medicaid and CHIP Determinations Processed in More than 45 Days":
        "processed_over_45_days"
}

# Match headers even if spacing differs
def normalize_header(value):
    return re.sub(r"[^a-z0-9]", "", value.lower())

lookup = {
    normalize_header(k): v
    for k, v in column_map.items()
}

enrollment = enrollment.rename(
    columns={
        col: lookup[normalize_header(col)]
        for col in enrollment.columns
        if normalize_header(col) in lookup
    }
)

required = list(column_map.values())
missing_columns = set(required) - set(enrollment.columns)

if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")

# 3. STANDARDIZE TEXT AND DATES

enrollment["state_name"] = (
    enrollment["state_name"].str.strip().str.title()
)

enrollment["state_code"] = (
    enrollment["state_code"].str.strip().str.upper()
)

for col in ["report_type", "final_report", "medicaid_expansion"]:
    enrollment[col] = enrollment[col].str.strip().str.upper()

def clean_month(series):
    values = series.str.strip()

    dates = pd.to_datetime(
        values,
        format="%Y%m",
        errors="coerce"
    )

    # Support ISO dates if present
    fallback = pd.to_datetime(
        values,
        format="%Y-%m-%d",
        errors="coerce"
    )

    return dates.fillna(fallback).dt.to_period("M").dt.to_timestamp()

enrollment["reporting_period"] = clean_month(
    enrollment["reporting_period"]
)

if enrollment["reporting_period"].isna().any():
    raise ValueError("Invalid enrollment reporting dates detected.")

# 4. RESOLVE REPORTING VERSIONS

print("\nReport type distribution:")
print(enrollment["report_type"].value_counts())

print("\nFinal report distribution:")
print(enrollment["final_report"].value_counts())

if not enrollment["report_type"].isin(["P", "U"]).all():
    raise ValueError("Unexpected report type.")

if not enrollment["final_report"].isin(["Y", "N"]).all():
    raise ValueError("Unexpected final report flag.")

# Prefer final reports, then updated reports
enrollment["priority"] = (
    enrollment["final_report"].eq("Y").astype(int) * 2
    + enrollment["report_type"].eq("U").astype(int)
)

keys = ["state_code", "reporting_period"]

highest_priority = enrollment.groupby(keys)["priority"].transform("max")

selected = enrollment[
    enrollment["priority"] == highest_priority
].copy()

# Do not silently discard conflicting records
conflicts = selected[selected.duplicated(keys, keep=False)]

if not conflicts.empty:
    conflicts.to_csv(
        PROCESSED_DIR / "enrollment_conflicts.csv",
        index=False
    )

    raise ValueError(
        "Conflicting reports found. Review enrollment_conflicts.csv."
    )

removed = len(enrollment) - len(selected)

enrollment = selected.drop(columns="priority")

report.append(f"Superseded enrollment reports removed: {removed:,}")

# 5. CLEAN NUMERICAL VALUES

def clean_count(df, column, dataset):
    raw = df[column].astype("string").str.strip()

    suppressed = raw.str.upper().eq("DS").fillna(False)

    numeric = pd.to_numeric(
        raw.str.replace(",", "", regex=False),
        errors="coerce"
    )

    negative = numeric.lt(0).fillna(False)

    fractional = (
        numeric.notna() & numeric.mod(1).ne(0)
    ).fillna(False)

    invalid = (
        raw.notna()
        & raw.ne("")
        & ~suppressed
        & numeric.isna()
    ).fillna(False)

    for label, mask in [
        ("Suppressed", suppressed),
        ("Invalid number", invalid),
        ("Negative count", negative),
        ("Non-integer count", fractional)
    ]:
        for idx in df.index[mask]:
            issues.append({
                "dataset": dataset,
                "source_row": df.loc[idx, "source_row"],
                "column": column,
                "original_value": raw.loc[idx],
                "issue": label
            })

    df[column] = numeric.mask(
        suppressed | invalid | negative | fractional
    ).astype("Int64")

    report.append(
        f"{dataset}.{column}: "
        f"{df[column].isna().sum():,} null values"
    )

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

for column in numeric_columns:
    clean_count(enrollment, column, "enrollment")

# 6. CLEAN ELIGIBILITY DATA

eligibility = eligibility.rename(columns={
    "State": "state_name",
    "Month": "reporting_period",
    "majoreligibility group": "eligibility_group",
    "CountEnrolled": "enrollment_count",
    "dunusable": "data_quality_flag"
})

eligibility["state_name"] = (
    eligibility["state_name"].str.strip().str.title()
)

eligibility["eligibility_group"] = (
    eligibility["eligibility_group"].str.strip()
)

eligibility["reporting_period"] = clean_month(
    eligibility["reporting_period"]
)

if eligibility["reporting_period"].isna().any():
    raise ValueError("Invalid eligibility reporting dates detected.")

eligibility["is_suppressed"] = (
    eligibility["enrollment_count"]
    .str.strip()
    .str.upper()
    .eq("DS")
    .fillna(False)
)

clean_count(
    eligibility,
    "enrollment_count",
    "eligibility"
)

# Preserve original quality flags
eligibility["data_quality_flag"] = (
    eligibility["data_quality_flag"].str.strip()
)

print("\nEligibility data quality flag values:")
print(
    eligibility["data_quality_flag"]
    .value_counts(dropna=False)
)

# Conservatively mark nonblank flags for review
eligibility["requires_quality_review"] = (
    eligibility["data_quality_flag"]
    .fillna("")
    .ne("")
)

eligibility_keys = [
    "state_name",
    "reporting_period",
    "eligibility_group"
]

if eligibility.duplicated(eligibility_keys).any():
    raise ValueError("Duplicate eligibility reporting keys detected.")

# 7. CHECK GEOGRAPHIC COVERAGE

state_lookup = (
    enrollment[["state_name", "state_code"]]
    .drop_duplicates()
)

if state_lookup["state_name"].duplicated().any():
    raise ValueError("Conflicting state mappings detected.")

eligibility = eligibility.merge(
    state_lookup,
    on="state_name",
    how="left",
    validate="many_to_one"
)

unmatched = eligibility.loc[
    eligibility["state_code"].isna(),
    "state_name"
].unique()

print("\nUnmatched geographic areas:")
print(unmatched)

# Preserve unmatched areas for later review
report.append(f"Unmatched geographic areas: {list(unmatched)}")

# 8. EXPORT PROCESSED DATA

enrollment_columns = required + ["source_row"]

# Retain source footnotes for interpretation
footnote_columns = [
    col for col in enrollment.columns
    if "footnotes" in col.lower()
]

enrollment[
    enrollment_columns + footnote_columns
].to_csv(
    PROCESSED_DIR / "clean_enrollment.csv",
    index=False
)

eligibility.to_csv(
    PROCESSED_DIR / "clean_eligibility.csv",
    index=False
)

pd.DataFrame(
    issues,
    columns=[
        "dataset",
        "source_row",
        "column",
        "original_value",
        "issue"
    ]
).to_csv(
    PROCESSED_DIR / "data_quality_issues.csv",
    index=False
)

# 9. GENERATE DATA QUALITY REPORT

report.extend([
    f"Clean enrollment records: {len(enrollment):,}",
    f"Clean eligibility records: {len(eligibility):,}",
    f"Suppressed eligibility values: {eligibility['is_suppressed'].sum():,}",
    f"Eligibility records requiring review: {eligibility['requires_quality_review'].sum():,}",
    f"Logged numerical issues: {len(issues):,}",
    f"Duplicate enrollment keys: {enrollment.duplicated(keys).sum()}",
    f"Duplicate eligibility keys: {eligibility.duplicated(eligibility_keys).sum()}",
    f"Enrollment date range: {enrollment['reporting_period'].min()} to {enrollment['reporting_period'].max()}",
    f"Eligibility date range: {eligibility['reporting_period'].min()} to {eligibility['reporting_period'].max()}"
])

report_text = (
    "# Medicaid Data Quality Report\n\n"
    + "\n".join(f"- {line}" for line in report)
)

(DOC_DIR / "data_quality_report.md").write_text(
    report_text,
    encoding="utf-8"
)

print("\n========== CLEANING SUMMARY ==========")

for line in report:
    print(line)

print("\nData cleaning completed successfully.")
print("Processed files saved to:", PROCESSED_DIR)

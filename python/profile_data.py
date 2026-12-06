
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

files = [
    "medicaid_enrollment.csv",
    "medicaid_eligibility.csv"
]

for filename in files:
    df = pd.read_csv(
        BASE_DIR / "data/raw" / filename,
        dtype=str
    )

    print(f"\n--- {filename} ---")
    print(f"Total records: {len(df):,}")
    print(f"Total columns: {len(df.columns)}")
    print(f"Duplicate rows: {df.duplicated().sum()}")

    profile = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": df.isna().sum().values,
        "Missing Percentage": (
            df.isna().mean() * 100
        ).round(2).values,
        "Unique Values": df.nunique().values
    })

    print(profile.to_string(index=False))

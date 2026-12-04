
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

# Load Medicaid datasets
enrollment = pd.read_csv(
    BASE_DIR / "data/raw/medicaid_enrollment.csv",
    dtype=str
)

eligibility = pd.read_csv(
    BASE_DIR / "data/raw/medicaid_eligibility.csv",
    dtype=str
)

# Inspect each dataset
def inspect_data(df, name):
    print(f"\n{'=' * 50}")
    print(name)
    print(f"{'=' * 50}")

    print("\nDataset dimensions:")
    print(df.shape)

    print("\nColumn names:")
    for column in df.columns:
        print(column)

    print("\nFirst five rows:")
    print(df.head().to_string())

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:")
    print(df.duplicated().sum())


inspect_data(enrollment, "MEDICAID ENROLLMENT")
inspect_data(eligibility, "MEDICAID ELIGIBILITY")

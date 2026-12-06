
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.linear_model import LinearRegression

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "analysis"

OUTPUT_DIR.mkdir(exist_ok=True)

# 1. EXTRACT DATA

df = pd.read_csv(
    BASE_DIR / "tableau/tableau_enrollment.csv",
    parse_dates=["reporting_period"]
)

# Select New York and final reports only

ny = df[
    (df["state_code"] == "NY")
    & (df["reporting_status"] == "Final")
    & (df["reporting_period"] >= "2017-06-01")
].copy()

ny["medicaid_enrollment"] = pd.to_numeric(
    ny["medicaid_enrollment"],
    errors="coerce"
)

ny = ny.sort_values("reporting_period")

assert ny["reporting_period"].is_unique

# Preserve missing calendar months

ny = ny.set_index("reporting_period").asfreq("MS")

# 2. FEATURE ENGINEERING

# Previous month's enrollment

ny["lag_1"] = ny["medicaid_enrollment"].shift(1)

# Enrollment from the same month last year

ny["lag_12"] = ny["medicaid_enrollment"].shift(12)

model_data = ny[
    ["medicaid_enrollment", "lag_1", "lag_12"]
].dropna().copy()

features = ["lag_1", "lag_12"]
target = "medicaid_enrollment"

# 3. TRAINING AND TESTING SPLIT

# Reserve the last 12 calendar months
# for model evaluation

test_start = (
    model_data.index.max()
    - pd.DateOffset(months=11)
)

train = model_data[
    model_data.index < test_start
].copy()

test = model_data[
    model_data.index >= test_start
].copy()

assert len(train) > 0
assert len(test) > 0

X_train = train[features]
y_train = train[target]

X_test = test[features]
y_test = test[target]

# 4. TRAIN LINEAR REGRESSION MODEL

model = LinearRegression()

model.fit(X_train, y_train)

predictions = model.predict(X_test)

# 5. BASELINE MODEL

# Predict using the previous month's enrollment

baseline = test["lag_1"].to_numpy()

actual = y_test.to_numpy()

# 6. EVALUATE MODEL USING NUMPY

def evaluate(actual, predicted):

    errors = actual - predicted

    mae = np.mean(np.abs(errors))

    rmse = np.sqrt(
        np.mean(errors ** 2)
    )

    return mae, rmse


model_mae, model_rmse = evaluate(
    actual, predictions
)

baseline_mae, baseline_rmse = evaluate(
    actual, baseline
)

# 7. DISPLAY RESULTS

print("\n===== STATISTICAL MODEL RESULTS =====")

print(f"Training records: {len(train)}")
print(f"Testing records: {len(test)}")

print(
    f"Training period: "
    f"{train.index.min().date()} to "
    f"{train.index.max().date()}"
)

print(
    f"Testing period: "
    f"{test.index.min().date()} to "
    f"{test.index.max().date()}"
)

print("\nLinear Regression:")

print(f"MAE: {model_mae:,.2f}")
print(f"RMSE: {model_rmse:,.2f}")

print("\nPrevious Month Baseline:")

print(f"MAE: {baseline_mae:,.2f}")
print(f"RMSE: {baseline_rmse:,.2f}")

print("\nModel coefficients:")

for feature, coefficient in zip(
    features, model.coef_
):
    print(f"{feature}: {coefficient:.4f}")

print(f"Intercept: {model.intercept_:,.2f}")

if model_mae < baseline_mae:
    print("\nRegression achieved lower MAE.")
else:
    print("\nBaseline achieved equal or lower MAE.")

# 8. EXPORT MODEL RESULTS

results = pd.DataFrame({
    "reporting_period": test.index,
    "actual_enrollment": actual,
    "predicted_enrollment": predictions,
    "baseline_prediction": baseline
})

results["prediction_error"] = (
    results["actual_enrollment"]
    - results["predicted_enrollment"]
)

results.to_csv(
    OUTPUT_DIR / "model_predictions.csv",
    index=False
)

metrics = pd.DataFrame({
    "model": [
        "Linear Regression",
        "Previous Month Baseline"
    ],
    "MAE": [
        model_mae,
        baseline_mae
    ],
    "RMSE": [
        model_rmse,
        baseline_rmse
    ]
})

metrics.to_csv(
    OUTPUT_DIR / "model_metrics.csv",
    index=False
)

# 9. VISUALIZE MODEL PERFORMANCE

plt.figure(figsize=(12, 6))

plt.plot(
    test.index,
    actual,
    marker="o",
    label="Actual Enrollment"
)

plt.plot(
    test.index,
    predictions,
    linestyle="--",
    marker="o",
    label="Linear Regression"
)

plt.plot(
    test.index,
    baseline,
    linestyle=":",
    label="Previous Month Baseline"
)

plt.title(
    "New York Medicaid Enrollment: "
    "Model Evaluation"
)

plt.xlabel("Reporting Period")
plt.ylabel("Medicaid Enrollment")

plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "model_evaluation.png",
    dpi=200
)

plt.close()

print("\nModel results exported successfully.")

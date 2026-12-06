# Medicaid DataMart — Statistical Model Evaluation

## 1. Objective

Develop and evaluate an exploratory statistical model to estimate monthly New York Medicaid enrollment using historical enrollment observations.

The objective is to gain practical experience with statistical modeling, feature engineering, chronological data partitioning, and model performance evaluation.

## 2. Data Source

The model uses publicly available CMS Medicaid enrollment data extracted from the MySQL DataMart through the Tableau enrollment reporting export.

### Data Preparation

- Selected New York Medicaid enrollment records.
- Included final reporting records only.
- Selected historical observations beginning June 2017.
- Standardized observations to monthly reporting periods.
- Preserved missing calendar periods.
- Excluded observations lacking required predictor or target values.

## 3. Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- MySQL

## 4. Feature Engineering

Two lag-based predictor variables were created:

| Feature | Definition |
|---|---|
| lag_1 | Medicaid enrollment from the previous month |
| lag_12 | Medicaid enrollment from the same month in the previous year |

The target variable was monthly Medicaid enrollment.

## 5. Model Methodology

A multiple linear regression model was developed using Scikit-learn.

A chronological training and testing split was implemented to preserve the temporal ordering of enrollment observations.

| Dataset | Observations | Reporting Period |
|---|---:|---|
| Training | 86 | June 2018 – July 2025 |
| Testing | 12 | August 2025 – July 2026 |
| Total Modeling Observations | 98 | June 2018 – July 2026 |

The model was evaluated using one-month-ahead predictions based on previously observed enrollment values.

A previous-month persistence baseline was established to determine whether linear regression improved predictive performance compared with a simpler method.

## 6. Evaluation Metrics

### Mean Absolute Error (MAE)

Measures the average absolute difference between predicted and actual enrollment values.

### Root Mean Squared Error (RMSE)

Measures prediction error while assigning greater weight to larger errors.

Both metrics were calculated using NumPy. Lower values indicate better predictive performance.

## 7. Model Results

| Model | MAE | RMSE |
|---|---:|---:|
| Linear Regression | 18,942.54 | 24,267.83 |
| Previous Month Baseline | 18,774.92 | 23,426.29 |

### Model Coefficients

| Parameter | Value |
|---|---:|
| lag_1 | 1.0460 |
| lag_12 | -0.0761 |
| Intercept | 184,100.15 |

## 8. Interpretation

The previous-month baseline achieved lower MAE and RMSE than the linear regression model during the selected testing period.

The linear regression model produced approximately 0.89% higher MAE and 3.59% higher RMSE relative to the baseline.

These findings demonstrate that increasing model complexity does not necessarily improve predictive performance.

Recent enrollment observations may provide a strong predictive signal because monthly Medicaid enrollment tends to exhibit temporal dependence.

Based on the available evaluation results, the previous-month baseline is preferred for the selected testing period.

## 9. Limitations

- The analysis is limited to New York Medicaid enrollment.
- The evaluation includes only 12 testing observations.
- The model uses only two historical enrollment predictors.
- Policy changes, economic conditions, demographic changes, and other external factors are not explicitly modeled.
- Historical final enrollment reports may contain revisions unavailable at the original prediction date.
- The evaluation does not represent a fully simulated real-time forecasting environment.
- Model coefficients represent predictive relationships rather than causal effects.
- The model is exploratory and is not intended for official Medicaid forecasting or operational decision-making.

## 10. Future Improvements

- Evaluate additional states.
- Implement rolling-window time-series validation.
- Compare alternative statistical forecasting models.
- Investigate additional explanatory variables.
- Evaluate performance across different policy and enrollment periods.
- Analyze residual patterns and model stability.

## 11. Generated Outputs

- analysis/model_predictions.csv
- analysis/model_metrics.csv
- analysis/model_evaluation.png

## 12. Conclusion

An exploratory linear regression model was successfully developed and evaluated against a previous-month baseline.

Although linear regression did not outperform the baseline, the analysis demonstrated practical applications of feature engineering, statistical modeling, numerical computation, chronological model evaluation, and evidence-based interpretation.

The results highlight the importance of evaluating statistical models against meaningful benchmarks before recommending their use.
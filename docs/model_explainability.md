# Model Explainability

## 1. Objective

This analysis examines how the finalized Logistic Regression model uses customer attributes to estimate historical customer churn.

Two complementary techniques were applied:

1. Logistic Regression coefficient analysis.
2. Permutation feature importance.

The analysis uses the training partition and the previously persisted model pipeline. The holdout test partition was not used for feature importance analysis. No model retraining or hyperparameter tuning was performed.

## 2. Model Configuration

| Property                  | Configuration                   |
| ------------------------- | ------------------------------- |
| Model                     | Logistic Regression             |
| Regularization            | L2 (scikit-learn default)       |
| C                         | 1.0                             |
| Class weight              | None                            |
| Numeric preprocessing     | Imputation and standardization  |
| Categorical preprocessing | Imputation and one-hot encoding |
| Training records          | 5,634                           |
| Original predictors       | 17                              |
| Target                    | Historical churn label          |

The saved artifact includes both the fitted preprocessing pipeline and Logistic Regression estimator.

## 3. Logistic Regression Coefficient Analysis

### Methodology

Coefficients were extracted from the fitted Logistic Regression estimator after preprocessing.

A positive coefficient indicates an increase in the model's estimated churn log-odds, holding other transformed predictors constant. A negative coefficient indicates a decrease.

Numeric predictors were standardized. Their coefficients therefore represent the change in log-odds associated with a one-standard-deviation increase in the respective predictor, conditional on other predictors.

Categorical predictors were one-hot encoded without dropping a category. Consequently, individual categorical coefficients should not be interpreted as direct comparisons against an omitted reference category.

### Strongest Positive Coefficients

| Feature                         | Coefficient |
| ------------------------------- | ----------: |
| Dependents_No                   |      0.6220 |
| Contract_Month-to-month         |      0.5588 |
| Internet Service_Fiber optic    |      0.5501 |
| Total Charges                   |      0.5291 |
| Payment Method_Electronic check |      0.1751 |
| Streaming TV_Yes                |      0.1616 |
| Streaming Movies_Yes            |      0.1501 |
| Online Security_No              |      0.1148 |
| Tech Support_No                 |      0.0997 |
| Multiple Lines_Yes              |      0.0771 |

### Strongest Negative Coefficients

| Feature                               | Coefficient |
| ------------------------------------- | ----------: |
| Tenure Months                         |     -1.2745 |
| Dependents_Yes                        |     -1.0151 |
| Contract_Two year                     |     -0.7669 |
| Internet Service_DSL                  |     -0.6348 |
| Monthly Charges                       |     -0.5359 |
| Paperless Billing_No                  |     -0.3763 |
| Partner_No                            |     -0.3430 |
| Multiple Lines_No                     |     -0.3135 |
| Internet Service_No                   |     -0.3084 |
| Device Protection_No internet service |     -0.3084 |

### Observations

- Tenure Months has the strongest negative coefficient, indicating that longer tenure is associated with lower estimated churn log-odds, conditional on other predictors.
- Contract categories show different coefficient directions, with month-to-month having a positive coefficient and two-year contracts having a negative coefficient.
- Dependents and Internet Service categories also exhibit different coefficient directions.
- Total Charges has a positive coefficient, while Monthly Charges has a negative coefficient. These conditional relationships require caution because the financial and tenure-related predictors may be correlated.

These coefficients describe learned model relationships. They do not establish causal effects.

## 4. Permutation Feature Importance

### Methodology

Permutation importance measures how much model performance decreases when the values of an individual input feature are randomly shuffled.

The analysis used:

| Parameter            | Configuration           |
| -------------------- | ----------------------- |
| Evaluation metric    | Average Precision       |
| Evaluation partition | Training partition      |
| Training records     | 5,634                   |
| Permutation repeats  | 10                      |
| Random state         | 42                      |
| Evaluation level     | Original input features |

The complete fitted pipeline was evaluated, so each original feature was permuted before preprocessing. This aggregates the effect of categorical variables at their original feature level rather than evaluating individual one-hot encoded columns separately.

### Results

| Rank | Feature           | Mean Importance | Standard Deviation |
| ---: | ----------------- | --------------: | -----------------: |
|    1 | Tenure Months     |          0.2595 |             0.0049 |
|    2 | Internet Service  |          0.1006 |             0.0092 |
|    3 | Dependents        |          0.0701 |             0.0041 |
|    4 | Contract          |          0.0514 |             0.0063 |
|    5 | Total Charges     |          0.0473 |             0.0047 |
|    6 | Monthly Charges   |          0.0458 |             0.0067 |
|    7 | Streaming TV      |          0.0176 |             0.0031 |
|    8 | Streaming Movies  |          0.0161 |             0.0024 |
|    9 | Multiple Lines    |          0.0161 |             0.0021 |
|   10 | Online Security   |          0.0127 |             0.0034 |
|   11 | Paperless Billing |          0.0112 |             0.0025 |
|   12 | Tech Support      |          0.0106 |             0.0032 |
|   13 | Payment Method    |          0.0081 |             0.0019 |
|   14 | Partner           |          0.0050 |             0.0034 |
|   15 | Device Protection |          0.0039 |             0.0020 |
|   16 | Online Backup     |          0.0039 |             0.0023 |
|   17 | Phone Service     |          0.0003 |             0.0002 |

### Observations

**Tenure Months** is the most influential feature, with a mean decrease in Average Precision of 0.2595. Its importance is substantially higher than that of the remaining predictors.

Internet Service and Dependents are the next most influential features, followed by Contract, Total Charges, and Monthly Charges.

Streaming TV, Streaming Movies, Multiple Lines, Online Security, Paperless Billing, and Tech Support provide smaller individual contributions.

Phone Service has negligible individual permutation importance in this experiment.

The standard deviations represent variability across the ten permutation repeats. They are not confidence intervals.

The importance values represent decreases in Average Precision, not percentages of total model importance.

## 5. Combined Interpretation

The two explainability techniques provide complementary evidence about model behaviour.

| Feature          | Coefficient Findings            | Permutation Findings      |
| ---------------- | ------------------------------- | ------------------------- |
| Tenure Months    | Strong negative coefficient     | Highest importance        |
| Internet Service | Category-dependent coefficients | Second-highest importance |
| Dependents       | Category-dependent coefficients | Third-highest importance  |
| Contract         | Category-dependent coefficients | Fourth-highest importance |
| Total Charges    | Positive coefficient            | Meaningful importance     |
| Monthly Charges  | Negative coefficient            | Meaningful importance     |

The agreement between the two methods regarding several prominent features provides a consistent view of the model's learned behaviour.

However, coefficient magnitude and permutation importance measure different properties and should not be compared numerically.

## 6. Limitations

1. **No causal inference:** The analysis explains model behaviour, not the causes of customer churn.
2. **Correlated predictors:** Correlations among tenure, charges, contract type, and service characteristics can affect coefficient interpretation and permutation importance.
3. **One-hot encoding:** All categorical levels were retained, requiring careful interpretation of individual coefficients.
4. **Training-set evaluation:** Permutation importance was calculated on the training partition. The results are diagnostic and may be optimistic compared with independent evaluation.
5. **Dataset limitations:** The findings are specific to the IBM Telco Customer Churn dataset and should not be generalized directly to other telecom operators or markets.
6. **Model specificity:** These findings describe the finalized Logistic Regression model and may differ for other algorithms.

## 7. Conclusion

The explainability analysis identifies Tenure Months as the dominant source of predictive information in the finalized Logistic Regression model.

Internet Service, Dependents, Contract, Total Charges, and Monthly Charges also contribute to its predictive behaviour.

Coefficient analysis provides insight into the direction of learned conditional relationships, while permutation importance evaluates the contribution of original input features to model performance.

Together, these methods provide a transparent interpretation of the finalized model without making unsupported causal claims.

**Notebook:** `05_model_explainability.ipynb`

**Model artifact:** `models/final_logistic_regression_option_a.joblib`

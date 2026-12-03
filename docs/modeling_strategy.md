# Modeling Strategy

## 1. Objective

Develop and evaluate binary classification models to identify customers associated with churn in the historical telecom dataset.

The target variable is `Churn Value`:

- `0`: Retained customer
- `1`: Churned customer

This is a historical churn classification task. The dataset does not support forecasting churn over a defined future period.

## 2. Dataset and Partitions

The modeling dataset contains 7,043 customer records and 17 initial candidate predictors.

| Partition | Records | Purpose                                |
| --------- | ------: | -------------------------------------- |
| Training  |   5,634 | Model development and cross-validation |
| Testing   |   1,409 | Final unbiased evaluation              |

The split uses stratification, an 80/20 ratio, and `random_state=42`.

The test partition must remain untouched during model development, hyperparameter selection, preprocessing decisions, and model comparison.

## 3. Experimental Variables

Two treatments of `Total Charges` missing values will be evaluated.

### Option A - Domain-based zero replacement

Replace missing `Total Charges` with zero only when `Tenure Months == 0`.

This treatment is based on the dataset's observed relationship between zero tenure and blank total charges. It assumes that a customer with zero tenure has accumulated zero total charges.

### Option B - Training-fold median imputation

Preserve missing values and use median imputation.

The imputer must be fitted independently within each cross-validation training fold.

Both treatments will be evaluated using the same model families and validation protocol.

## 4. Validation Protocol

Use stratified 5-fold cross-validation on the training partition.

- Preserve the target-class distribution across folds.
- Use `random_state=42` for reproducibility.
- Keep preprocessing inside the scikit-learn pipeline.
- Fit all learned transformations exclusively on each fold's training data.
- Evaluate each fold on its corresponding validation data.

The held-out test partition will be evaluated only after the modeling approach and final configuration have been selected.

## 5. Baseline Models

### 5.1 Dummy Classifier

Establish a reference performance level using:

- `most_frequent`: Always predicts the majority class.
- `stratified`: Predicts according to the observed class distribution.

These baselines establish whether trained models provide meaningful predictive value beyond simple class-distribution rules.

### 5.2 Logistic Regression

A linear classification baseline.

- Numerical features: median imputation and standard scaling.
- Categorical features: most-frequent imputation and one-hot encoding.
- Initial configuration: `max_iter=1000`, `random_state=42`.

### 5.3 Random Forest

A nonlinear tree-based baseline.

- Numerical features: median imputation without scaling.
- Categorical features: most-frequent imputation and one-hot encoding.
- Initial configuration: `random_state=42`, `n_jobs=-1`.

No hyperparameter optimization will be performed before establishing baseline results.

## 6. Evaluation Metrics

Evaluate models using:

| Metric                     | Purpose                                          |
| -------------------------- | ------------------------------------------------ |
| Accuracy                   | Overall classification correctness               |
| Precision                  | Reliability of positive churn predictions        |
| Recall                     | Proportion of actual churners identified         |
| F1-score                   | Balance between precision and recall             |
| ROC-AUC                    | Ranking ability across classification thresholds |
| PR-AUC / Average Precision | Positive-class retrieval performance             |

Because churn represents approximately 26.54% of the dataset, accuracy alone is insufficient.

Report mean and standard deviation across cross-validation folds.

Use the confusion matrix and class-specific precision, recall, and F1-score for subsequent error analysis.

## 7. Model Selection

Model selection will consider:

1. Cross-validation performance.
2. Churn-class recall and precision.
3. F1-score and Average Precision.
4. Stability across folds.
5. Model complexity and interpretability.
6. Operational suitability.

No arbitrary performance target will be imposed before observing baseline results.

## 8. Leakage Prevention

- Exclude `CustomerID`, `Churn Score`, `CLTV`, and `Churn Reason` from predictors.
- Do not use the held-out test set during model selection.
- Keep imputers, scalers, and encoders inside model pipelines.
- Do not fit transformations using validation or test records.
- Apply any resampling only within training folds, if later justified.
- Do not use post-outcome information as a predictor.

## 9. Interpretation and Limitations

The models estimate historical churn classification patterns in a fictional California telecom dataset.

Their outputs must not be interpreted as:

- Causal explanations of churn.
- Predictions of churn within a specified future period.
- Evidence that a retention intervention will work.
- Estimates of customer profitability or lifetime value.
- Proof of performance on a real telecom operator's customer population.

Demographic and other potentially sensitive attributes remain outside the primary feature set and will be considered separately in responsible-model evaluation.

## 10. Experimental Reproducibility

- Fixed random seed: `42`.
- Fixed training/test split.
- Stratified 5-fold cross-validation.
- Version-controlled modeling code and documentation.
- Consistent metrics across experimental configurations.
- Final test evaluation performed only after model selection.

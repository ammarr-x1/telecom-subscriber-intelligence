# Baseline Modeling Results

## 1. Experimental Setup

- Dataset: IBM Telco Customer Churn
- Training records: 5,634
- Validation: Stratified 5-fold cross-validation
- Random state: 42
- Positive class: Churned customers (`Churn Value = 1`)
- Test partition: Reserved and not evaluated

## 2. Results

| Metric            | Most Frequent | Stratified |
| ----------------- | ------------: | ---------: |
| Accuracy          |        0.7346 |     0.6139 |
| Precision         |        0.0000 |     0.2748 |
| Recall            |        0.0000 |     0.2776 |
| F1-score          |        0.0000 |     0.2762 |
| ROC-AUC           |        0.5000 |     0.5065 |
| Average Precision |        0.2654 |     0.2686 |

Values represent the mean across five validation folds.

## 3. Interpretation

### Most Frequent

The classifier always predicts the majority class (retained customers).

Its accuracy of 73.46% reflects the underlying class distribution rather than useful churn detection. It achieves zero churn precision, recall, and F1-score.

### Stratified

The classifier generates predictions according to the observed class distribution.

Its churn recall of 27.76% and F1-score of 0.2762 provide a random-prediction reference. Its ROC-AUC of 0.5065 indicates discrimination close to random.

## 4. Key Findings

1. Accuracy alone is insufficient for evaluating churn classification.
2. Both dummy strategies provide weak predictive performance.
3. Actual models must demonstrate meaningful improvement over these references.
4. Churn-class recall, F1-score, ROC-AUC, and Average Precision will be important comparison metrics.

## 5. Next Experiments

Evaluate Logistic Regression and Random Forest using the same stratified 5-fold cross-validation protocol.

Compare both `Total Charges` treatments:

- Option A: Domain-based zero replacement for zero-tenure records.
- Option B: Training-fold median imputation.

Keep the held-out test partition untouched until model selection is complete.

## 6. Limitations

These baselines measure reference performance on this dataset and do not establish expected performance on real-world telecom populations.

## Logistic Regression Baseline

Logistic Regression was evaluated using five-fold stratified cross-validation on the training partition. Numeric features were median-imputed and standardized, while categorical features were imputed using the most frequent value and one-hot encoded.

Two missing-value treatments were compared:

- **Option A:** Domain-rule replacement of missing `Total Charges` with zero for zero-tenure customers.
- **Option B:** Median imputation learned independently within each cross-validation training fold.

### Cross-validation Results

| Metric            | Option A Mean | Option A Std | Option B Mean | Option B Std |
| ----------------- | ------------: | -----------: | ------------: | -----------: |
| Accuracy          |        0.8120 |       0.0135 |        0.8113 |       0.0134 |
| Precision         |        0.6666 |       0.0275 |        0.6653 |       0.0273 |
| Recall            |        0.5833 |       0.0450 |        0.5813 |       0.0451 |
| F1                |        0.6215 |       0.0331 |        0.6198 |       0.0330 |
| ROC-AUC           |        0.8593 |       0.0128 |        0.8591 |       0.0127 |
| Average Precision |        0.6804 |       0.0202 |        0.6802 |       0.0202 |

### Interpretation

Both configurations substantially outperform the dummy baselines, demonstrating that the selected customer attributes contain useful predictive information for distinguishing churned and retained customers.

Option A produces marginally higher scores across all reported metrics. However, the differences are very small and do not establish a meaningful practical advantage over Option B.

Cross-validation variability is also nearly identical between configurations.

### Interim Decision

Both missing-value treatments will be retained for subsequent model comparisons. No final preprocessing strategy is selected at this stage.

The test partition remains untouched and reserved for final model evaluation.

## Random Forest Baseline

Random Forest was evaluated using five-fold stratified cross-validation with 300 estimators, `max_features="sqrt"`, and `min_samples_leaf=2`.

Numeric features were median-imputed without standardization. Categorical features were imputed using the most frequent value and one-hot encoded.

### Cross-validation Results

| Metric            | Option A Mean | Option A Std | Option B Mean | Option B Std |
| ----------------- | ------------: | -----------: | ------------: | -----------: |
| Accuracy          |        0.8046 |       0.0124 |        0.8032 |       0.0124 |
| Precision         |        0.6665 |       0.0317 |        0.6637 |       0.0317 |
| Recall            |        0.5284 |       0.0190 |        0.5244 |       0.0202 |
| F1                |        0.5895 |       0.0240 |        0.5858 |       0.0244 |
| ROC-AUC           |        0.8505 |       0.0094 |        0.8503 |       0.0094 |
| Average Precision |        0.6601 |       0.0231 |        0.6601 |       0.0223 |

### Interpretation

Random Forest substantially outperforms the dummy baselines but does not outperform Logistic Regression on any of the six reported mean metrics.

The results suggest that the additional model complexity has not produced better predictive performance under the current configurations.

Option A performs marginally better than Option B, although the differences remain small.

### Interim Assessment

Logistic Regression is the leading candidate based on the current baseline experiments. Random Forest remains a useful nonlinear comparison model.

Neither model is finalized. Further model diagnostics and controlled experimentation are required before model selection.

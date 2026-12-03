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

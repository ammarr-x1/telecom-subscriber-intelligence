# Preprocessing Specification — Telecom Subscriber Intelligence Platform

**Status:** Proposed implementation specification  
**Source:** `data/raw/Telco_customer_churn.xlsx`  
**Worksheet:** `Telco_Churn`  
**Target:** `Churn Value` (`1` = churned, `0` = retained)  
**Related documents:** `docs/project_charter.md`, `docs/data_quality_audit.md`, `docs/data_dictionary.md`

## 1. Objective

Define a reproducible preprocessing strategy for the IBM Telco Customer Churn dataset before implementing model-ready transformations.

The preprocessing workflow must:
- preserve the raw source file unchanged;
- prevent target leakage and train/test contamination;
- preserve meaningful service-state categories;
- handle the 11 blank `Total Charges` values transparently;
- support both linear and tree-based classification baselines;
- retain demographic attributes separately for subgroup evaluation; and
- make every transformation reproducible and auditable.

This specification defines the planned workflow. It does not claim that transformations have already been implemented.

## 2. Input and output contract

### Input

- Workbook: `data/raw/Telco_customer_churn.xlsx`
- Worksheet: `Telco_Churn`
- Expected shape at initial load: 7,043 rows × 33 columns.
- Expected target: `Churn Value`, binary values `0` and `1`.
- `CustomerID` is retained temporarily as a record key for traceability, but is never a predictor.

The loading step must validate that required columns exist and that the target contains only the expected binary values. It should fail clearly if the workbook, worksheet, required columns, or target schema differs from expectations.

### Analytical outputs

The preprocessing workflow should produce logically separate objects:

1. **Predictor matrix (`X`)** — eligible candidate predictors only.
2. **Target (`y`)** — `Churn Value`.
3. **Record keys** — `CustomerID`, kept outside `X`.
4. **Fairness audit attributes** — `Gender` and `Senior Citizen`, kept outside `X` and available for evaluation.
5. **Descriptive-only fields** — fields such as `Churn Reason`, `Churn Score`, and `CLTV`, kept outside the primary modelling pipeline.

Do not concatenate audit or descriptive-only fields back into the model feature matrix.

## 3. Field inclusion policy

### 3.1 Initial candidate predictors

Use the following fields as the initial candidate pool:

**Household**
- `Partner`
- `Dependents`

**Customer lifecycle**
- `Tenure Months`

**Service configuration**
- `Phone Service`
- `Multiple Lines`
- `Internet Service`
- `Online Security`
- `Online Backup`
- `Device Protection`
- `Tech Support`
- `Streaming TV`
- `Streaming Movies`

**Commercial and billing**
- `Contract`
- `Paperless Billing`
- `Payment Method`

**Charges**
- `Monthly Charges`
- `Total Charges`

This is an initial pool, not a final assertion that every field must remain in the final model. EDA and validation may justify removing or engineering features. Record those decisions and their rationale.

### 3.2 Excluded from primary predictors

| Field(s) | Reason |
|---|---|
| `CustomerID` | Identifier; no predictive input value. |
| `Count` | Constant administrative field. |
| `Country`, `State` | Constant in this dataset. |
| `City`, `Zip Code`, `Lat Long`, `Latitude`, `Longitude` | Granular/high-cardinality geography; excluded from the primary model. |
| `Gender`, `Senior Citizen` | Excluded from model inputs; retained separately for subgroup evaluation. |
| `Churn Label` | Duplicate representation of the target. |
| `Churn Value` | Target only; never a predictor. |
| `Churn Score` | Precomputed output of an existing predictive model; leakage/provenance risk. |
| `CLTV` | Precomputed estimate, not independently validated observed customer value. |
| `Churn Reason` | Post-outcome field; unavailable for retained customers and unsuitable for pre-churn prediction. |

## 4. Data type normalization and validation

Apply deterministic source normalization before splitting only when it does not learn parameters from the dataset.

1. Preserve the source columns and raw values in the original workbook.
2. Create an analytical copy; do not overwrite the raw file.
3. Strip leading/trailing whitespace from string values where appropriate.
4. Convert `Total Charges` to numeric using coercion only after whitespace normalization. Unexpected non-numeric values must be reported and investigated rather than silently discarded.
5. Confirm `Churn Value` is integer/binary and validate the allowed values are exactly `{0, 1}`.
6. Validate numeric ranges against the data audit:
   - `Tenure Months`: 0–72
   - `Monthly Charges`: 18.25–118.75
   - numeric `Total Charges`: observed non-missing range 18.8–8684.8
7. Validate categorical domains and the service dependencies recorded in `docs/data_quality_audit.md`.
8. Do not silently clip, winsorize, or remove valid observations merely because they are extreme. Investigate any newly detected out-of-range values first.

Any source-schema change should trigger a review of the data dictionary and this specification.

## 5. Missing-value policy

### 5.1 `Total Charges`

The audit found 11 whitespace-only values. All 11 occur on records with `Tenure Months = 0` and `Churn Value = 0`.

**Required initial handling:**
- normalize whitespace-only strings to missing values (`NaN`);
- preserve an indicator or audit record identifying these source rows;
- do not drop the 11 customers; and
- do not fit a global imputer before splitting.

**Decision to validate before final modelling:**

Because `Total Charges` represents accumulated charges and the affected customers have zero recorded tenure, zero is a plausible domain-consistent value, but it must not be silently assumed.

Evaluate and document at least these two treatments:
1. **Domain-rule treatment:** set `Total Charges = 0` only for records where `Tenure Months = 0` and the original `Total Charges` value is blank. Add an assertion that this rule affects exactly the audited 11 rows. This is valid only if the source definition and record semantics support zero accumulated charges at zero tenure.
2. **Pipeline-imputation treatment:** leave the values missing and impute using a statistic fitted on the training partition only (median is the initial robust baseline).

Compare the effect on validation performance and relevant error metrics. Prefer the domain-rule treatment if its semantic assumption is defensible and the comparison shows no material instability. Otherwise retain pipeline imputation. Record the final choice in the experiment log and data dictionary.

Do not use target labels to decide how to fill `Total Charges`.

### 5.2 Other fields

The audit did not identify ordinary missing values in the primary candidate categorical fields. Nevertheless, implement imputers inside the preprocessing pipeline as a defensive measure:
- numeric fields: median imputation, unless the documented zero-tenure rule is selected for `Total Charges`;
- categorical fields: most-frequent imputation as a safe fallback.

If future data contains meaningful missingness, revisit whether a dedicated `Missing` category or missingness indicator is analytically appropriate. Do not automatically apply such a strategy without examining the missingness mechanism.

### 5.3 Structurally absent service categories

Preserve these as distinct, valid category values:
- `No phone service`
- `No internet service`

Do not convert them to null, merge them with `No`, or treat them as data-quality defects. They describe a service configuration, not an unknown response.

## 6. Train/test separation and leakage prevention

### 6.1 Initial holdout design

Use a stratified **80% training / 20% test** split:
- `test_size = 0.20`
- `stratify = y`
- `random_state = 42`

The test partition is a final holdout and must not be used to select features, tune hyperparameters, choose thresholds, or compare preprocessing alternatives.

The 80/20 split is a reproducible evaluation design, not a claim that it is the only valid split. Keep the split fixed across comparable experiments.

### 6.2 Model development on training data

Use stratified 5-fold cross-validation on the training partition for model comparison and hyperparameter selection, where computationally appropriate. All learned preprocessing must be fitted separately within each training fold by using a scikit-learn `Pipeline`.

After model and preprocessing decisions are finalized:
1. refit the selected pipeline on the complete training partition;
2. evaluate it once on the untouched test partition; and
3. report test results as the final holdout estimate.

Do not repeatedly inspect test performance and then modify the model.

### 6.3 Operations that must occur after splitting

Any operation that estimates parameters from observations must be fitted on training data only, including:
- imputation statistics;
- category vocabularies for encoding;
- scaling parameters;
- feature selection;
- resampling, if later justified; and
- model parameters.

The test partition may only be transformed using the already-fitted training pipeline.

## 7. Encoding and scaling

### 7.1 Categorical features

Use `OneHotEncoder(handle_unknown="ignore")` as the initial categorical encoding strategy.

- Keep `No`, `No phone service`, and `No internet service` distinct.
- Do not ordinal-encode nominal categories such as payment method or contract type.
- Do not use target encoding in the initial baseline.
- Fit category vocabularies within each training fold through the pipeline.

One-hot encoding is transparent and appropriate for the initial model comparison. Reassess only if later evidence shows a meaningful need for another encoding strategy.

### 7.2 Numeric features

Numeric candidate fields:
- `Tenure Months`
- `Monthly Charges`
- `Total Charges`

For a linear model such as logistic regression, use `StandardScaler` after imputation. For tree-based models, scaling is generally unnecessary; use a separate pipeline without scaling rather than applying transformations without need.

Do not scale the target.

## 8. Pipeline architecture

Use scikit-learn `ColumnTransformer` to apply transformations by feature type, combined with a model estimator in a single `Pipeline`.

Conceptual structure:

```text
Raw analytical dataframe
        |
        +--> Separate target (y)
        +--> Separate CustomerID / audit attributes
        |
        +--> Candidate predictors (X)
                    |
              ColumnTransformer
                /          \
          Numeric          Categorical
          imputer           imputer
          scaler*           one-hot encoder
                \          /
              Model estimator
                    |
              Predictions
```

`*` Scaling is included for scale-sensitive estimators and omitted for tree-based estimators.

The fitted preprocessing and estimator must remain together as one persisted pipeline so inference uses exactly the same transformations as training.

## 9. Class imbalance and evaluation preparation

The observed target distribution is:
- retained (`0`): 5,174 (73.46%)
- churned (`1`): 1,869 (26.54%)

This is a moderate class imbalance, not a reason to apply resampling automatically.

Initial requirements:
- use stratified splitting and stratified cross-validation;
- establish a simple baseline before considering class weights or resampling;
- report confusion matrix, precision, recall, F1-score, ROC-AUC, and PR-AUC (average precision);
- include class-specific performance and compare against a majority-class baseline;
- choose any classification threshold using training/validation data, not the test set.

If class weights or resampling are later evaluated, treat them as model-development choices inside cross-validation. Any resampling must occur only on the training fold, never before splitting and never on validation/test data.

## 10. Fairness evaluation data handling

Keep `Gender` and `Senior Citizen` outside the primary predictor matrix. Preserve their row alignment with the held-out labels and predictions so subgroup metrics can be calculated after model evaluation.

At minimum, inspect subgroup sample sizes and compare relevant metrics such as:
- churn prevalence by group;
- recall / true-positive rate;
- false-positive rate;
- precision; and
- overall sample counts.

Interpret subgroup differences cautiously. Small groups can produce unstable estimates. Excluding these attributes from model inputs does not guarantee fairness because other variables may act as proxies.

## 11. Reproducibility and audit requirements

- Set and document random seeds for the holdout split, cross-validation, and stochastic estimators.
- Record Python and package versions in the project environment files.
- Keep raw data immutable and ignored by Git as already configured.
- Store code for preprocessing in `src/`, not only in a notebook, once the workflow is stable.
- Keep notebooks for exploration and demonstration; avoid duplicating production preprocessing logic across notebooks.
- Record the chosen `Total Charges` treatment and all feature inclusion/exclusion changes.
- Ensure the same fitted pipeline can transform a single new record with the same schema.
- Add tests for schema validation, target validation, whitespace conversion, the 11-row zero-tenure edge case, structural service categories, and train/test leakage boundaries.

## 12. Acceptance criteria

Preprocessing is ready for model development when all of the following are true:

- [ ] Raw workbook remains unchanged.
- [ ] Required columns and target values are validated.
- [ ] Every source column has a documented analytical treatment.
- [ ] `Churn Value` is isolated as the target and absent from `X`.
- [ ] `CustomerID`, demographic audit fields, and descriptive-only fields are absent from `X`.
- [ ] `Churn Score`, `CLTV`, and `Churn Reason` are excluded from primary predictors.
- [ ] `Total Charges` blanks are handled by an explicitly justified, reproducible rule.
- [ ] Structural service categories remain distinct.
- [ ] Train/test split is stratified and fixed.
- [ ] All learned transformations are fitted only within training data/folds.
- [ ] Categorical encoding handles unseen categories safely.
- [ ] Model-specific scaling is applied only where appropriate.
- [ ] Fairness audit attributes remain aligned with evaluation records.
- [ ] Tests verify the critical preprocessing assumptions.

## 13. Open decisions for the implementation stage

The following are deliberately deferred until EDA and baseline experiments provide evidence:

1. Whether `Total Charges` should use the domain-rule zero mapping or training-only median imputation.
2. Whether every candidate feature contributes useful, stable predictive information.
3. Whether class weighting improves the chosen business-relevant metric trade-off.
4. Which classification threshold is appropriate for the stated evaluation objective.
5. Whether any feature engineering improves validation results without introducing leakage or unsupported assumptions.

Do not resolve these decisions by intuition alone. Record the evidence and rationale when they are tested.

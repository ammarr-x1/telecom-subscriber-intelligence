# Data Dictionary — Telecom Subscriber Intelligence Platform

**Dataset:** IBM Telco Customer Churn (Kaggle distribution)  
**Worksheet:** `Telco_Churn`  
**Snapshot:** 7,043 customer records; 33 source columns  
**Target:** `Churn Value` (`1` = churned, `0` = retained)

## 1. Purpose and scope

This dictionary records the meaning, analytical role, and planned treatment of every source field. It is a design specification, not a cleaning script. Transformations should be implemented later in a reproducible preprocessing pipeline and fitted only on training data where applicable.

The dataset is a customer-level snapshot for a fictional California telecommunications provider. It does not provide a longitudinal event history. Accordingly, the prediction task is historical churn classification from available snapshot attributes—not a claim that a customer will churn within a specified future period.

### Treatment terminology

- **Exclude:** Do not use in the primary predictive feature set.
- **Candidate:** Potential predictive feature; retain for EDA and assess before final inclusion.
- **Target:** Outcome variable to predict; never use as an input feature.
- **Descriptive only:** Use for carefully scoped descriptive analysis, not primary model inputs.
- **Fairness audit only:** Retain to evaluate subgroup performance; exclude from primary model inputs.
- **Structural category:** A meaningful category such as `No internet service`; do not convert it to missing or merge it with `No`.
- **Convert / validate:** Apply the specified type conversion and validate values before analysis.

## 2. Field-level dictionary

| # | Field | Meaning / definition | Analytical role | Planned treatment |
|---:|---|---|---|---|
| 1 | `CustomerID` | Unique customer identifier. | Record key; not a behavioral attribute. | **Exclude.** Retain only for record-level traceability and joins; never use as a model feature. |
| 2 | `Count` | Constant reporting field representing a customer count. | Administrative / constant field. | **Exclude.** Zero analytical variance. |
| 3 | `Country` | Country associated with the customer. | Geography. | **Exclude.** Constant in this dataset. |
| 4 | `State` | State associated with the customer. | Geography. | **Exclude.** Constant in this dataset. |
| 5 | `City` | Customer city. | Geographic descriptor; high cardinality. | **Descriptive only.** Exclude from primary model; any aggregate analysis must assess group sizes and avoid exposing small groups. |
| 6 | `Zip Code` | Customer ZIP/postal code. | Granular geography; high cardinality. | **Exclude.** Avoid granular location as a primary model feature; may be used for controlled aggregate analysis if justified. |
| 7 | `Lat Long` | Combined latitude/longitude representation. | Precise geographic descriptor. | **Exclude.** Redundant with separate coordinates and raises location-privacy concerns. |
| 8 | `Latitude` | Customer latitude. | Precise geographic coordinate. | **Exclude.** Not a primary model feature; avoid unnecessary use of precise location. |
| 9 | `Longitude` | Customer longitude. | Precise geographic coordinate. | **Exclude.** Not a primary model feature; avoid unnecessary use of precise location. |
| 10 | `Gender` | Customer gender (`Male` / `Female` in this dataset). | Demographic attribute. | **Fairness audit only.** Exclude from primary model; retain in a separate evaluation dataset for subgroup performance analysis. |
| 11 | `Senior Citizen` | Indicator that the customer is a senior citizen (documented as age 65 or above). | Demographic attribute. | **Fairness audit only.** Exclude from primary model; retain for subgroup evaluation. |
| 12 | `Partner` | Whether the customer has a partner. | Household / demographic descriptor. | **Candidate.** Check category values and assess incremental predictive value and fairness implications. |
| 13 | `Dependents` | Whether the customer has dependents. | Household / demographic descriptor. | **Candidate.** Check category values and assess incremental predictive value and fairness implications. |
| 14 | `Tenure Months` | Number of months the customer has been with the provider at the end of the reporting quarter. | Customer lifecycle / numeric. | **Candidate.** Validate integer range and distribution; assess relationship with `Total Charges` and churn. |
| 15 | `Phone Service` | Whether the customer subscribes to phone service. | Service subscription. | **Candidate.** Preserve valid categories; interpret jointly with `Multiple Lines`. |
| 16 | `Multiple Lines` | Whether the customer has multiple phone lines, or has no phone service. | Service configuration. | **Candidate.** Preserve `No phone service` as a structural category distinct from `No`. |
| 17 | `Internet Service` | Internet service type (`DSL`, `Fiber optic`, or `No`). | Service subscription / type. | **Candidate.** Preserve `No` as a valid service state; assess category distribution. |
| 18 | `Online Security` | Whether online security is subscribed to, or the customer has no internet service. | Internet add-on subscription. | **Candidate.** Preserve `No internet service` separately from `No`; validate dependency on `Internet Service`. |
| 19 | `Online Backup` | Whether online backup is subscribed to, or the customer has no internet service. | Internet add-on subscription. | **Candidate.** Preserve `No internet service` separately from `No`; validate dependency on `Internet Service`. |
| 20 | `Device Protection` | Whether device protection is subscribed to, or the customer has no internet service. | Internet add-on subscription. | **Candidate.** Preserve `No internet service` separately from `No`; validate dependency on `Internet Service`. |
| 21 | `Tech Support` | Whether technical support is subscribed to, or the customer has no internet service. | Internet add-on subscription. | **Candidate.** Preserve `No internet service` separately from `No`; validate dependency on `Internet Service`. |
| 22 | `Streaming TV` | Whether streaming TV is subscribed to, or the customer has no internet service. | Internet add-on subscription. | **Candidate.** Preserve `No internet service` separately from `No`; validate dependency on `Internet Service`. |
| 23 | `Streaming Movies` | Whether streaming movies is subscribed to, or the customer has no internet service. | Internet add-on subscription. | **Candidate.** Preserve `No internet service` separately from `No`; validate dependency on `Internet Service`. |
| 24 | `Contract` | Current contract type (`Month-to-month`, `One year`, `Two year`). | Commercial / contractual attribute. | **Candidate.** Standardize category text if required; retain all valid contract types. |
| 25 | `Paperless Billing` | Whether the customer uses paperless billing. | Billing preference. | **Candidate.** Validate binary categories and assess in EDA. |
| 26 | `Payment Method` | Customer payment method (e.g., electronic check, mailed check, automatic bank transfer, automatic credit card). | Billing / payment attribute. | **Candidate.** Preserve distinct methods; normalize labels only if source inconsistencies are found. |
| 27 | `Monthly Charges` | Current total monthly service charge. | Numeric commercial measure. | **Candidate.** Convert/validate as numeric; inspect range and distribution. Do not interpret as profit or customer value. |
| 28 | `Total Charges` | Accumulated charges recorded for the customer by the end of the reporting quarter. | Numeric cumulative charge measure. | **Candidate.** Convert to numeric; 11 whitespace-only values were found, all for zero-tenure retained customers. Represent these as missing (`NaN`), investigate and handle within the model pipeline without arbitrary global imputation. |
| 29 | `Churn Label` | Text label indicating whether the customer churned (`Yes` / `No`). | Duplicate representation of target. | **Exclude.** Redundant with `Churn Value`; do not use as a feature. |
| 30 | `Churn Value` | Binary churn outcome (`1` = churned, `0` = retained). | **Target variable.** | **Target.** Use as `y`; exclude from all predictor matrices and feature engineering inputs. |
| 31 | `Churn Score` | Precomputed churn propensity score produced by IBM SPSS Modeler; higher values indicate greater predicted churn likelihood. | External/precomputed model output. | **Exclude.** Potential target leakage and unavailable-at-training-time provenance risk. May be compared descriptively only with explicit caveats; never use as a primary model feature. |
| 32 | `CLTV` | Precomputed predicted customer lifetime value based on the source provider's corporate formula. | Precomputed business metric. | **Exclude.** Not observed revenue, profit, or independently validated lifetime value. Optional descriptive analysis only, with the source definition caveat. |
| 33 | `Churn Reason` | Recorded reason associated with a customer's churn. | Post-outcome explanatory field. | **Descriptive only.** Analyze only among churned customers; exclude from prediction because it is recorded after the churn outcome and is structurally missing for retained customers. |

## 3. Dataset-specific findings that affect treatment

These decisions are based on the initial data audit and service-dependency checks.

### 3.1 Target definition

- `Churn Value` is the single source of truth for the binary target.
- `Churn Label` is perfectly consistent with `Churn Value` but duplicates it.
- Observed churn prevalence is **1,869 / 7,043 (26.54%)**; retention prevalence is **5,174 / 7,043 (73.46%)**.
- Use a stratified split where appropriate so the target distribution is represented across partitions.

### 3.2 Missing and structurally absent values

- `Total Charges` is stored as text in the source workbook. Numeric conversion identifies **11 whitespace-only values**. All 11 correspond to zero-tenure retained customers. Convert whitespace to missing values; do not silently replace them with zero without documenting and validating that decision.
- `Churn Reason` is populated for churned customers and missing for retained customers. This is outcome-dependent structural missingness, not a field to impute for the full dataset.
- `No phone service` and `No internet service` are valid categorical states, not missing values. Preserve them as distinct categories.

### 3.3 Service dependencies

The audit found no logical contradictions in these relationships:

- When `Phone Service` is `No`, `Multiple Lines` is `No phone service`.
- When `Phone Service` is `Yes`, `Multiple Lines` is either `No` or `Yes`.
- When `Internet Service` is `No`, all six internet-dependent fields are `No internet service`.
- When `Internet Service` is `DSL` or `Fiber optic`, those six fields do not contain `No internet service`.

These dependencies should be retained and considered during feature engineering. Do not collapse structural categories into ordinary negative responses.

### 3.4 Precomputed fields and leakage controls

- `Churn Score` is an output from an existing predictive system. Including it would contaminate an independently trained baseline with another model's prediction.
- `CLTV` is a precomputed estimate, not observed customer lifetime revenue or profit.
- `Churn Reason` is known after the churn event and therefore unavailable for a valid pre-churn prediction.
- `Churn Label` duplicates the target.
- These fields must not enter the primary model's predictors.

### 3.5 Geography and demographic attributes

- `Country` and `State` are constant and provide no discriminatory information in this dataset.
- City, ZIP code, and coordinates are high-cardinality or granular location attributes. Exclude them from the primary model. If used for descriptive analysis, aggregate carefully and suppress or avoid very small groups.
- `Gender` and `Senior Citizen` are excluded from primary model inputs but retained separately for subgroup evaluation. Excluding demographic attributes does not, by itself, establish that a model is fair.
- `Partner` and `Dependents` remain candidate fields pending EDA and a reasoned feature-selection decision.

## 4. Primary modelling feature policy

The initial candidate pool consists of:

- Household indicators: `Partner`, `Dependents`
- Lifecycle: `Tenure Months`
- Service configuration: `Phone Service`, `Multiple Lines`, `Internet Service`, `Online Security`, `Online Backup`, `Device Protection`, `Tech Support`, `Streaming TV`, `Streaming Movies`
- Commercial and billing: `Contract`, `Paperless Billing`, `Payment Method`
- Charges: `Monthly Charges`, `Total Charges`

This is a candidate pool, not a final feature list. EDA, validation, leakage review, data availability, and model evaluation will determine the final set.

The following are not primary predictors: identifiers, constant fields, geography, demographic audit fields, duplicate target fields, precomputed churn score, precomputed CLTV, and post-outcome churn reason.

## 5. Preprocessing requirements (to implement in a later stage)

1. Load the source workbook without modifying the raw file.
2. Preserve a reproducible mapping from source columns to analytical columns.
3. Convert `Total Charges` to numeric after trimming whitespace; represent blank strings as `NaN`.
4. Validate numeric ranges and categorical domains against the audit findings.
5. Preserve `No phone service` and `No internet service` as distinct categories.
6. Separate `Churn Value` as the target before fitting transformations.
7. Split data before fitting imputers, encoders, scalers, feature selectors, or other learned transformations.
8. Use a scikit-learn `Pipeline` / `ColumnTransformer` for learned preprocessing to prevent train/test leakage.
9. Use stratification for classification splits where appropriate; set and document random seeds.
10. Keep fairness-audit attributes separate from the primary model feature matrix, and use them only in controlled evaluation.
11. Exclude all post-outcome and precomputed model-output fields from model inputs.
12. Record any later decision to add, remove, combine, or transform a candidate feature with its rationale.

## 6. Limitations and interpretation safeguards

- This is a static customer snapshot, not a longitudinal dataset. Do not describe the target as churn within the next 30 days or another future horizon.
- Associations between customer attributes and churn do not establish causation.
- The dataset describes a fictional California provider and should not be treated as representative of Pakistan, a particular operator, or the telecom market generally.
- `Monthly Charges` and `Total Charges` are charge measures, not profit, margin, or verified customer value.
- A churn-risk score or ranking does not estimate whether a customer can be persuaded to stay; that requires intervention/outcome data and a causal or uplift design.
- Results should be reported with appropriate validation, uncertainty, class-specific metrics, and subgroup performance checks.

## 7. Change control

Update this document whenever the source schema, field interpretation, or analytical treatment changes. Keep the raw dataset unchanged and record material decisions in version control alongside the relevant notebook or code changes.

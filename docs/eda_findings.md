# Exploratory Data Analysis Findings

## 1. Overview

This report summarizes the exploratory analysis of customer characteristics associated with historical churn in the IBM Telco Customer Churn dataset.

The objective was to identify meaningful relationships between customer attributes, subscribed services, billing characteristics, and historical churn outcomes. These findings provide analytical context for the subsequent customer intelligence and retention prioritization components.

### Dataset Summary

| Metric                        |  Value |
| ----------------------------- | -----: |
| Total customers               |  7,043 |
| Retained customers            |  5,174 |
| Churned customers             |  1,869 |
| Historical churn rate         | 26.54% |
| Candidate predictors examined |     17 |

The analysis uses the complete cleaned analytical dataset. The established domain rule was applied to replace missing `Total Charges` values with zero for the 11 zero-tenure records.

## 2. Key Findings

### 2.1 Customer Tenure

Historical churn decreases consistently across customer-tenure groups.

| Tenure Group | Customers | Churners | Churn Rate |
| ------------ | --------: | -------: | ---------: |
| 0–12 months  |     2,186 |    1,037 |     47.44% |
| 13–24 months |     1,024 |      294 |     28.71% |
| 25–48 months |     1,594 |      325 |     20.39% |
| 49–60 months |       832 |      120 |     14.42% |
| 61–72 months |     1,407 |       93 |      6.61% |

**Finding:** Customers with shorter tenure exhibit substantially higher historical churn. The rate decreases from 47.44% among customers with 0–12 months of tenure to 6.61% among customers with 61–72 months.

**Business relevance:** Early customer lifecycle engagement is an important area to consider when developing retention prioritization strategies.

### 2.2 Contract Type

Historical churn differs substantially across contract types.

| Contract Type  | Customers | Churners | Churn Rate |
| -------------- | --------: | -------: | ---------: |
| Month-to-month |     3,875 |    1,655 |     42.71% |
| One year       |     1,473 |      166 |     11.27% |
| Two year       |     1,695 |       48 |      2.83% |

**Finding:** Month-to-month customers have considerably higher historical churn than customers with longer-term contracts.

**Business relevance:** Contract type is an important dimension for understanding customer risk and evaluating retention strategies.

### 2.3 Monthly Charges

Monthly billing amounts differ between retained and churned customers.

| Metric                 | Retained | Churned |
| ---------------------- | -------: | ------: |
| Customers              |    5,174 |   1,869 |
| Mean monthly charges   |    61.27 |   74.44 |
| Median monthly charges |    64.43 |   79.65 |
| Standard deviation     |    31.09 |   24.67 |

**Finding:** Churned customers have higher average and median monthly charges than retained customers.

**Business relevance:** Billing levels may provide useful context for customer risk analysis. However, monthly charges may overlap with contract type and service composition.

### 2.4 Payment Method

Historical churn varies across payment methods.

| Payment Method            | Customers | Churners | Churn Rate |
| ------------------------- | --------: | -------: | ---------: |
| Electronic check          |     2,365 |    1,071 |     45.29% |
| Mailed check              |     1,612 |      308 |     19.11% |
| Bank transfer (automatic) |     1,544 |      258 |     16.71% |
| Credit card (automatic)   |     1,522 |      232 |     15.24% |

**Finding:** Electronic check users exhibit considerably higher historical churn than customers using the other payment methods.

**Business relevance:** Payment method may help distinguish customer groups for further investigation and retention analysis.

### 2.5 Internet Service

| Internet Service    | Customers | Churners | Churn Rate |
| ------------------- | --------: | -------: | ---------: |
| Fiber optic         |     3,096 |    1,297 |     41.89% |
| DSL                 |     2,421 |      459 |     18.96% |
| No internet service |     1,526 |      113 |      7.40% |

**Finding:** Fiber optic customers exhibit the highest historical churn, followed by DSL customers. Customers without internet service have the lowest observed churn rate.

**Business relevance:** Internet service type is a relevant customer characteristic to consider alongside pricing, contract type, and subscribed services.

### 2.6 Add-on Services

Two internet add-on services were examined: Online Security and Tech Support.

| Service         | Subscription        | Customers | Churners | Churn Rate |
| --------------- | ------------------- | --------: | -------: | ---------: |
| Online Security | No                  |     3,498 |    1,461 |     41.77% |
| Online Security | Yes                 |     2,019 |      295 |     14.61% |
| Online Security | No internet service |     1,526 |      113 |      7.40% |
| Tech Support    | No                  |     3,473 |    1,446 |     41.64% |
| Tech Support    | Yes                 |     2,044 |      310 |     15.17% |
| Tech Support    | No internet service |     1,526 |      113 |      7.40% |

**Finding:** Customers without Online Security or Tech Support exhibit substantially higher historical churn rates than customers subscribed to these services.

The `No internet service` category represents customers who cannot subscribe to these add-ons and should be interpreted separately.

**Business relevance:** Add-on service subscriptions provide additional dimensions for understanding customer profiles and identifying groups that may warrant further investigation.

## 3. Consolidated Business Insights

The exploratory analysis identifies several notable patterns:

1. **Early lifecycle risk:** Customers with shorter tenure have considerably higher historical churn rates.
2. **Contract commitment:** Month-to-month customers exhibit substantially higher churn than customers with annual or biennial contracts.
3. **Billing characteristics:** Churned customers have higher average and median monthly charges.
4. **Payment behaviour:** Electronic check users exhibit notably higher historical churn.
5. **Service composition:** Fiber optic customers show higher historical churn than DSL customers, while customers without internet service show lower churn.
6. **Add-on subscriptions:** Online Security and Tech Support subscribers exhibit lower historical churn than non-subscribers.

These findings identify useful customer characteristics for subsequent predictive analysis, customer segmentation, and transparent retention prioritization.

## 4. Analytical Limitations

The findings must be interpreted within the limitations of the dataset and analysis:

- **Historical associations, not causation:** The observed relationships do not establish that any individual characteristic causes churn.
- **Static dataset:** The dataset represents customer-level historical observations and does not provide a reliable basis for forecasting churn within a future time window.
- **Potential feature interactions:** Relationships between tenure, contract type, charges, payment method, and service subscriptions may overlap.
- **Dataset representativeness:** The dataset represents a fictional California telecom customer population and should not be assumed to represent a specific telecom operator or the Pakistani market.
- **Descriptive analysis:** These comparisons are exploratory and do not establish statistical significance or independent effects.
- **Customer-level observations:** The analysis does not demonstrate the effectiveness of any retention campaign or intervention.

## 5. Conclusion

The exploratory analysis identified meaningful historical churn patterns across customer tenure, contract type, monthly charges, payment methods, internet service, and add-on subscriptions.

Customer tenure and contract type show particularly pronounced differences in historical churn rates. Billing characteristics and service subscriptions provide additional context for understanding customer behaviour.

These findings establish an analytical foundation for the next project stages: model explainability, customer segmentation where meaningful, and a transparent retention prioritization framework.

**Notebook:** `notebooks/04_exploratory_data_analysis.ipynb`  
**Report:** `docs/eda_findings.md`

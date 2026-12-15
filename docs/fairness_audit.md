Fairness Audit

1. Purpose
   This document records a descriptive fairness audit of the selected
   customer churn classification model. The audit examines whether model
   errors and classification outcomes differ across the available
   demographic attributes:

- Gender
- Senior Citizen status
  It also examines the intersection of these attributes. The purpose is to
  identify performance disparities that may warrant further
  investigation---not to certify the model as fair or unfair.

The audit uses the already selected Logistic Regression model, trained
using the Option A Total Charges domain-rule treatment. It does not
alter the model, its fitted parameters, or the selected evaluation
thresholds. 2. Model and evaluation context
The model was selected through training-partition cross-validation and
evaluated once on the held-out test partition.
Item Configuration
Model Logistic Regression

Data treatment Option A: replace missing
Total Charges with zero for
zero-tenure records, subject to the
domain validation rule

Regularization parameter C = 1.0

Class weighting None

Primary classification threshold 0.50

Alternative sensitivity threshold 0.35

Evaluation partition Untouched holdout test set

Holdout sample size 1,409

Holdout churners 374
Holdout non-churners 1,035
Gender and Senior Citizen status were excluded from the model's
predictor matrix and retained separately for audit purposes. Excluding
these attributes does not guarantee that predictions are independent of
them: other predictors may be correlated with demographic
characteristics or act as proxies.

The 0.50 threshold is the primary reporting threshold. The 0.35
threshold is included as a previously examined sensitivity scenario
based on training-partition out-of-fold analysis and a hypothetical
higher cost for missed churners. It is not presented as an empirically
established business-optimal threshold. 3. Methodology
The audit compares subgroup performance on the same held-out test
predictions at thresholds 0.50 and 0.35.

For each subgroup, the following metrics were calculated:

- Recall / True Positive Rate (TPR): proportion of actual churners
  correctly identified.
- False Positive Rate (FPR): proportion of actual non-churners
  incorrectly classified as churners.
- Precision: proportion of customers predicted to churn who
  actually churned.
- Actual churn rate: observed proportion of churners in the
  subgroup.
- Sample size: number of test records in the subgroup.
  Confusion-matrix counts use churn as the positive class. Recall and FPR
  are reported with 95% Wilson score confidence intervals. These intervals
  describe uncertainty in each subgroup rate; they are not, by themselves,
  formal tests of differences between groups.

The audit evaluates Gender and Senior Citizen separately and then
examines their four intersectional combinations. 4. Individual attribute analysis
4.1 Gender
Gender Threshold Sample Actual Recall FPR Precision
size churn rate  
 Female 0.50 687 28.09% 52.85% 11.54% 64.15%

Male 0.50 722 25.07% 61.88% 11.83% 63.64%

Female 0.35 687 28.09% 70.47% 19.64% 58.37%
Male 0.35 722 25.07% 72.93% 20.70% 54.10%
At threshold 0.50, male recall is approximately 9 percentage points
higher than female recall. The observed FPRs are very similar. At
threshold 0.35, recall improves for both groups and the recall gap
narrows, while FPR increases for both.

The Wilson intervals for recall overlap at both thresholds. This
descriptive comparison does not establish that the recall difference is
statistically significant. The similar FPR point estimates suggest no
substantial gender difference in this particular error rate in the
aggregated groups, but they do not establish equality across all
relevant outcomes.
4.2 Senior Citizen status
Senior Threshold Sample Actual Recall Recall 95% CI FPR FPR 95% CI Precision
Citizen size churn
rate  
 No 0.50 1,187 23.25% 55.43% 49.54--61.18% 10.10% 8.31--12.23% 62.45%

Yes 0.50 222 62.24% 62.24% 52.36--71.21% 23.39% 16.81--31.57% 67.78%

No 0.35 1,187 23.25% 68.12% 62.40--73.33% 17.23% 14.92--19.82% 54.49%
Yes 0.35 222 81.63% 81.63% 72.82--88.05% 41.94% 33.62--50.74% 60.61%
Senior-citizen customers have a substantially higher observed churn rate
in the test set (44.14% from the subgroup counts, compared with 23.25%
for non-senior customers). Their FPR is also higher at both thresholds:

- At 0.50: 23.39% for senior customers versus 10.10% for non-senior
  customers.
- At 0.35: 41.94% versus 17.23%.
  The alternative threshold increases recall among senior customers, but
  it also results in a particularly high FPR. This means a larger
  proportion of senior customers who did not churn are incorrectly flagged
  as potential churners.

The senior-citizen subgroup contains 222 records, including 98 actual
churners and 124 non-churners. Its confidence intervals are wider than
those for the non-senior group, reflecting the smaller denominators. The
observed disparity warrants investigation, but the audit alone cannot
explain its cause. 5. Intersectional analysis
Gender and Senior Citizen status were examined jointly to check whether
the aggregated results conceal differences between intersectional
groups.
5.1 Group composition
Gender Senior Sample size Churners Non-churners Actual churn
Citizen rate
Female No 569 138 431 24.25%

Female Yes 118 55 63 46.61%

Male No 618 138 480 22.33%
Male Yes 104 43 61 41.35%
The senior-citizen intersectional groups are comparatively small: 118
female senior customers and 104 male senior customers. Their rates
should therefore be interpreted cautiously.
5.2 Intersectional performance
Gender Senior Threshold Sample Churners Non-churners Recall Recall 95% CI FPR FPR 95% CI Precision
Citizen size  
 Female No 0.50 569 138 431 51.45% 43.2--59.6% 9.74% 7.3--12.9% 62.83%

Female No 0.35 569 138 431 67.39% 59.2--74.6% 16.71% 13.5--20.5% 56.36%

Female Yes 0.50 118 55 63 56.36% 43.3--68.6% 23.81% 15.0--35.6% 67.39%

Female Yes 0.35 118 55 63 78.18% 65.6--87.1% 39.68% 28.5--52.0% 63.24%

Male No 0.50 618 138 480 59.42% 51.1--67.3% 10.42% 8.0--13.5% 62.12%

Male No 0.35 618 138 480 68.84% 60.7--76.0% 17.71% 14.6--21.4% 52.78%

Male Yes 0.50 104 43 61 69.77% 54.9--81.4% 22.95% 14.2--34.9% 68.18%
Male Yes 0.35 104 43 61 86.05% 72.7--93.4% 44.26% 32.5--56.7% 57.81%
5.3 Interpretation
The intersectional results reinforce the elevated FPR observed among
senior-citizen customers:

- At threshold 0.50, female and male senior-citizen FPRs are 23.81%
  and 22.95%, respectively. The corresponding non-senior FPRs are
  9.74% and 10.42%.
- At threshold 0.35, senior-citizen FPRs rise to 39.68% for females
  and 44.26% for males. Non-senior FPRs are 16.71% and 17.71%.
- The higher senior-citizen FPR appears in both gender groups, rather
  than being confined to one gender.
- At threshold 0.50, recall is lower for female than male customers in
  both seniority groups. However, the senior intersectional groups
  have wide confidence intervals and small sample sizes.
- Lowering the threshold improves recall in all four intersectional
  groups, but also increases FPR in all four groups.
  These findings indicate that the threshold trade-off is not uniform
  across demographic subgroups. In particular, the alternative threshold
  produces a large increase in false positives among senior-citizen
  customers.

6. Overall findings
   The audit identifies the following descriptive patterns:
1. Gender: At the primary threshold, female recall is lower than
   male recall, while aggregated gender FPRs are similar. The recall
   intervals overlap, so the observed gap should not be treated as
   conclusive evidence of a statistically significant difference.
1. Senior Citizen status: Senior-citizen customers have higher
   observed FPRs than non-senior customers at both thresholds. Their
   actual churn prevalence is also higher in this test sample.
1. Intersectional groups: Elevated FPR among senior customers is
   visible for both female and male senior groups.
1. Threshold sensitivity: Moving from 0.50 to 0.35 increases recall
   but also increases FPR across all groups. The increase is
   particularly pronounced among senior-citizen customers.
1. Uncertainty: The senior and intersectional senior groups have
   smaller denominators and wider confidence intervals. Their point
   estimates are less precise.
   The most important audit finding is the consistently higher
   false-positive rate for senior-citizen customers. If model predictions
   were used to trigger retention outreach, this could result in more
   non-churning senior customers being incorrectly selected for
   intervention. The practical impact cannot be quantified without
   intervention capacity, customer impact, and campaign-cost information.
1. Limitations
   This is a descriptive subgroup performance audit, not a formal fairness
   certification.

- Dataset representativeness: The dataset is a static, fictional
  California telecom customer dataset. Results should not be
  generalized to a real operator, population, or market without
  external validation.
- Limited attributes: Only Gender and Senior Citizen status were
  available and examined. Other relevant characteristics and
  intersectional combinations were not assessed.
- Small subgroup sizes: The senior-citizen intersectional groups
  contain 118 and 104 records. Their estimates have relatively wide
  confidence intervals.
- No formal difference testing: Wilson intervals were calculated
  for individual subgroup rates. No formal hypothesis tests or
  confidence intervals for between-group differences were performed.
- No causal analysis: The audit cannot determine why the
  disparities occur or whether demographic attributes cause them.
- Potential proxy effects: Excluding demographic attributes from
  the model does not prevent correlated predictors from carrying
  related information.
- No intervention outcomes: The dataset does not show whether
  customers flagged by the model would respond to retention actions or
  whether interventions would benefit or disadvantage particular
  groups.
- Threshold selection: The 0.35 threshold is a sensitivity
  scenario based on a hypothetical cost ratio, not a threshold
  validated against real operational costs. The 0.50 threshold remains
  the primary reporting threshold.
- Single holdout sample: Subgroup estimates are based on one
  held-out test partition and may vary across samples.

8. Recommendations for further investigation
   Before operational deployment, the following work is recommended:
1. Validate subgroup performance on a larger, representative, and
   preferably more recent dataset.
1. Investigate why senior-citizen customers have higher FPRs, including
   calibration, feature distributions, data quality, and model-score
   distributions by subgroup.
1. Quantify uncertainty in between-group differences using suitable
   statistical procedures, rather than relying only on overlap of
   individual confidence intervals.
1. Evaluate probability calibration and, where appropriate, calibration
   differences across groups.
1. Assess the operational consequences of false positives, including
   outreach capacity, customer experience, and intervention costs.
1. Review whether alternative thresholds or decision policies are
   appropriate only after real business costs and stakeholder
   requirements are defined.
1. Repeat the audit periodically and monitor subgroup performance for
   changes over time.
   These recommendations are future investigation items. They do not
   justify changing the current model or its threshold based on the holdout
   results.
1. Conclusion
   The selected Logistic Regression model exhibits measurable subgroup
   differences in its holdout classification errors. The clearest pattern
   is a higher false-positive rate among senior-citizen customers, which
   persists across gender groups and becomes more pronounced at the 0.35
   sensitivity threshold.

The results should be treated as signals for further investigation, not
proof of discriminatory behavior or a definitive fairness judgment. The
primary threshold remains 0.50, and the holdout set must not be reused
for model selection or threshold tuning.

The audit is complete as a descriptive evaluation of the available
attributes and test sample. Further claims about fairness require
broader data, formal comparison methods, operational context, and
ongoing monitoring.

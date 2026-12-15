
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


NUMERIC_FEATURES = [
    "Tenure Months",
    "Monthly Charges",
    "Total Charges",
]

CATEGORICAL_FEATURES = [
    "Partner",
    "Dependents",
    "Phone Service",
    "Multiple Lines",
    "Internet Service",
    "Online Security",
    "Online Backup",
    "Device Protection",
    "Tech Support",
    "Streaming TV",
    "Streaming Movies",
    "Contract",
    "Paperless Billing",
    "Payment Method",
]


def apply_domain_rule(X):
    """
    Replace missing Total Charges with zero only for zero-tenure records.

    Returns:
        X_transformed: A copy of the input DataFrame.
        replacement_count: Number of values replaced.
    """
    required_columns = {"Tenure Months", "Total Charges"}

    if not required_columns.issubset(X.columns):
        raise ValueError(
            f"Missing required columns: {required_columns - set(X.columns)}"
        )

    X_transformed = X.copy()

    missing_charges = X_transformed["Total Charges"].isna()
    invalid_records = (
        missing_charges
        & X_transformed["Tenure Months"].ne(0)
    )

    if invalid_records.any():
        raise ValueError(
            "Missing Total Charges found for customers "
            "whose tenure is not zero."
        )

    replacement_count = int(missing_charges.sum())

    X_transformed.loc[missing_charges, "Total Charges"] = 0.0

    return X_transformed, replacement_count


def build_preprocessor(scale_numeric=False):
    """
    Construct a fresh preprocessing ColumnTransformer.

    Numeric:
        Median imputation, optional standard scaling.

    Categorical:
        Most-frequent imputation and one-hot encoding.
    """
    numeric_steps = [
        ("imputer", SimpleImputer(strategy="median")),
    ]

    if scale_numeric:
        numeric_steps.append(
            ("scaler", StandardScaler())
        )

    numeric_pipeline = Pipeline(steps=numeric_steps)

    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            (
                "encoder",
                OneHotEncoder(handle_unknown="ignore"),
            ),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("numeric", numeric_pipeline, NUMERIC_FEATURES),
            ("categorical", categorical_pipeline, CATEGORICAL_FEATURES),
        ]
    )

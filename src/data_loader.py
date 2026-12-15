
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split


# --------------------------------------------------
# Configuration
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT / "data" / "raw" / "Telco_customer_churn.xlsx"
)

SHEET_NAME = "Telco_Churn"
TEST_SIZE = 0.20
RANDOM_STATE = 42

TARGET = "Churn Value"
RECORD_ID = "CustomerID"

CANDIDATE_FEATURES = [
    "Partner",
    "Dependents",
    "Tenure Months",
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
    "Monthly Charges",
    "Total Charges",
]

AUDIT_ATTRIBUTES = ["Gender", "Senior Citizen"]

DESCRIPTIVE_FIELDS = [
    "Churn Reason",
    "Churn Score",
    "CLTV",
]

EXPECTED_COLUMNS = [
    "CustomerID", "Count", "Country", "State", "City", "Zip Code",
    "Lat Long", "Latitude", "Longitude", "Gender", "Senior Citizen",
    "Partner", "Dependents", "Tenure Months", "Phone Service",
    "Multiple Lines", "Internet Service", "Online Security",
    "Online Backup", "Device Protection", "Tech Support",
    "Streaming TV", "Streaming Movies", "Contract",
    "Paperless Billing", "Payment Method", "Monthly Charges",
    "Total Charges", "Churn Label", "Churn Value",
    "Churn Score", "CLTV", "Churn Reason",
]


# --------------------------------------------------
# Data loading and validation
# --------------------------------------------------

def load_raw_data(
    data_path: Path = DATA_PATH,
    sheet_name: str = SHEET_NAME,
) -> pd.DataFrame:

    if not data_path.exists():
        raise FileNotFoundError(f"Data not found: {data_path}")

    df = pd.read_excel(data_path, sheet_name=sheet_name)

    missing_columns = sorted(set(EXPECTED_COLUMNS) - set(df.columns))
    unexpected_columns = sorted(set(df.columns) - set(EXPECTED_COLUMNS))

    if missing_columns or unexpected_columns:
        raise ValueError(
            f"Schema mismatch. Missing: {missing_columns}; "
            f"Unexpected: {unexpected_columns}"
        )

    if df.shape != (7043, 33):
        raise ValueError(f"Unexpected dataset shape: {df.shape}")

    if set(df[TARGET].dropna().unique()) != {0, 1}:
        raise ValueError("Unexpected target values.")

    if df[TARGET].isna().any():
        raise ValueError("Target contains missing values.")

    if df[RECORD_ID].duplicated().any():
        raise ValueError("Duplicate CustomerID values detected.")

    return df


# --------------------------------------------------
# Analytical objects and normalization
# --------------------------------------------------

def prepare_analytical_data(df: pd.DataFrame) -> dict:

    df = df.copy(deep=True)

    y = df[TARGET].astype("int8").copy()

    record_ids = df[RECORD_ID].copy()

    audit_attributes = df[AUDIT_ATTRIBUTES].copy()

    descriptive_data = df[DESCRIPTIVE_FIELDS].copy()

    X = df[CANDIDATE_FEATURES].copy()

    # Normalize Total Charges while preserving missing values
    total_charges_original = X["Total Charges"].copy()

    total_charges_cleaned = (
        total_charges_original
        .astype("string")
        .str.strip()
        .replace("", pd.NA)
    )

    total_charges_numeric = pd.to_numeric(
        total_charges_cleaned,
        errors="coerce",
    )

    conversion_failures = (
        total_charges_cleaned.notna()
        & total_charges_numeric.isna()
    )

    if conversion_failures.any():
        raise ValueError(
            f"Unexpected Total Charges conversion failures: "
            f"{conversion_failures.sum()}"
        )

    X["Total Charges"] = total_charges_numeric

    # Alignment and leakage checks
    aligned_objects = [
        y,
        record_ids,
        audit_attributes,
        descriptive_data,
    ]

    if not all(X.index.equals(obj.index) for obj in aligned_objects):
        raise ValueError("Analytical objects are not index-aligned.")

    excluded_columns = {
        "Churn Value",
        "Churn Label",
        "Churn Score",
        "CLTV",
        "Churn Reason",
    }

    if excluded_columns.intersection(X.columns):
        raise ValueError("Target or excluded fields found in predictors.")

    return {
        "X": X,
        "y": y,
        "record_ids": record_ids,
        "audit_attributes": audit_attributes,
        "descriptive_data": descriptive_data,
    }


# --------------------------------------------------
# Stratified train/test split
# --------------------------------------------------

def split_modeling_data(
    analytical_data: dict,
    test_size: float = TEST_SIZE,
    random_state: int = RANDOM_STATE,
) -> dict:

    (
        X_train,
        X_test,
        y_train,
        y_test,
        ids_train,
        ids_test,
        audit_train,
        audit_test,
    ) = train_test_split(
        analytical_data["X"],
        analytical_data["y"],
        analytical_data["record_ids"],
        analytical_data["audit_attributes"],
        test_size=test_size,
        stratify=analytical_data["y"],
        random_state=random_state,
    )

    # Verify partition alignment
    if not (
        X_train.index.equals(y_train.index)
        and X_test.index.equals(y_test.index)
        and X_train.index.equals(audit_train.index)
        and X_test.index.equals(audit_test.index)
    ):
        raise ValueError("Train/test partition alignment failed.")

    if not set(ids_train).isdisjoint(set(ids_test)):
        raise ValueError("Record ID overlap detected between partitions.")

    return {
        "X_train": X_train,
        "X_test": X_test,
        "y_train": y_train,
        "y_test": y_test,
        "ids_train": ids_train,
        "ids_test": ids_test,
        "audit_train": audit_train,
        "audit_test": audit_test,
    }


# --------------------------------------------------
# Public entry point
# --------------------------------------------------

def load_modeling_data() -> dict:

    raw_data = load_raw_data()

    analytical_data = prepare_analytical_data(raw_data)

    partitions = split_modeling_data(analytical_data)

    return {
        **analytical_data,
        **partitions,
    }

from pathlib import Path

import pandas as pd

from src.data_loader import (
    load_raw_data,
    EXPECTED_COLUMNS,
)

from src.data_profiler import FINANCIAL_COLUMNS


PROJECT_ROOT = Path(__file__).resolve().parents[1]

OUTPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "credit_card_cleaned.csv"
)

REPORT_DIR = (
    PROJECT_ROOT
    / "reports"
    / "data_quality"
)

EDUCATION_MAPPING = {
    0: "Unknown",
    1: "Graduate School",
    2: "University",
    3: "High School",
    4: "Other",
    5: "Unknown",
    6: "Unknown",
}

MARRIAGE_MAPPING = {
    0: "Unknown",
    1: "Married",
    2: "Single",
    3: "Other",
}

REPAYMENT_COLUMNS = [
    "PAY_0",
    "PAY_2",
    "PAY_3",
    "PAY_4",
    "PAY_5",
    "PAY_6",
]

BILL_COLUMNS = [
    f"BILL_AMT{i}"
    for i in range(1, 7)
]

PAYMENT_COLUMNS = [
    f"PAY_AMT{i}"
    for i in range(1, 7)
]


def validate_source_data(df):
    """Validate essential source data requirements."""

    if df.empty:
        raise ValueError("Dataset is empty.")

    missing_columns = [
        column
        for column in EXPECTED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )
    non_numeric_columns = [
        column
        for column in EXPECTED_COLUMNS
        if not pd.api.types.is_numeric_dtype(df[column])
    ]

    if non_numeric_columns:
        raise ValueError(
            f"Non-numeric source columns: {non_numeric_columns}"
        )

    if df[EXPECTED_COLUMNS].isna().any().any():
        raise ValueError("Missing values detected.")
    if (df["ID"] <= 0).any():
        raise ValueError("Invalid client IDs detected.")

    if (df["AGE"] <= 0).any():
        raise ValueError("Invalid age values detected.")

    if df["ID"].duplicated().any():
        raise ValueError("Duplicate client IDs detected.")
    if (df["LIMIT_BAL"] <= 0).any():
        raise ValueError("Invalid credit limits detected.")

    if (df[PAYMENT_COLUMNS] < 0).any().any():
        raise ValueError("Negative payments detected.")

    if not df["default payment next month"].isin(
        [0, 1]
    ).all():
        raise ValueError("Invalid default outcomes.")

    if not df["SEX"].isin([1, 2]).all():
        raise ValueError("Invalid recorded sex codes.")

    if not df[REPAYMENT_COLUMNS].isin(
        range(-2, 10)
    ).all().all():
        raise ValueError("Unexpected repayment status codes.")


def add_quality_flags(df):
    """Add descriptive data quality flags."""

    df = df.copy()

    df["unknown_education_flag"] = (
        ~df["EDUCATION"].isin([1, 2, 3, 4])
    ).astype(int)

    df["unknown_marriage_flag"] = (
        ~df["MARRIAGE"].isin([1, 2, 3])
    ).astype(int)

    df["negative_bill_flag"] = (
        df[BILL_COLUMNS] < 0
    ).any(axis=1).astype(int)

    df["negative_bill_count"] = (
        df[BILL_COLUMNS] < 0
    ).sum(axis=1)

    return df


def clean_data(df):
    """Standardize categories while preserving source values."""

    validate_source_data(df)

    cleaned = df.copy(deep=True)

    cleaned["education_category"] = (
        cleaned["EDUCATION"]
        .map(EDUCATION_MAPPING)
        .fillna("Unknown")
    )

    cleaned["marriage_category"] = (
        cleaned["MARRIAGE"]
        .map(MARRIAGE_MAPPING)
        .fillna("Unknown")
    )

    cleaned = add_quality_flags(cleaned)

    return cleaned


def create_cleaning_summary(raw, cleaned):
    """Create an aggregate before-and-after quality report."""

    records = [
        {
            "metric": "Total records",
            "before": len(raw),
            "after": len(cleaned),
        },
        {
            "metric": "Total columns",
            "before": len(raw.columns),
            "after": len(cleaned.columns),
        },
        {
            "metric": "Missing values",
            "before": int(raw.isna().sum().sum()),
            "after": int(cleaned.isna().sum().sum()),
        },
        {
            "metric": "Duplicate IDs",
            "before": int(raw["ID"].duplicated().sum()),
            "after": int(cleaned["ID"].duplicated().sum()),
        },
        {
            "metric": "Unlabelled education categories",
            "before": int(
                (~raw["EDUCATION"].isin(
                    [1, 2, 3, 4]
                )).sum()
            ),
            "after": 0,
        },
        {
            "metric": "Unlabelled marriage categories",
            "before": int(
                (~raw["MARRIAGE"].isin(
                    [1, 2, 3]
                )).sum()
            ),
            "after": 0,
        },
        {
            "metric": "Negative billing entries",
            "before": int(
                (raw[BILL_COLUMNS] < 0).sum().sum()
            ),
            "after": int(
                (cleaned[BILL_COLUMNS] < 0).sum().sum()
            ),
        },
        {
            "metric": "Defaulted accounts",
            "before": int(
                raw["default payment next month"].sum()
            ),
            "after": int(
                cleaned["default payment next month"].sum()
            ),
        },
    ]

    return pd.DataFrame(records)


def main():
    raw = load_raw_data()

    cleaned = clean_data(raw)

    summary = create_cleaning_summary(raw, cleaned)

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    REPORT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    cleaned.to_csv(
        OUTPUT_PATH,
        index=False,
    )

    summary.to_csv(
        REPORT_DIR / "cleaning_summary.csv",
        index=False,
    )

    print("Data cleaning completed successfully.")
    print(f"Original shape: {raw.shape}")
    print(f"Cleaned shape: {cleaned.shape}")

    print("\nCleaning Summary")
    print(summary.to_string(index=False))

    print("\nCleaned dataset saved locally.")


if __name__ == "__main__":
    main()

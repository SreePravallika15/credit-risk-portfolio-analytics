from pathlib import Path

import pandas as pd

from src.data_loader import load_raw_data


PROJECT_ROOT = Path(__file__).resolve().parents[1]

REPORT_DIR = PROJECT_ROOT / "reports" / "data_quality"

FINANCIAL_COLUMNS = (
    ["LIMIT_BAL"]
    + [f"BILL_AMT{i}" for i in range(1, 7)]
    + [f"PAY_AMT{i}" for i in range(1, 7)]
)

CATEGORICAL_COLUMNS = [
    "SEX",
    "EDUCATION",
    "MARRIAGE",
    "PAY_0",
    "PAY_2",
    "PAY_3",
    "PAY_4",
    "PAY_5",
    "PAY_6",
    "default payment next month",
]


def profile_columns(df):
    """Generate column-level data quality statistics."""

    return pd.DataFrame({
        "column": df.columns,
        "data_type": df.dtypes.astype(str).values,
        "total_records": len(df),
        "missing_values": df.isna().sum().values,
        "missing_pct": (
            df.isna().mean() * 100
        ).round(2).values,
        "unique_values": df.nunique().values,
    })


def profile_categories(df):
    """Generate categorical value distributions."""

    records = []

    for column in CATEGORICAL_COLUMNS:

        counts = df[column].value_counts(
            dropna=False
        ).sort_index()

        for value, count in counts.items():

            records.append({
                "column": column,
                "value": value,
                "count": int(count),
                "percentage": round(
                    count / len(df) * 100, 4
                ),
            })

    return pd.DataFrame(records)


def profile_financial_values(df):
    """Summarize financial values and anomalies."""

    records = []

    for column in FINANCIAL_COLUMNS:

        values = df[column]

        records.append({
            "column": column,
            "minimum": values.min(),
            "maximum": values.max(),
            "mean": round(values.mean(), 2),
            "median": values.median(),
            "negative_count": int(
                (values < 0).sum()
            ),
            "zero_count": int(
                (values == 0).sum()
            ),
        })

    return pd.DataFrame(records)


def profile_outliers(df):
    """Identify potential financial outliers using IQR."""

    records = []

    for column in FINANCIAL_COLUMNS:

        values = df[column]

        q1 = values.quantile(0.25)
        q3 = values.quantile(0.75)

        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        mask = (
            (values < lower)
            | (values > upper)
        )

        count = int(mask.sum())

        records.append({
            "column": column,
            "q1": q1,
            "q3": q3,
            "iqr": iqr,
            "lower_bound": lower,
            "upper_bound": upper,
            "outlier_count": count,
            "outlier_pct": round(
                count / len(df) * 100, 4
            ),
        })

    return pd.DataFrame(records)


def generate_profiles(df):
    """Generate all data profiling reports."""

    if df.empty:
        raise ValueError("Dataset is empty.")

    return {
        "column_profile": profile_columns(df),
        "category_profile": profile_categories(df),
        "financial_profile": profile_financial_values(df),
        "outlier_profile": profile_outliers(df),
    }


def main():
    df = load_raw_data()

    profiles = generate_profiles(df)

    REPORT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    for name, report in profiles.items():

        path = REPORT_DIR / f"{name}.csv"

        report.to_csv(
            path,
            index=False,
        )

        print(f"Generated: {path.name}")

    print("\nDataset Summary")
    print("-" * 45)
    print(f"Records: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print(f"Missing values: {df.isna().sum().sum()}")
    print(f"Duplicate records: {df.duplicated().sum()}")

    print("\nFinancial Outlier Summary")
    print(
        profiles["outlier_profile"].to_string(
            index=False
        )
    )


if __name__ == "__main__":
    main()

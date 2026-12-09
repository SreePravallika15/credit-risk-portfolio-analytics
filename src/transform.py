import pandas as pd

from src.data_loader import load_raw_data


MONTH_MAPPING = [
    ("2005-09-01", "PAY_0", "BILL_AMT1", "PAY_AMT1"),
    ("2005-08-01", "PAY_2", "BILL_AMT2", "PAY_AMT2"),
    ("2005-07-01", "PAY_3", "BILL_AMT3", "PAY_AMT3"),
    ("2005-06-01", "PAY_4", "BILL_AMT4", "PAY_AMT4"),
    ("2005-05-01", "PAY_5", "BILL_AMT5", "PAY_AMT5"),
    ("2005-04-01", "PAY_6", "BILL_AMT6", "PAY_AMT6"),
]


def transform_data(df):
    """Transform wide-format data into relational tables."""

    if df.empty:
        raise ValueError("Input dataset is empty.")

    if df["ID"].isna().any():
        raise ValueError("Missing client IDs detected.")

    if df["ID"].duplicated().any():
        raise ValueError("Duplicate client IDs detected.")

    if not df["default payment next month"].isin([0, 1]).all():
        raise ValueError("Invalid default outcome detected.")

    # 1. Clients
    clients = df[
        ["ID", "SEX", "EDUCATION", "MARRIAGE", "AGE"]
    ].rename(
        columns={
            "ID": "client_id",
            "SEX": "sex",
            "EDUCATION": "education",
            "MARRIAGE": "marriage",
            "AGE": "age",
        }
    ).copy()

    # 2. Credit accounts
    accounts = pd.DataFrame({
        "account_id": df["ID"],
        "client_id": df["ID"],
        "credit_limit": df["LIMIT_BAL"],
    })

    billing_records = []
    repayment_records = []

    for month, status_col, bill_col, payment_col in MONTH_MAPPING:

        # 3. Monthly billing
        billing_records.append(
            pd.DataFrame({
                "account_id": df["ID"],
                "billing_month": pd.Timestamp(month).date(),
                "bill_amount": df[bill_col],
            })
        )

        # 4. Monthly repayments
        repayment_records.append(
            pd.DataFrame({
                "account_id": df["ID"],
                "repayment_month": pd.Timestamp(month).date(),
                "repayment_status": df[status_col],
                "payment_amount": df[payment_col],
            })
        )

    monthly_billing = pd.concat(
        billing_records,
        ignore_index=True,
    )

    monthly_repayments = pd.concat(
        repayment_records,
        ignore_index=True,
    )

    # 5. Observed default outcomes
    default_outcomes = pd.DataFrame({
        "account_id": df["ID"],
        "outcome_month": pd.Timestamp("2005-10-01").date(),
        "default_flag": df["default payment next month"],
    })

    return {
        "clients": clients,
        "credit_accounts": accounts,
        "monthly_billing": monthly_billing,
        "monthly_repayments": monthly_repayments,
        "default_outcomes": default_outcomes,
    }


def main():
    """Run the data transformation pipeline."""

    raw_data = load_raw_data()
    tables = transform_data(raw_data)

    print("Data transformation completed.")
    print("-" * 50)

    for table_name, table_data in tables.items():
        print(f"{table_name}: {len(table_data):,} records")

    total = sum(len(table) for table in tables.values())

    print("-" * 50)
    print(f"Total relational records: {total:,}")


if __name__ == "__main__":
    main()
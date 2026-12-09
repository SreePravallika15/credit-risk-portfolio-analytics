from datetime import date

import pytest

from src.transform import transform_data


def test_expected_tables(sample_data):
    tables = transform_data(sample_data)

    assert set(tables) == {
        "clients",
        "credit_accounts",
        "monthly_billing",
        "monthly_repayments",
        "default_outcomes",
    }


@pytest.mark.parametrize(
    "table_name,expected_count",
    [
        ("clients", 3),
        ("credit_accounts", 3),
        ("monthly_billing", 18),
        ("monthly_repayments", 18),
        ("default_outcomes", 3),
    ],
)
def test_table_record_counts(
    sample_data, table_name, expected_count
):
    tables = transform_data(sample_data)

    assert len(tables[table_name]) == expected_count


def test_total_record_count(sample_data):
    tables = transform_data(sample_data)

    assert sum(len(df) for df in tables.values()) == 45


def test_unique_client_ids(sample_data):
    tables = transform_data(sample_data)

    assert tables["clients"]["client_id"].is_unique


def test_unique_account_ids(sample_data):
    tables = transform_data(sample_data)

    assert tables["credit_accounts"]["account_id"].is_unique


def test_unique_billing_keys(sample_data):
    billing = transform_data(sample_data)["monthly_billing"]

    assert not billing.duplicated(
        ["account_id", "billing_month"]
    ).any()


def test_unique_repayment_keys(sample_data):
    repayments = transform_data(
        sample_data
    )["monthly_repayments"]

    assert not repayments.duplicated(
        ["account_id", "repayment_month"]
    ).any()


def test_duplicate_client_rejected(sample_data):
    sample_data.loc[1, "ID"] = sample_data.loc[0, "ID"]

    with pytest.raises(ValueError, match="Duplicate"):
        transform_data(sample_data)


def test_missing_client_rejected(sample_data):
    sample_data.loc[0, "ID"] = None

    with pytest.raises(ValueError, match="Missing"):
        transform_data(sample_data)


def test_invalid_default_rejected(sample_data):
    sample_data.loc[0, "default payment next month"] = 2

    with pytest.raises(ValueError, match="Invalid"):
        transform_data(sample_data)


def test_empty_dataset_rejected(sample_data):
    with pytest.raises(ValueError, match="empty"):
        transform_data(sample_data.iloc[0:0])


def test_billing_month_mapping(sample_data):
    billing = transform_data(sample_data)["monthly_billing"]

    record = billing[
        (billing["account_id"] == 1)
        & (billing["billing_month"] == date(2005, 9, 1))
    ]

    assert record["bill_amount"].iloc[0] == 5000


def test_repayment_month_mapping(sample_data):
    repayments = transform_data(
        sample_data
    )["monthly_repayments"]

    record = repayments[
        (repayments["account_id"] == 1)
        & (repayments["repayment_month"] == date(2005, 9, 1))
    ]

    assert record["payment_amount"].iloc[0] == 1000


def test_credit_limit_preserved(sample_data):
    accounts = transform_data(sample_data)["credit_accounts"]

    assert accounts["credit_limit"].tolist() == [
        100000,
        200000,
        300000,
    ]


def test_default_outcomes_preserved(sample_data):
    outcomes = transform_data(sample_data)["default_outcomes"]

    assert outcomes["default_flag"].tolist() == [0, 0, 1]


def test_default_outcome_month(sample_data):
    outcomes = transform_data(sample_data)["default_outcomes"]

    assert all(
        outcomes["outcome_month"] == date(2005, 10, 1)
    )


def test_account_client_relationship(sample_data):
    tables = transform_data(sample_data)

    assert tables["credit_accounts"]["client_id"].isin(
        tables["clients"]["client_id"]
    ).all()


@pytest.mark.parametrize(
    "table_name",
    [
        "monthly_billing",
        "monthly_repayments",
        "default_outcomes",
    ],
)
def test_no_orphan_records(sample_data, table_name):
    tables = transform_data(sample_data)

    assert tables[table_name]["account_id"].isin(
        tables["credit_accounts"]["account_id"]
    ).all()


def test_complete_billing_history(sample_data):
    billing = transform_data(sample_data)["monthly_billing"]

    assert (
        billing.groupby("account_id").size() == 6
    ).all()


def test_complete_repayment_history(sample_data):
    repayments = transform_data(
        sample_data
    )["monthly_repayments"]

    assert (
        repayments.groupby("account_id").size() == 6
    ).all()


def test_original_data_unchanged(sample_data):
    original = sample_data.copy(deep=True)

    transform_data(sample_data)

    assert sample_data.equals(original)

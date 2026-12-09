import pytest

from src.data_cleaner import (
    clean_data,
    validate_source_data,
    create_cleaning_summary,
)


def test_cleaning_preserves_records(sample_data):
    cleaned = clean_data(sample_data)

    assert len(cleaned) == len(sample_data)


def test_cleaned_column_count(sample_data):
    cleaned = clean_data(sample_data)

    assert cleaned.shape[1] == 31


def test_original_data_unchanged(sample_data):
    original = sample_data.copy(deep=True)

    clean_data(sample_data)

    assert sample_data.equals(original)


def test_original_columns_preserved(sample_data):
    cleaned = clean_data(sample_data)

    assert cleaned[sample_data.columns].equals(
        sample_data
    )


@pytest.mark.parametrize("code", [0, 5, 6])
def test_unknown_education_mapping(sample_data, code):
    sample_data.loc[0, "EDUCATION"] = code

    cleaned = clean_data(sample_data)

    assert cleaned.loc[0, "education_category"] == "Unknown"
    assert cleaned.loc[0, "unknown_education_flag"] == 1


@pytest.mark.parametrize(
    "code,label",
    [
        (1, "Graduate School"),
        (2, "University"),
        (3, "High School"),
        (4, "Other"),
    ],
)
def test_valid_education_mapping(sample_data, code, label):
    sample_data.loc[0, "EDUCATION"] = code

    cleaned = clean_data(sample_data)

    assert cleaned.loc[0, "education_category"] == label
    assert cleaned.loc[0, "unknown_education_flag"] == 0


def test_unknown_marriage_mapping(sample_data):
    sample_data.loc[0, "MARRIAGE"] = 0

    cleaned = clean_data(sample_data)

    assert cleaned.loc[0, "marriage_category"] == "Unknown"
    assert cleaned.loc[0, "unknown_marriage_flag"] == 1


def test_negative_bill_preserved(sample_data):
    sample_data.loc[0, "BILL_AMT1"] = -1000

    cleaned = clean_data(sample_data)

    assert cleaned.loc[0, "BILL_AMT1"] == -1000
    assert cleaned.loc[0, "negative_bill_flag"] == 1


def test_multiple_negative_bills(sample_data):
    sample_data.loc[0, "BILL_AMT1"] = -1000
    sample_data.loc[0, "BILL_AMT2"] = -500

    cleaned = clean_data(sample_data)

    assert cleaned.loc[0, "negative_bill_count"] == 2


def test_default_outcomes_preserved(sample_data):
    cleaned = clean_data(sample_data)

    assert cleaned["default payment next month"].equals(
        sample_data["default payment next month"]
    )


def test_empty_dataset_rejected(sample_data):
    with pytest.raises(ValueError, match="empty"):
        validate_source_data(sample_data.iloc[0:0])


def test_missing_columns_rejected(sample_data):
    invalid = sample_data.drop(columns=["LIMIT_BAL"])

    with pytest.raises(
        ValueError,
        match="Missing required columns",
    ):
        validate_source_data(invalid)


def test_missing_values_rejected(sample_data):
    sample_data.loc[0, "AGE"] = None

    with pytest.raises(ValueError, match="Missing values"):
        validate_source_data(sample_data)


def test_duplicate_ids_rejected(sample_data):
    sample_data.loc[1, "ID"] = sample_data.loc[0, "ID"]

    with pytest.raises(ValueError, match="Duplicate client"):
        validate_source_data(sample_data)


def test_non_numeric_values_rejected(sample_data):
    sample_data["AGE"] = sample_data["AGE"].astype(str)

    with pytest.raises(ValueError, match="Non-numeric"):
        validate_source_data(sample_data)


def test_invalid_client_id_rejected(sample_data):
    sample_data.loc[0, "ID"] = 0

    with pytest.raises(ValueError, match="Invalid client IDs"):
        validate_source_data(sample_data)


def test_invalid_age_rejected(sample_data):
    sample_data.loc[0, "AGE"] = -1

    with pytest.raises(ValueError, match="Invalid age"):
        validate_source_data(sample_data)


def test_invalid_credit_limit_rejected(sample_data):
    sample_data.loc[0, "LIMIT_BAL"] = 0

    with pytest.raises(ValueError, match="Invalid credit limits"):
        validate_source_data(sample_data)


def test_negative_payment_rejected(sample_data):
    sample_data.loc[0, "PAY_AMT1"] = -500

    with pytest.raises(ValueError, match="Negative payments"):
        validate_source_data(sample_data)


def test_invalid_default_rejected(sample_data):
    sample_data.loc[0, "default payment next month"] = 2

    with pytest.raises(ValueError, match="Invalid default"):
        validate_source_data(sample_data)


def test_invalid_sex_code_rejected(sample_data):
    sample_data.loc[0, "SEX"] = 9

    with pytest.raises(ValueError, match="Invalid recorded sex"):
        validate_source_data(sample_data)


def test_invalid_repayment_status_rejected(sample_data):
    sample_data.loc[0, "PAY_0"] = 99

    with pytest.raises(
        ValueError,
        match="Unexpected repayment status",
    ):
        validate_source_data(sample_data)


def test_cleaning_summary(sample_data):
    cleaned = clean_data(sample_data)

    summary = create_cleaning_summary(
        sample_data,
        cleaned,
    )

    assert set(summary.columns) == {
        "metric",
        "before",
        "after",
    }

    assert len(summary) == 8


def test_summary_preserves_default_count(sample_data):
    cleaned = clean_data(sample_data)

    summary = create_cleaning_summary(
        sample_data,
        cleaned,
    )

    defaults = summary[
        summary["metric"] == "Defaulted accounts"
    ]

    assert defaults["before"].iloc[0] == 1
    assert defaults["after"].iloc[0] == 1

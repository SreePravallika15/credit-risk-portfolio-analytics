import pytest

from src.data_profiler import (
    FINANCIAL_COLUMNS,
    CATEGORICAL_COLUMNS,
    profile_columns,
    profile_categories,
    profile_financial_values,
    profile_outliers,
    generate_profiles,
)


def test_column_profile(sample_data):
    result = profile_columns(sample_data)

    assert len(result) == 25


def test_column_profile_missing_values(sample_data):
    result = profile_columns(sample_data)

    assert result["missing_values"].sum() == 0


def test_column_profile_record_counts(sample_data):
    result = profile_columns(sample_data)

    assert (result["total_records"] == 3).all()


def test_column_profile_detects_missing(sample_data):
    sample_data.loc[0, "AGE"] = None

    result = profile_columns(sample_data)

    age = result[result["column"] == "AGE"]

    assert age["missing_values"].iloc[0] == 1


def test_category_profile(sample_data):
    result = profile_categories(sample_data)

    assert set(result["column"]) == set(
        CATEGORICAL_COLUMNS
    )


def test_category_counts(sample_data):
    result = profile_categories(sample_data)

    totals = result.groupby("column")["count"].sum()

    assert (totals == len(sample_data)).all()


def test_category_percentages(sample_data):
    result = profile_categories(sample_data)

    percentages = result.groupby(
        "column"
    )["percentage"].sum()

    for percentage in percentages:
        assert percentage == pytest.approx(
            100, abs=0.001
        )


def test_financial_profile(sample_data):
    result = profile_financial_values(sample_data)

    assert len(result) == len(FINANCIAL_COLUMNS)


def test_negative_bill_detection(sample_data):
    sample_data.loc[0, "BILL_AMT1"] = -500

    result = profile_financial_values(sample_data)

    bill = result[result["column"] == "BILL_AMT1"]

    assert bill["negative_count"].iloc[0] == 1


def test_zero_payment_detection(sample_data):
    sample_data.loc[0, "PAY_AMT1"] = 0

    result = profile_financial_values(sample_data)

    payment = result[result["column"] == "PAY_AMT1"]

    assert payment["zero_count"].iloc[0] == 1


def test_outlier_profile(sample_data):
    result = profile_outliers(sample_data)

    assert len(result) == len(FINANCIAL_COLUMNS)


def test_iqr_outlier_detection(sample_data):
    expanded = sample_data.loc[
        sample_data.index.repeat(4)
    ].reset_index(drop=True)

    expanded["PAY_AMT1"] = 1000
    expanded.loc[0, "PAY_AMT1"] = 100000

    result = profile_outliers(expanded)

    payment = result[result["column"] == "PAY_AMT1"]

    assert payment["outlier_count"].iloc[0] == 1


def test_generate_all_profiles(sample_data):
    profiles = generate_profiles(sample_data)

    assert set(profiles) == {
        "column_profile",
        "category_profile",
        "financial_profile",
        "outlier_profile",
    }


def test_empty_profile_rejected(sample_data):
    with pytest.raises(ValueError, match="empty"):
        generate_profiles(sample_data.iloc[0:0])


def test_profiling_preserves_source(sample_data):
    original = sample_data.copy(deep=True)

    generate_profiles(sample_data)

    assert sample_data.equals(original)

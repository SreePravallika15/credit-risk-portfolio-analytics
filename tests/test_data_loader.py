from unittest.mock import patch

import pandas as pd
import pytest

from src.data_loader import (
    load_raw_data,
    EXPECTED_COLUMNS,
)


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_raw_data(tmp_path / "missing.xls")


def test_successful_loading(tmp_path, sample_data):
    path = tmp_path / "sample.xls"
    path.touch()

    with patch(
        "src.data_loader.pd.read_excel",
        return_value=sample_data,
    ):
        result = load_raw_data(path)

    assert result.shape == (3, 25)


def test_empty_dataset(tmp_path):
    path = tmp_path / "empty.xls"
    path.touch()

    with patch(
        "src.data_loader.pd.read_excel",
        return_value=pd.DataFrame(),
    ):
        with pytest.raises(ValueError, match="empty"):
            load_raw_data(path)


def test_missing_required_column(tmp_path, sample_data):
    path = tmp_path / "invalid.xls"
    path.touch()

    invalid_data = sample_data.drop(columns=["ID"])

    with patch(
        "src.data_loader.pd.read_excel",
        return_value=invalid_data,
    ):
        with pytest.raises(
            ValueError,
            match="Missing required columns",
        ):
            load_raw_data(path)


def test_column_order(tmp_path, sample_data):
    path = tmp_path / "sample.xls"
    path.touch()

    reversed_data = sample_data[
        list(reversed(EXPECTED_COLUMNS))
    ]

    with patch(
        "src.data_loader.pd.read_excel",
        return_value=reversed_data,
    ):
        result = load_raw_data(path)

    assert result.columns.tolist() == EXPECTED_COLUMNS

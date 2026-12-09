from unittest.mock import MagicMock, patch

import pandas as pd
import pytest

from src.ingest import (
    ingest_data,
    get_record_counts,
    INSERT_ORDER,
)
from src.transform import transform_data


@pytest.fixture
def mock_database():
    engine = MagicMock()
    connection = MagicMock()

    engine.begin.return_value.__enter__.return_value = (
        connection
    )

    engine.begin.return_value.__exit__.return_value = False

    return engine, connection


def test_get_record_counts(mock_database):
    _, connection = mock_database

    connection.execute.return_value.scalar_one.side_effect = [
        3, 3, 18, 18, 3
    ]

    counts = get_record_counts(connection)

    assert counts == {
        "clients": 3,
        "credit_accounts": 3,
        "monthly_billing": 18,
        "monthly_repayments": 18,
        "default_outcomes": 3,
    }


def test_successful_ingestion(
    sample_data,
    mock_database,
):
    engine, _ = mock_database
    tables = transform_data(sample_data)

    empty = {
        name: 0 for name in INSERT_ORDER
    }

    expected = {
        name: len(tables[name])
        for name in INSERT_ORDER
    }

    with patch(
        "src.ingest.get_record_counts",
        side_effect=[empty, expected],
    ):
        with patch.object(pd.DataFrame, "to_sql") as mock_insert:

            result = ingest_data(engine, tables)

            assert mock_insert.call_count == 5

    assert result == expected


def test_prevent_duplicate_ingestion(
    sample_data,
    mock_database,
):
    engine, _ = mock_database
    tables = transform_data(sample_data)

    existing = {
        name: 3 for name in INSERT_ORDER
    }

    with patch(
        "src.ingest.get_record_counts",
        return_value=existing,
    ):
        with patch.object(pd.DataFrame, "to_sql") as mock_insert:

            with pytest.raises(
                RuntimeError,
                match="already contain records",
            ):
                ingest_data(engine, tables)

            mock_insert.assert_not_called()


def test_record_count_mismatch(
    sample_data,
    mock_database,
):
    engine, _ = mock_database
    tables = transform_data(sample_data)

    empty = {
        name: 0 for name in INSERT_ORDER
    }

    with patch(
        "src.ingest.get_record_counts",
        side_effect=[empty, empty],
    ):
        with patch.object(pd.DataFrame, "to_sql"):

            with pytest.raises(
                ValueError,
                match="record counts",
            ):
                ingest_data(engine, tables)


def test_foreign_key_insertion_order(
    sample_data,
    mock_database,
):
    engine, _ = mock_database
    tables = transform_data(sample_data)

    empty = {
        name: 0 for name in INSERT_ORDER
    }

    expected = {
        name: len(tables[name])
        for name in INSERT_ORDER
    }

    with patch(
        "src.ingest.get_record_counts",
        side_effect=[empty, expected],
    ):
        with patch.object(pd.DataFrame, "to_sql") as mock_insert:

            ingest_data(engine, tables)

            inserted_tables = [
                call.kwargs["name"]
                for call in mock_insert.call_args_list
            ]

    assert inserted_tables == INSERT_ORDER


def test_ingestion_error_propagation(
    sample_data,
    mock_database,
):
    engine, _ = mock_database
    tables = transform_data(sample_data)

    empty = {
        name: 0 for name in INSERT_ORDER
    }

    with patch(
        "src.ingest.get_record_counts",
        return_value=empty,
    ):
        with patch.object(
            pd.DataFrame,
            "to_sql",
            side_effect=RuntimeError("Insertion failed"),
        ):
            with pytest.raises(
                RuntimeError,
                match="Insertion failed",
            ):
                ingest_data(engine, tables)

    exit_args = (
        engine.begin.return_value.__exit__.call_args.args
    )

    assert exit_args[0] is RuntimeError

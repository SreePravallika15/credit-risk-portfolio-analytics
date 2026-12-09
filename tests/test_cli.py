from unittest.mock import MagicMock, patch

import pytest

from src.data_loader import main as loader_main
from src.transform import main as transform_main
from src.ingest import main as ingest_main


def test_data_loader_cli(sample_data, capsys):

    with patch(
        "src.data_loader.load_raw_data",
        return_value=sample_data,
    ):
        loader_main()

    output = capsys.readouterr().out

    assert "Dataset loaded successfully" in output
    assert "Records: 3" in output
    assert "Columns: 25" in output


def test_transform_cli(sample_data, capsys):

    with patch(
        "src.transform.load_raw_data",
        return_value=sample_data,
    ):
        transform_main()

    output = capsys.readouterr().out

    assert "Data transformation completed" in output
    assert "Total relational records: 45" in output


def test_ingest_cli(sample_data, capsys):

    mock_engine = MagicMock()

    expected_counts = {
        "clients": 3,
        "credit_accounts": 3,
        "monthly_billing": 18,
        "monthly_repayments": 18,
        "default_outcomes": 3,
    }

    with patch(
        "src.ingest.load_raw_data",
        return_value=sample_data,
    ), patch(
        "src.ingest.get_engine",
        return_value=mock_engine,
    ), patch(
        "src.ingest.ingest_data",
        return_value=expected_counts,
    ):
        ingest_main()

    output = capsys.readouterr().out

    assert "Database ingestion summary" in output
    assert "Total records: 45" in output

    mock_engine.dispose.assert_called_once()


def test_ingest_cli_disposes_engine_on_error(sample_data):

    mock_engine = MagicMock()

    with patch(
        "src.ingest.load_raw_data",
        return_value=sample_data,
    ), patch(
        "src.ingest.get_engine",
        return_value=mock_engine,
    ), patch(
        "src.ingest.ingest_data",
        side_effect=RuntimeError("Ingestion failed"),
    ):
        with pytest.raises(
            RuntimeError,
            match="Ingestion failed",
        ):
            ingest_main()

    mock_engine.dispose.assert_called_once()

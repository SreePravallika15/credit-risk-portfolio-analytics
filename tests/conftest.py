import pandas as pd
import pytest

from src.data_loader import EXPECTED_COLUMNS


@pytest.fixture
def sample_data():
    """Create synthetic credit card records for testing."""

    records = []

    for client_id in range(1, 4):
        record = {
            column: 0
            for column in EXPECTED_COLUMNS
        }

        record.update({
            "ID": client_id,
            "LIMIT_BAL": 100000 * client_id,
            "SEX": 1,
            "EDUCATION": 2,
            "MARRIAGE": 1,
            "AGE": 25 + client_id,
            "default payment next month": (
                1 if client_id == 3 else 0
            ),
        })

        for month in range(1, 7):
            record[f"BILL_AMT{month}"] = 5000 * month
            record[f"PAY_AMT{month}"] = 1000 * month

        records.append(record)

    return pd.DataFrame(
        records,
        columns=EXPECTED_COLUMNS,
    )

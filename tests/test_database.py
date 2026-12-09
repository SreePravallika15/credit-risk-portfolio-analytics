from unittest.mock import patch

import pytest

from src.database import get_engine


@pytest.fixture
def database_environment(monkeypatch):
    """Configure synthetic database credentials."""

    variables = {
        "DB_HOST": "127.0.0.1",
        "DB_PORT": "3306",
        "DB_NAME": "test_credit_risk",
        "DB_USER": "test_user",
        "DB_PASSWORD": "example_password",
    }

    for key, value in variables.items():
        monkeypatch.setenv(key, value)

    return variables


def test_engine_creation(database_environment):
    with patch("src.database.create_engine") as mock_engine:

        get_engine()

        mock_engine.assert_called_once()


def test_database_configuration(database_environment):
    with patch("src.database.create_engine") as mock_engine:

        get_engine()

        url = mock_engine.call_args.args[0]

        assert url.host == "127.0.0.1"
        assert url.port == 3306
        assert url.database == "test_credit_risk"
        assert url.username == "test_user"
        assert url.drivername == "mysql+pymysql"


@pytest.mark.parametrize(
    "variable",
    [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
    ],
)
def test_missing_environment_variable(
    database_environment,
    monkeypatch,
    variable,
):
    monkeypatch.delenv(variable, raising=False)

    with pytest.raises(
        ValueError,
        match=variable,
    ):
        get_engine()


def test_invalid_port(
    database_environment,
    monkeypatch,
):
    monkeypatch.setenv("DB_PORT", "invalid")

    with pytest.raises(ValueError):
        get_engine()


def test_connection_health_check(database_environment):
    with patch("src.database.create_engine") as mock_engine:

        get_engine()

        assert (
            mock_engine.call_args.kwargs["pool_pre_ping"]
            is True
        )

from sqlalchemy import text

from src.database import get_engine
from src.data_loader import load_raw_data
from src.transform import transform_data


INSERT_ORDER = [
    "clients",
    "credit_accounts",
    "monthly_billing",
    "monthly_repayments",
    "default_outcomes",
]

CHUNK_SIZE = 1000


def get_record_counts(connection):
    """Return the number of records in each database table."""

    return {
        table: connection.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        ).scalar_one()
        for table in INSERT_ORDER
    }


def ingest_data(engine, tables):
    """Load relational datasets in a single transaction."""

    expected_counts = {
        table: len(tables[table])
        for table in INSERT_ORDER
    }

    with engine.begin() as connection:

        existing_counts = get_record_counts(connection)

        if any(existing_counts.values()):
            raise RuntimeError(
                "Database tables already contain records. "
                "Ingestion stopped to prevent duplicates."
            )

        print("Transaction started.")
        print("-" * 50)

        for table_name in INSERT_ORDER:

            df = tables[table_name]

            df.to_sql(
                name=table_name,
                con=connection,
                if_exists="append",
                index=False,
                chunksize=CHUNK_SIZE,
                method="multi",
            )

            print(
                f"Loaded {len(df):,} records "
                f"into {table_name}"
            )

        actual_counts = get_record_counts(connection)

        if actual_counts != expected_counts:
            raise ValueError(
                "Database record counts do not match "
                "the transformed dataset."
            )

        print("-" * 50)
        print("Record count validation passed.")

    print("Transaction committed successfully.")

    return actual_counts


def main():
    """Execute the end-to-end ingestion pipeline."""

    raw_data = load_raw_data()
    tables = transform_data(raw_data)
    engine = get_engine()

    try:
        counts = ingest_data(engine, tables)

        print("\nDatabase ingestion summary")
        print("-" * 50)

        for table, count in counts.items():
            print(f"{table}: {count:,}")

        print("-" * 50)
        print(f"Total records: {sum(counts.values()):,}")

    finally:
        engine.dispose()


if __name__ == "__main__":
    main()

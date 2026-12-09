# Database Setup and Data Ingestion

## Overview

The Credit Risk Portfolio Analytics project uses MySQL
and Python to construct a normalized relational database
from historical credit card records.

## Prerequisites

- Python 3.12
- MySQL Community Server
- Python virtual environment
- Dependencies installed from requirements.txt
- Original UCI dataset

## Database Configuration

1. Create a MySQL database named credit_risk_db.
2. Create a dedicated local database user.
3. Grant only the project-specific privileges required.
4. Copy .env.example to .env.
5. Configure the actual credentials locally.

Never commit the .env file or database credentials.

## Schema Creation

Execute the relational schema:

    mysql -h 127.0.0.1 -u credit_risk_user -p credit_risk_db < sql/01_create_schema.sql

## Data Preparation

Place the original dataset at:

    data/raw/credit_card_default.xls

Verify the data loader:

    python -m src.data_loader

Verify the relational transformation:

    python -m src.transform

## Data Ingestion

Execute:

    python -m src.ingest

The ingestion pipeline:

- Loads and validates the original dataset.
- Transforms wide-format data into relational tables.
- Inserts records in batches.
- Respects foreign key dependencies.
- Uses transactional ingestion.
- Reconciles expected and actual record counts.
- Rejects ingestion into populated tables.

## Analytical Views

Execute the view creation script using an authorized
database administrator account:

    mysql -u root -p credit_risk_db < sql/02_create_views.sql

CREATE OR REPLACE VIEW requires DROP privileges.
The application account intentionally does not have
unrestricted DROP permissions.

## Database Validation

Execute:

    mysql -h 127.0.0.1 -u credit_risk_user -p credit_risk_db < sql/03_validate_database.sql

## Verified Database Results

| Table | Records |
|---|---:|
| clients | 30,000 |
| credit_accounts | 30,000 |
| monthly_billing | 180,000 |
| monthly_repayments | 180,000 |
| default_outcomes | 30,000 |
| Total | 450,000 |

## Verified Data Integrity

- Duplicate transformed keys: 0
- Orphan accounts: 0
- Orphan billing records: 0
- Orphan repayment records: 0
- Orphan default outcomes: 0
- Incomplete billing histories: 0
- Incomplete repayment histories: 0
- Missing default outcomes: 0
- Invalid default outcomes: 0

## Historical Portfolio Metrics

- Total credit accounts: 30,000
- Defaulted accounts: 6,636
- Non-defaulted accounts: 23,364
- Historical default rate: 22.12%
- Total assigned credit limit: NT$5,024,529,680
- Average assigned credit limit: NT$167,484.32

## Automated Testing

Run:

    python -m pytest -v

Measure coverage:

    python -m pytest --cov=src --cov-report=term-missing

Tests use synthetic fixtures and mocked database
connections to avoid modifying the populated database.

Actual MySQL ingestion and SQL validation have also
been executed successfully. Transaction rollback is
not yet independently verified against a live test
database.

## Security and Data Governance

- Dedicated database account.
- Project-specific database permissions.
- Environment-based credential management.
- Raw data excluded from Git.
- Synthetic test fixtures.
- Documented dataset provenance and licensing.
- Educational and offline analytical use only.

## Limitations

The source dataset represents historical Taiwanese
credit card clients in 2005. Results must not be
interpreted as representative of current Canadian
credit portfolios or used for actual lending decisions.

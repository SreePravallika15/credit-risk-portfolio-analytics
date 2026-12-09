# Relational Database Architecture

## Overview

The original dataset contains 30,000 client records in a
wide-format Excel file with 25 columns.

The relational database separates client information,
credit accounts, monthly billing, monthly repayments and
observed default outcomes into five related tables.

## Entity-Relationship Diagram

```mermaid
erDiagram
    CLIENTS ||--|| CREDIT_ACCOUNTS : holds
    CREDIT_ACCOUNTS ||--o{ MONTHLY_BILLING : records
    CREDIT_ACCOUNTS ||--o{ MONTHLY_REPAYMENTS : tracks
    CREDIT_ACCOUNTS ||--|| DEFAULT_OUTCOMES : has

    CLIENTS {
        INT client_id PK
        SMALLINT sex
        SMALLINT education
        SMALLINT marriage
        SMALLINT age
    }

    CREDIT_ACCOUNTS {
        INT account_id PK
        INT client_id FK
        DECIMAL credit_limit
    }

    MONTHLY_BILLING {
        INT account_id PK, FK
        DATE billing_month PK
        DECIMAL bill_amount
    }

    MONTHLY_REPAYMENTS {
        INT account_id PK, FK
        DATE repayment_month PK
        SMALLINT repayment_status
        DECIMAL payment_amount
    }

    DEFAULT_OUTCOMES {
        INT account_id PK, FK
        DATE outcome_month
        TINYINT default_flag
    }
```

## Expected Record Counts

| Table | Expected Records |
|---|---:|
| clients | 30,000 |
| credit_accounts | 30,000 |
| monthly_billing | 180,000 |
| monthly_repayments | 180,000 |
| default_outcomes | 30,000 |
| Total | 450,000 |

## Design Decisions

- Primary keys enforce record uniqueness.
- Foreign keys maintain referential integrity.
- Composite keys prevent duplicate account-month records.
- DECIMAL data types preserve financial precision.
- Monthly columns are transformed from wide to long format.
- The observed dataset contains one credit account per client.
- Account identifiers are derived from the original client IDs.
- All financial amounts are recorded in New Taiwan Dollars.
- Demographic fields are retained for descriptive analysis
  and fairness evaluation.
- Database credentials are stored outside version control.
- The database is intended for offline educational analysis.

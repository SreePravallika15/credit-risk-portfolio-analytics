# Data Dictionary

## Dataset Overview

- Dataset: Default of Credit Card Clients
- Source: UCI Machine Learning Repository
- Author: I-Cheng Yeh
- Records: 30,000
- Columns: 25
- Features: 23
- Identifier: ID
- Target: default payment next month
- Geographic coverage: Taiwan
- Historical period: April–September 2005
- Currency: New Taiwan Dollar (NTD)
- License: CC BY 4.0
- DOI: https://doi.org/10.24432/C55S3H

## Variable Definitions

| Column | Data Type | Description |
|---|---|---|
| ID | Integer | Unique client identifier |
| LIMIT_BAL | Numeric | Assigned credit limit |
| SEX | Categorical | Recorded gender |
| EDUCATION | Categorical | Education category |
| MARRIAGE | Categorical | Marital status |
| AGE | Integer | Age in years |
| PAY_0 | Ordinal | September repayment status |
| PAY_2 | Ordinal | August repayment status |
| PAY_3 | Ordinal | July repayment status |
| PAY_4 | Ordinal | June repayment status |
| PAY_5 | Ordinal | May repayment status |
| PAY_6 | Ordinal | April repayment status |
| BILL_AMT1 | Numeric | September bill amount |
| BILL_AMT2 | Numeric | August bill amount |
| BILL_AMT3 | Numeric | July bill amount |
| BILL_AMT4 | Numeric | June bill amount |
| BILL_AMT5 | Numeric | May bill amount |
| BILL_AMT6 | Numeric | April bill amount |
| PAY_AMT1 | Numeric | September payment amount |
| PAY_AMT2 | Numeric | August payment amount |
| PAY_AMT3 | Numeric | July payment amount |
| PAY_AMT4 | Numeric | June payment amount |
| PAY_AMT5 | Numeric | May payment amount |
| PAY_AMT6 | Numeric | April payment amount |
| default payment next month | Binary | 1 = Default, 0 = Non-default |

## Data Governance

- Preserve the original dataset without modification.
- Store raw and processed data separately.
- Document all data transformations.
- Investigate undocumented category values.
- Exclude client identifiers from predictive features.
- Restrict demographic attributes to appropriate descriptive
  and fairness assessments.
- Exclude raw datasets from Git version control.

## Limitations

The dataset represents historical credit card clients in Taiwan
and may not generalize to modern Canadian financial institutions.

This project is intended for educational and portfolio purposes,
not production lending or automated credit decisions.

## Citation

Yeh, I. (2009). Default of Credit Card Clients.
UCI Machine Learning Repository.
https://doi.org/10.24432/C55S3H

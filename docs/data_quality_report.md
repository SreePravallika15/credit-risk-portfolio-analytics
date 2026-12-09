# Data Quality and Cleaning Report

## User Story

US-03: Data Cleaning and Quality Validation

## Objective

Develop a reproducible data profiling, validation and cleaning
pipeline that improves analytical consistency while preserving
the original historical credit card records.

## Initial Dataset Assessment

| Metric | Result |
|---|---:|
| Total records | 30,000 |
| Original columns | 25 |
| Missing values | 0 |
| Duplicate IDs | 0 |
| Duplicate records | 0 |
| Historical default rate | 22.12% |

## Data Quality Issues Identified

| Issue | Observed Count | Treatment |
|---|---:|---|
| Undocumented education codes | 345 | Label as Unknown |
| Undocumented marriage codes | 54 | Label as Unknown |
| Negative billing entries | 3,932 | Preserve and flag |
| Accounts with negative billing balances | 1,930 | Preserve and flag |
| Negative payment amounts | 0 | Reject if detected |
| Non-positive credit limits | 0 | Reject if detected |
| Financial outliers | Variable-specific | Preserve and report |

## Category Standardization

Education codes 0, 5 and 6 are labelled Unknown.

Marriage code 0 is labelled Unknown.

Original numerical category codes remain unchanged.

Unknown labels indicate unavailable or undocumented
category definitions, not recovered information.

## Repayment Status

Original repayment status codes are retained.

Observed values range from -2 to 8 across six months.

Ambiguous status codes are not automatically replaced
or assigned unsupported meanings.

## Financial Outlier Analysis

Potential statistical outliers are identified using
the interquartile range method.

Lower bound = Q1 - 1.5 * IQR

Upper bound = Q3 + 1.5 * IQR

| Variable | IQR Outliers | Percentage |
|---|---:|---:|
| Credit limit | 167 | 0.56% |
| September billing | 2,400 | 8.00% |
| August billing | 2,395 | 7.98% |
| July billing | 2,469 | 8.23% |
| June billing | 2,622 | 8.74% |
| May billing | 2,725 | 9.08% |
| April billing | 2,693 | 8.98% |
| September payment | 2,745 | 9.15% |
| August payment | 2,714 | 9.05% |
| July payment | 2,598 | 8.66% |
| June payment | 2,994 | 9.98% |
| May payment | 2,945 | 9.82% |
| April payment | 2,958 | 9.86% |

Outlier counts represent observations within individual
variables and must not be interpreted as unique accounts.

Outliers are documented rather than automatically removed
or capped. Extreme financial values may contain meaningful
information.

Full-dataset IQR thresholds are descriptive statistics
and are not used to fit predictive preprocessing steps.

## Validation Rules

The cleaning pipeline checks:

- Required source columns
- Numeric data types
- Missing values
- Positive client identifiers
- Positive age values
- Unique client identifiers
- Positive credit limits
- Non-negative payment amounts
- Valid binary default outcomes
- Recorded sex codes
- Repayment status code ranges

## Derived Analytical Columns

Six additional columns are generated:

- education_category
- marriage_category
- unknown_education_flag
- unknown_marriage_flag
- negative_bill_flag
- negative_bill_count

## Before-and-After Comparison

| Metric | Before | After |
|---|---:|---:|
| Records | 30,000 | 30,000 |
| Columns | 25 | 31 |
| Missing values | 0 | 0 |
| Duplicate IDs | 0 | 0 |
| Unlabelled education categories | 345 | 0 |
| Unlabelled marriage categories | 54 | 0 |
| Negative billing entries | 3,932 | 3,932 |
| Defaulted accounts | 6,636 | 6,636 |

## Data Preservation

- All 30,000 source records retained.
- All 25 original columns preserved.
- All original financial values preserved.
- Historical default rate unchanged at 22.12%.
- Original Excel dataset not modified.
- Existing MySQL database not modified.
- Raw and processed datasets excluded from Git.

## Execution Instructions

Generate profiling reports:

    python -m src.data_profiler

Generate cleaned analytical dataset:

    python -m src.data_cleaner

Execute automated tests:

    python -m pytest -v

Measure statement coverage:

    python -m pytest --cov=src --cov-report=term-missing

## Generated Reports

- reports/data_quality/column_profile.csv
- reports/data_quality/category_profile.csv
- reports/data_quality/financial_profile.csv
- reports/data_quality/outlier_profile.csv
- reports/data_quality/cleaning_summary.csv

## Limitations and Responsible Use

The historical dataset represents Taiwanese credit card
clients in 2005.

Statistical outliers are not necessarily data errors.

Unknown demographic categories remain unknown.

Demographic attributes are restricted to appropriate
descriptive and fairness assessments.

The project is intended for educational portfolio analysis,
not actual credit decisions.

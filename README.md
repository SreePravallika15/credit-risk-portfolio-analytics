# Credit Risk Portfolio Analytics

## Project Overview

An end-to-end credit risk analytics project demonstrating
data engineering, statistical analysis, business intelligence,
predictive modelling, model evaluation and financial risk
reporting using historical credit card data.

## Business Problem

Financial institutions require reliable analytical processes
to understand repayment behaviour, monitor portfolio risk,
evaluate historical default patterns and communicate
risk-related insights.

## Project Objectives

- Develop reproducible data ingestion and validation workflows.
- Analyse historical repayment behaviour and default patterns.
- Design a relational SQL database for portfolio analysis.
- Perform statistical analysis using Python and SAS.
- Evaluate predictive models in an offline research setting.
- Develop interactive Power BI portfolio monitoring dashboards.
- Assess model limitations, calibration and fairness.
- Implement automated testing and continuous integration.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and statistical analysis |
| MySQL | Relational database and portfolio reporting |
| SAS | Statistical analysis |
| Scikit-learn | Predictive modelling and evaluation |
| XGBoost | Model comparison |
| Power BI | Interactive dashboards |
| Excel | Financial and scenario analysis |
| Pytest | Automated testing |
| GitHub Actions | Continuous integration |
| GitHub Projects | Agile project management |

## Dataset

Default of Credit Card Clients — UCI Machine Learning Repository.

- 30,000 historical client records
- 23 explanatory features
- Six months of billing and payment history
- License: CC BY 4.0

Source: https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients

## Repository Structure

- data/raw/ - Original datasets
- data/processed/ - Transformed datasets
- notebooks/ - Exploratory analysis
- src/ - Reusable Python modules
- sql/ - Database schema and analytical queries
- sas/ - SAS programs
- models/ - Local model artifacts
- dashboard/ - Power BI reports
- tests/ - Automated tests
- docs/ - Technical documentation
- reports/ - Analytical findings
- .github/workflows/ - Continuous integration

## Environment Setup

Python 3.12 is recommended.

    python3.12 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

Download the original dataset from UCI and place it at:

    data/raw/credit_card_default.xls

## Development Methodology

This individual portfolio project follows Agile development
practices, including GitHub Issues, sprint planning, feature
branches, pull requests, automated testing and documentation.

## Project Status

In development.

## Disclaimer

This project is for educational and portfolio purposes only.
It is not designed for production credit decisions.

## License

Original project source code: MIT License.

Dataset: Creative Commons Attribution 4.0 International.

## Author

Sree Pravallika Pulikallu
Master of Data Analytics, University of Niagara Falls Canada

# Bangladesh Pharma Market Data Engineering Platform

## Project Overview

This project builds a data engineering foundation for analyzing Bangladesh's pharmaceutical market using structured medicine and manufacturer datasets.

## Dataset

Source: [Kaggle – Assorted Medicine Dataset of Bangladesh](https://www.kaggle.com/datasets/ahmedshahriarsakib/assorted-medicine-dataset-of-bangladesh)

The project uses six CSV datasets:

- Medicine
- Generic
- Manufacturer
- Dosage Form
- Drug Class
- Indication

## Technology Stack

- Python
- Pandas
- PostgreSQL
- SQLAlchemy
- SQL

## Architecture

CSV Files → Python Data Ingestion → PostgreSQL Raw Tables → SQL Analytics

## Project Structure

```text
bangladesh-pharma-data-platform/
├── data/
│   └── raw/
├── scripts/
│   ├── inspect_data.py
│   └── load_data.py
├── sql/
├── requirements.txt
├── .gitignore
└── README.md
```

## Key Activities

1. Inspected and explored pharmaceutical datasets.
2. Loaded CSV files using Python and Pandas.
3. Stored structured data in PostgreSQL.
4. Prepared SQL queries for manufacturer and medicine analysis.

## Potential Analytics

- Medicine brand distribution
- Manufacturer market presence
- Generic medicine competition
- Dosage form distribution
- Medicine pricing analysis

## Future Improvements

- Automated data orchestration with Apache Airflow
- Advanced SQL analytics
- dbt transformations and data quality testing
- BI dashboard development

## Disclaimer

This project uses a static dataset snapshot. It does not represent live medicine prices, actual sales, revenue, or profit.

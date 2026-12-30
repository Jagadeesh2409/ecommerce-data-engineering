# E-commerce Data Engineering ETL Pipeline

An end-to-end E-commerce ETL pipeline built using **Python, Pandas, MySQL and Apache Airflow** to extract, transform, validate and load structured e-commerce datasets into a relational database.

## Project Overview

This project demonstrates a practical data engineering workflow that processes five e-commerce datasets: categories, customers, products, orders and payments.

The pipeline performs data cleaning, validation, transformation and relational integrity checks before loading the processed records into MySQL.

Apache Airflow is used to orchestrate and schedule the ETL workflow.

## Architecture

```text
          Raw CSV Datasets
                 |
                 v
          Python Extraction
                 |
                 v
       Data Cleaning & Transformation
              (Pandas)
                 |
                 v
          Data Validation
                 |
          +------+------+
          |             |
          v             v
     Valid Data    Rejected Data
          |
          v
      MySQL Database
          ^
          |
    Apache Airflow
    (Orchestration)
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | ETL development |
| Pandas | Data cleaning and transformation |
| MySQL | Relational data storage |
| SQLAlchemy | Database connectivity |
| Apache Airflow | Workflow orchestration and scheduling |
| Linux / Bash | Development and execution environment |
| Git | Version control |

## Dataset Description

The pipeline processes five CSV datasets containing 1,860 records.

| Dataset | Records | Description |
|---|---:|---|
| Categories | 10 | Product category information |
| Customers | 250 | Customer details |
| Products | 400 | Product information |
| Orders | 600 | Customer order details |
| Payments | 600 | Payment transaction details |
| **Total** | **1,860** | |

## ETL Workflow

### 1. Extraction

- Extracted five CSV datasets using Python and Pandas.
- Implemented reusable extraction functions.
- Added checks to identify missing source files.

### 2. Transformation

- Standardized text fields and column values.
- Handled missing and invalid values.
- Converted date and numeric columns into appropriate data types.
- Applied business rules to validate order information.

### 3. Data Validation

Implemented validation checks for:

- Missing values.
- Duplicate primary-key values.
- Invalid numeric values.
- Business-rule violations.
- Foreign-key relationships between datasets.

Invalid records are separated from valid records and stored in a rejected-data directory with rejection reasons.

### 4. Data Loading

- Integrated MySQL using SQLAlchemy.
- Created five relational tables with primary-key and foreign-key constraints.
- Loaded validated datasets into the `ecommerce_db` database.
- Implemented transactional full-refresh loading to maintain consistency during sequential pipeline execution.

### 5. Workflow Orchestration

Apache Airflow manages the ETL execution.

- Created an Airflow DAG named `ecommerce_etl_pipeline`.
- Configured daily execution at 10:00 PM IST.
- Configured one retry with a five-minute delay.
- Used `max_active_runs=1` to prevent overlapping DAG runs.
- Monitored task execution through the Airflow web UI.

## Project Results

| Dataset | Processed | Rejected |
|---|---:|---:|
| Categories | 10 | 0 |
| Customers | 250 | 0 |
| Products | 400 | 0 |
| Orders | 380 | 220 |
| Payments | 375 | 225 |
| **Total** | **1,415** | **445** |

The pipeline successfully processed 1,415 records and separated 445 records that failed the implemented quality or relationship checks.

## Project Structure

```text
ecommerce-data-engineering/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── rejected/
│
├── src/
│   ├── extract.py
│   ├── validation.py
│   ├── transform.py
│   ├── database.py
│   ├── models.py
│   ├── storage.py
│   └── load.py
│
├── config/
├── logs/
├── tests/
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Setup and Execution

### Prerequisites

- Python
- MySQL Server
- Apache Airflow
- Linux environment or WSL

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd ecommerce-data-engineering
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure database credentials

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=ecommerce_db
DB_USER=your_database_user
DB_PASSWORD=your_database_password
```

Never commit `.env` or database credentials to Git.

### 5. Create the MySQL database

```sql
CREATE DATABASE ecommerce_db;
```

### 6. Run the ETL pipeline

```bash
python main.py
```

### 7. Airflow orchestration

Configure the Airflow DAG to point to the project's Python interpreter and DAG file.

The DAG is configured to run daily at 10:00 PM IST. It can also be triggered manually from the Airflow web UI.

## Future Improvements

- Implement incremental loading and upsert operations.
- Add automated unit and integration tests.
- Introduce structured logging and centralized monitoring.
- Add automated failure notifications.
- Improve data-quality reporting and pipeline observability.

## Author

Developed as a hands-on Data Engineering project to demonstrate ETL development, relational database integration, data quality validation and workflow orchestration.
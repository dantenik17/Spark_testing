# PySpark Sample Repository

A minimal PySpark starter repository for local development and experimentation.

## Contents

- `src/main.py`: sample PySpark application that counts words in a small dataset.
- `requirements.txt`: Python dependencies for running PySpark locally.
- `.gitignore`: ignores common Python and generated files.

## Setup

1. Create a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Run the sample app:

   ```powershell
   python src\main.py
   ```

## Docker

Build the container image:

```powershell
cd d:\Spark_testing
docker build -t pyspark-sample .
```

Run the PySpark job in Docker:

```powershell
docker run --rm pyspark-sample
```

Create the Hive database and tables in local HDFS-style storage:

```powershell
docker run --rm pyspark-sample python src/setup_hive_storage.py
```

The script creates a database named `spark_db`, drops any existing `spark_db` tables, and creates a single sales-report table:

- `spark_db.sales_report`

## Notes

This repo is intended for local development and learning with PySpark. Adjust the dependencies and sample logic as needed for your Spark project.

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

## Notes

This repo is intended for local development and learning with PySpark. Adjust the dependencies and sample logic as needed for your Spark project.

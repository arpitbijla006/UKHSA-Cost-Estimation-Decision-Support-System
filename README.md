# CEDS — Cost Estimation and Decision-Support System

A local Python/Streamlit research prototype for the UKHSA Health Security Campus Programme case study.

## Important data separation

- `data/official_cost_data.csv` contains one programme-envelope figure transcribed from the supplied dissertation (page 10). Its primary publication reference is explicitly marked as requiring verification. It is not a baseline/revised expenditure pair.
- `data/synthetic_cost_data.csv` contains invented illustrative values for demonstrating the software only. They are not UKHSA facts or forecasts.
- The app provides a workspace switch. It does not automatically combine official and synthetic data.

## Requirements

- Windows 10/11
- Python 3.10 or later
- VS Code (recommended)

## Setup in VS Code / Windows

1. Extract the ZIP file.
2. Open the `CEDS` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

5. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this once in that terminal:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\.venv\Scripts\Activate.ps1
   ```

6. Install packages:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

7. Start the application:

   ```powershell
   streamlit run app.py
   ```

8. Streamlit will open the application in your browser. If it does not, open the local URL printed in the terminal (normally `http://localhost:8501`).

## Navigation

- Overview Dashboard
- Financial Data
- Cost Comparison
- Scenario Analysis
- Sensitivity Analysis
- Data Validation
- Testing Centre
- Reports

## CSV import schema

`record_id, component, cost_category, cost_gbp, reporting_period, data_classification, source_reference, verification_status, assumptions`

For official data, capture the original publication title, URL, page/table, publication date, reporting period, scope and price basis. Do not mark a record verified until it has been checked against the primary publication.

## Formulae

- Absolute difference = revised cost − baseline cost
- Percentage change = (difference ÷ baseline cost) × 100
- Scenario cost = baseline × (1 + assumed percentage change ÷ 100) + additional expenditure

## Research integrity

This application is an analytical prototype, not an official UKHSA system. Synthetic values are labelled and separated. Do not present synthetic outputs as programme facts, and do not claim predictive validity from the calculation demonstrations.

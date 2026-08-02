⚠️ This project has been superseded — see the expanded version in [credit-control-automation](https://github.com/denis-sean/credit-control-automation).

# AR Aging Analysis Automation

A Python script that automates accounts-receivable aging analysis — turning a raw,
messy ERP export into a cleaned dataset, an aging summary, and a chart, in seconds
instead of a manual Excel process.

## Background

Built while working in credit control, based on real recurring reporting needs:
categorizing outstanding transactions by age (0-30, 31-60, 61-90, 90+ days) to
track collections exposure. This script replaces a manual process with a
repeatable, auditable one.

*(Note: the sample data included here is anonymized — customer names have been
replaced with generic labels. Amounts and dates are preserved to demonstrate
realistic aging patterns.)*

## What it does

1. Loads a raw CSV export
2. Cleans common ERP export issues:
   - Amounts stored as text with commas/currency formatting (e.g. `"5,500.00 "`)
   - A totals/footer row mixed into the transaction data
   - Dates stored as text rather than proper date values
3. Calculates the age (in days) of each transaction
4. Buckets transactions into standard aging categories
5. Produces:
   - A detailed Excel report (`ar_aging_detail.xlsx`)
   - A summary Excel report by bucket (`ar_aging_summary.xlsx`)
   - A bar chart visualizing total exposure per bucket (`ar_aging_chart.png`)

## Tech used

- Python
- pandas — data cleaning and aggregation
- matplotlib — charting
- openpyxl (via pandas) — Excel export

## How to run

```bash
pip install pandas matplotlib openpyxl
python ar_aging_analysis.py
```

Expects an input CSV named `sample_invoices.csv` in the same folder, with these columns:

```
Transaction_Date, Transaction_Reference, Description, Transaction_Amount
```

To use your own data, update the `INPUT_FILE` variable at the top of the script,
and ensure your columns match (or adjust the column names in `load_and_clean()`).

## Example output

```
Processed 40 transactions as of 2026-07-17

aging_bucket
0-30 days          0.0
31-60 days         0.0
61-90 days     14610.0
90+ days      487127.0

Total outstanding: 501,737.00
```

## Possible extensions

- Customer-level summary (top debtors by outstanding balance)
- Automatic email/report generation
- Connecting directly to a live database instead of a CSV export
- A simple dashboard (e.g. Streamlit) for interactive filtering

## Author

Denis Odhiambo — Credit Control & Financial Reporting professional building
Python skills to automate finance workflows.

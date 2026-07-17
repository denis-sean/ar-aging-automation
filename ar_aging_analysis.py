"""
AR Aging Analysis Automation
-----------------------------
Reads a raw accounts-receivable export (CSV), cleans it, calculates the age
of each transaction, buckets transactions into standard aging categories,
and produces both a detailed report and a summary — as Excel files and a chart.

Handles common real-world ERP export issues:
- Amounts formatted as text with commas/currency formatting (e.g. "5,500.00 ")
- A totals/footer row mixed in with transaction data
- Dates in text format rather than proper date objects

Usage:
    python ar_aging_analysis.py

Expects an input CSV with these columns (any ERP export can be renamed to match):
    Transaction_Date, Transaction_Reference, Description, Transaction_Amount
"""

import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

INPUT_FILE = "sample_invoices.csv"
DETAIL_OUTPUT = "ar_aging_detail.xlsx"
SUMMARY_OUTPUT = "ar_aging_summary.xlsx"
CHART_OUTPUT = "ar_aging_chart.png"

AGING_BUCKETS = ["0-30 days", "31-60 days", "61-90 days", "90+ days"]


def load_and_clean(filepath: str) -> pd.DataFrame:
    """Load raw export and fix common data quality issues."""
    df = pd.read_csv(filepath)

    # Drop footer/summary rows (identified by a missing reference number)
    df = df.dropna(subset=["Transaction_Reference"])

    # Clean amount column: remove thousands separators and stray whitespace
    df["Transaction_Amount"] = (
        df["Transaction_Amount"]
        .astype(str)
        .str.replace(",", "", regex=False)
        .str.strip()
        .astype(float)
    )

    # Convert to real dates
    df["Transaction_Date"] = pd.to_datetime(df["Transaction_Date"], format="%m/%d/%Y")

    return df


def add_aging_columns(df: pd.DataFrame, as_of: pd.Timestamp) -> pd.DataFrame:
    """Add days-old and aging-bucket columns."""
    df["days_old"] = (as_of - df["Transaction_Date"]).dt.days

    def bucket(days):
        if days <= 30:
            return AGING_BUCKETS[0]
        elif days <= 60:
            return AGING_BUCKETS[1]
        elif days <= 90:
            return AGING_BUCKETS[2]
        return AGING_BUCKETS[3]

    df["aging_bucket"] = df["days_old"].apply(bucket)
    return df


def build_summary(df: pd.DataFrame) -> pd.Series:
    """Total outstanding amount per aging bucket."""
    return (
        df.groupby("aging_bucket")["Transaction_Amount"]
        .sum()
        .reindex(AGING_BUCKETS, fill_value=0)
    )


def export_outputs(df: pd.DataFrame, summary: pd.Series) -> None:
    df.to_excel(DETAIL_OUTPUT, index=False)
    summary.to_excel(SUMMARY_OUTPUT)

    summary.plot(kind="bar", color="teal")
    plt.title("AR Aging Summary")
    plt.xlabel("Aging Bucket")
    plt.ylabel("Amount Outstanding")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(CHART_OUTPUT)
    plt.close()


def main():
    df = load_and_clean(INPUT_FILE)
    as_of = pd.Timestamp(datetime.now().date())
    df = add_aging_columns(df, as_of)
    summary = build_summary(df)

    print(f"Processed {len(df)} transactions as of {as_of.date()}\n")
    print(summary)
    print(f"\nTotal outstanding: {df['Transaction_Amount'].sum():,.2f}")

    export_outputs(df, summary)
    print(f"\nSaved: {DETAIL_OUTPUT}, {SUMMARY_OUTPUT}, {CHART_OUTPUT}")


if __name__ == "__main__":
    main()

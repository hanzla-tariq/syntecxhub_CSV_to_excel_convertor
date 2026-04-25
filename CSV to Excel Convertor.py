import pandas as pd
import logging
import os
import sys

# -------- Default File Names --------
INPUT_FILE = "data.csv"
OUTPUT_FILE = "output.xlsx"

# -------- Logging Setup --------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# -------- Data Cleaning --------
def clean_data(df):
    logging.info("Cleaning data...")

    # Normalize column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    for col in df.columns:

        # Numeric columns → fill with mean
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].mean())

        # Text columns → fill with "Unknown"
        else:
            df[col] = df[col].fillna("Unknown")

    # Try parsing dates separately
    for col in df.columns:
        try:
            df[col] = pd.to_datetime(df[col], errors="ignore")
        except:
            pass

    return df

# -------- Conversion Function --------
def convert_csv_to_excel():
    # Check file exists
    if not os.path.exists(INPUT_FILE):
        logging.error(f"Input file not found: {INPUT_FILE}")
        sys.exit(1)

    try:
        # Read CSV
        logging.info(f"Reading file: {INPUT_FILE}")
        df = pd.read_csv(INPUT_FILE)

        # Clean data
        df = clean_data(df)

        # Save to Excel
        logging.info(f"Saving to: {OUTPUT_FILE}")
        df.to_excel(OUTPUT_FILE, index=False, engine="openpyxl")

        logging.info("✅ Conversion completed successfully!")

    except Exception as e:
        logging.error(f"Error: {e}")
        sys.exit(1)

# -------- Run Program --------
if __name__ == "__main__":
    convert_csv_to_excel()
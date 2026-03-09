import pandas as pd
from datetime import datetime
import os
import logging

INPUT_FILE = "data/customers-10000.csv"
OUTPUT_FILE = "output/customers_marketing.csv"
LOYAL_YEAR_THRESHOLD = None

logging.basicConfig(
    level=logging.INFO,
    format='[%(levelname)s] %(asctime)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def extract(file_path, required_columns=None):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{file_path} does not exist.")
    df = pd.read_csv(file_path)
    logging.info(f"Loaded {len(df)} records from {file_path}")
    if required_columns:
        missing_cols = [col for col in required_columns if col not in df.columns]
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")
    return df

def transform(df, loyal_year_threshold=None):
    df["Subscription Date"] = pd.to_datetime(df["Subscription Date"], errors='coerce')
    current_year = datetime.now().year
    threshold = loyal_year_threshold if loyal_year_threshold else current_year
    df["Customer Type"] = df["Subscription Date"].apply(
        lambda x: "Loyal" if pd.notna(x) and x.year < threshold else "New"
    )
    df["Marketing Message"] = df.apply(lambda row: generate_message(row), axis=1)
    logging.info("Added 'Customer Type' and 'Marketing Message' columns")
    return df

def generate_message(row):
    if row["Customer Type"] == "Loyal":
        return f"{row['First Name']}, thanks for being a loyal member of {row['Company']}!"
    else:
        return f"Welcome {row['First Name']}! We're excited to have {row['Company']}!"

def load(df, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    logging.info(f"Saved {len(df)} records to {output_path}")

def main():
    try:
        data = extract(INPUT_FILE, required_columns=["First Name", "Company", "Subscription Date"])
        transformed_data = transform(data, loyal_year_threshold=LOYAL_YEAR_THRESHOLD)
        load(transformed_data, OUTPUT_FILE)
        logging.info("ETL pipeline completed successfully!")
    except FileNotFoundError as e:
        logging.error(f"File error: {e}")
    except ValueError as e:
        logging.error(f"Validation error: {e}")
    except Exception as e:
        logging.error(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()
import os
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
from urllib.parse import quote_plus

load_dotenv()

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "raw"

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = quote_plus(os.getenv("DB_PASSWORD", ""))

DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL)

file_table_mapping = {
    "medicine.csv": "medicine",
    "generic.csv": "generic",
    "manufacturer.csv": "manufacturer",
    "dosage form.csv": "dosage_form",
    "drug class.csv": "drug_class",
    "indication.csv": "indication"
}

for filename, table_name in file_table_mapping.items():
    file_path = DATA_DIR / filename

    print(f"Loading: {filename}")

    df = pd.read_csv(file_path)

    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )

    df.to_sql(
        name=table_name,
        con=engine,
        schema="raw",
        if_exists="append",
        index=False,
        chunksize=1000
    )

    print(f"Loaded {len(df)} rows into raw.{table_name}")

print("Data ingestion completed!")
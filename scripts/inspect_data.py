
import pandas as pd
import os
import glob

DATA_DIR = "data/raw"

csv_files = glob.glob(os.path.join(DATA_DIR, "*.csv"))

print("=" * 60)
print("BANGLADESH PHARMA DATA INSPECTION")
print("=" * 60)

for file in csv_files:

    print(f"\nFILE: {os.path.basename(file)}")

    df = pd.read_csv(file)

    print("Total Rows:", len(df))
    print("Total Columns:", len(df.columns))

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nFirst 3 Records:")
    print(df.head(3))

    print("-" * 60)

print("\nInspection Completed!")

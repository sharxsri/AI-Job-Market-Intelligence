
import pandas as pd
from pathlib import Path

# Dataset locations
DATA_FOLDER = Path("data")

file1 = DATA_FOLDER / "ai_job_dataset.csv"
file2 = DATA_FOLDER / "ai_job_dataset1.csv"

# Load datasets
df1 = pd.read_csv(file1)
df2 = pd.read_csv(file2)

datasets = {
    "Dataset 1": df1,
    "Dataset 2": df2
}

# Inspect each dataset
for name, df in datasets.items():

    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)

    print("\nShape (rows, columns):")
    print(df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:")
    print(df.duplicated().sum())

    print("\nFirst 5 records:")
    print(df.head())

    print("\nStatistical summary:")
    print(df.describe(include="all").to_string())

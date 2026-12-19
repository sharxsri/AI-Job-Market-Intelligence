
import pandas as pd
from pathlib import Path

# File paths
DATA_FOLDER = Path("data")
OUTPUT_FOLDER = DATA_FOLDER / "processed"
OUTPUT_FOLDER.mkdir(exist_ok=True)

# Load datasets
df1 = pd.read_csv(DATA_FOLDER / "ai_job_dataset.csv")
df2 = pd.read_csv(DATA_FOLDER / "ai_job_dataset1.csv")

# Track original source
df1["dataset_source"] = "Dataset 1"
df2["dataset_source"] = "Dataset 2"

# Add missing column to Dataset 1
if "salary_local" not in df1.columns:
    df1["salary_local"] = pd.NA

# Combine datasets row-wise
df = pd.concat([df1, df2], ignore_index=True)

# Preserve original IDs
df = df.rename(columns={"job_id": "source_job_id"})

# Generate unique IDs
df.insert(
    0,
    "record_id",
    ["JOB" + str(i).zfill(5) for i in range(1, len(df) + 1)]
)

# Explicitly identify text columns
text_columns = [
    "source_job_id",
    "job_title",
    "salary_currency",
    "experience_level",
    "employment_type",
    "company_location",
    "company_size",
    "employee_residence",
    "required_skills",
    "education_required",
    "industry",
    "company_name",
    "dataset_source"
]

# Remove unnecessary spaces
for column in text_columns:
    df[column] = df[column].astype("string").str.strip()

# Convert date columns
date_columns = ["posting_date", "application_deadline"]

for column in date_columns:
    df[column] = pd.to_datetime(
        df[column],
        errors="coerce"
    )

# Convert salary_local to numeric
df["salary_local"] = pd.to_numeric(
    df["salary_local"],
    errors="coerce"
)

# Validation
print("\n========== CLEANING SUMMARY ==========")

print("\nDataset shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:", df.duplicated().sum())

print("\nUnique record IDs:", df["record_id"].nunique())

print("\nDate data types:")
print(df[date_columns].dtypes)

# Save cleaned dataset
output_path = OUTPUT_FOLDER / "ai_jobs_cleaned.csv"

df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("Location:", output_path)

print("\nFirst 5 records:")
print(df.head().to_string())

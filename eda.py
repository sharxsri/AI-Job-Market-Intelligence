import matplotlib.pyplot as plt
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/ai_jobs_cleaned.csv")

print("=" * 55)
print("AI JOB MARKET - EXPLORATORY DATA ANALYSIS")
print("=" * 55)

# 1. Most common job titles
print("\n1. TOP 10 JOB TITLES")
print(df["job_title"].value_counts().head(10))

# 2. Salary analysis
print("\n2. SALARY STATISTICS")
print(df["salary_usd"].describe())

print("\nAverage salary by job title:")
print(
    df.groupby("job_title")["salary_usd"]
    .mean()
    .sort_values(ascending=False)
    .round(2)
)

# 3. Experience-level analysis
print("\n3. JOBS BY EXPERIENCE LEVEL")
print(df["experience_level"].value_counts())

print("\nAverage salary by experience level:")
print(
    df.groupby("experience_level")["salary_usd"]
    .mean()
    .round(2)
)

# 4. Location analysis
print("\n4. TOP 10 COMPANY LOCATIONS")
print(df["company_location"].value_counts().head(10))

# 5. Remote-work analysis
print("\n5. REMOTE WORK DISTRIBUTION")
print(df["remote_ratio"].value_counts().sort_index())

# 6. Employment type
print("\n6. EMPLOYMENT TYPE")
print(df["employment_type"].value_counts())

# 7. Industry analysis
print("\n7. JOBS BY INDUSTRY")
print(df["industry"].value_counts())

# 8. Salary currency check
print("\n8. SALARY CURRENCY DISTRIBUTION")
print(df.groupby("salary_currency")["salary_usd"].agg(
    ["count", "mean", "min", "max"]
).round(2))

# 9. Posting date range
df["posting_date"] = pd.to_datetime(df["posting_date"])

print("\n9. POSTING DATE RANGE")
print("Earliest:", df["posting_date"].min())
print("Latest:", df["posting_date"].max())

print("\nEDA COMPLETED")

# 10. SALARY CURRENCY VERIFICATION

print("\n========== SALARY CURRENCY VERIFICATION ==========")

# Salary statistics by currency and dataset source
print("\nSalary statistics by currency and source:")

print(
    df.groupby(["dataset_source", "salary_currency"])["salary_usd"]
    .agg(["count", "mean", "min", "max"])
    .round(2)
)

# Check Dataset 2, where salary_local is available
dataset2 = df[df["dataset_source"] == "Dataset 2"].copy()

dataset2["conversion_ratio"] = (
    dataset2["salary_local"] / dataset2["salary_usd"]
)

print("\nSalary local-to-USD ratio by currency:")

print(
    dataset2.groupby("salary_currency")["conversion_ratio"]
    .agg(["count", "mean", "median", "min", "max"])
    .round(3)
)

print("\nSample records:")
print(
    dataset2[
        ["salary_currency", "salary_usd", "salary_local", "conversion_ratio"]
    ].head(15).to_string(index=False)
)
# Load cleaned dataset
df = pd.read_csv("data/processed/ai_jobs_cleaned.csv")

# Average salary by experience level
salary_data = df.groupby("experience_level")["salary_usd"].mean()

# Create graph
plt.figure(figsize=(9, 5))
salary_data.plot(kind="bar")

plt.title("Average AI Job Salary by Experience Level")
plt.xlabel("Experience Level")
plt.ylabel("Average Salary (USD)")
plt.xticks(rotation=0)
plt.tight_layout()

# Save graph
plt.savefig("salary_by_experience.png", dpi=300)
plt.show()

import pandas as pd
from pathlib import Path

# Folders
INPUT_FILE = Path("data/processed/ai_jobs_cleaned.csv")
OUTPUT_FOLDER = Path("data/powerbi")
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(INPUT_FILE)

# Convert categories into readable labels
experience_map = {
    "EN": "Entry-level",
    "MI": "Mid-level",
    "SE": "Senior",
    "EX": "Executive"
}

employment_map = {
    "FT": "Full-time",
    "PT": "Part-time",
    "CT": "Contract",
    "FL": "Freelance"
}

df["experience_level"] = df["experience_level"].map(experience_map).fillna(df["experience_level"])
df["employment_type"] = df["employment_type"].map(employment_map).fillna(df["employment_type"])

# Create job-skill mapping table
skill_rows = []

for _, row in df[["record_id", "required_skills"]].iterrows():
    skills = str(row["required_skills"]).split(",")

    for skill in skills:
        skill = skill.strip()

        if skill:
            skill_rows.append({
                "record_id": row["record_id"],
                "skill": skill
            })

job_skills = pd.DataFrame(skill_rows).drop_duplicates()

# Create unique skills table
skills = pd.DataFrame({
    "skill": sorted(job_skills["skill"].unique())
})

# Remove comma-separated skills from main jobs table
df = df.drop(columns=["required_skills"])

# Save Power BI files
df.to_csv(OUTPUT_FOLDER / "jobs.csv", index=False)
skills.to_csv(OUTPUT_FOLDER / "skills.csv", index=False)
job_skills.to_csv(OUTPUT_FOLDER / "job_skills.csv", index=False)

print("POWER BI DATA PREPARATION COMPLETE")
print("\nJobs:", df.shape)
print("Unique skills:", skills.shape)
print("Job-skill mappings:", job_skills.shape)

print("\nFiles created:")
print("1. data/powerbi/jobs.csv")
print("2. data/powerbi/skills.csv")
print("3. data/powerbi/job_skills.csv")
# Create a fresh standalone skills CSV
skills.to_csv(
    OUTPUT_FOLDER / "skills_for_powerbi.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nNew skills file created:")
print("data/powerbi/skills_for_powerbi.csv")
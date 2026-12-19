import matplotlib.pyplot as plt
import pandas as pd
from collections import Counter
from itertools import combinations


df = pd.read_csv("data/processed/ai_jobs_cleaned.csv")
print(df.columns.tolist())
print(df.head())

# Convert skill strings into lists
df["skill_list"] = df["required_skills"].fillna("").apply(
    lambda x: [skill.strip() for skill in x.split(",") if skill.strip()]
)

# Count individual skills
skill_counts = Counter()

for skills in df["skill_list"]:
    skill_counts.update(set(skills))

print("\nTOP 10 SKILL COMBINATIONS")

# Count pairs of skills appearing together
pair_counts = Counter()

for skills in df["skill_list"]:
    unique_skills = sorted(set(skills))
    pair_counts.update(combinations(unique_skills, 2))

for pair, count in pair_counts.most_common(10):
    print(f"{pair[0]} + {pair[1]}: {count}")

print("\nAVERAGE NUMBER OF SKILLS PER JOB")
print(df["skill_list"].apply(len).mean())

print("\nSKILL ANALYSIS COMPLETED")

# Get top 10 most frequent skills
top_skills = skill_counts.most_common(10)

skills = [item[0] for item in top_skills]
counts = [item[1] for item in top_skills]

# Create horizontal bar chart
plt.figure(figsize=(10, 6))
plt.barh(skills, counts)

plt.title("Top 10 Most In-Demand AI Job Skills")
plt.xlabel("Number of Job Postings")
plt.ylabel("Skills")
plt.gca().invert_yaxis()

plt.tight_layout()
plt.savefig("top_10_skills.png", dpi=300)
plt.show()
# AI Job Market Intelligence Dashboard

An end-to-end data analytics project exploring AI job-market patterns through Python, SQL and Power BI.

## Project Overview

This project analyses 30,000 records from the Global AI Job Market and Salary Trends 2025 dataset to explore job demand, salary patterns, required skills, experience levels and employment trends.

**Note:** The source dataset contains synthetic data. Findings represent simulated patterns and should not be interpreted as actual global hiring statistics.

## Objectives

- Identify the most frequently listed AI job roles.
- Analyse salary distributions across job titles and experience levels.
- Identify in-demand technical skills.
- Explore job distribution by location and industry.
- Examine remote work and employment types.
- Build an interactive dashboard for data exploration.

## Tools and Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- MySQL
- SQL
- Microsoft Power BI
- DAX

## Project Workflow

1. Data inspection and cleaning using Python.
2. Exploratory Data Analysis (EDA).
3. SQL database creation and analytical queries.
4. Data preparation for Power BI.
5. Interactive dashboard development.

## Key Findings

- 30,000 job records analysed.
- 24 unique technical skills identified.
- Python was the most frequently listed skill.
- Data Engineer had the highest average salary among the analysed job titles.
- Executive-level roles showed higher average salaries than entry-level roles.
- Remote, hybrid and on-site opportunities were almost equally distributed.

## Repository Structure

```text
AI_Job_Market_Intelligence/
├── clean_data.py
├── inspect_data.py
├── eda.py
├── skills_analysis.py
├── prepare_powerbi.py
├── sql/
│   └── analysis_queries.sql
├── data/
├── powerbi/
└── README.md
```

## Future Improvements

- Develop a natural-language SQL querying interface.
- Add more interactive analytical features.
- Expand dashboard insights and visualisations.

## Dataset

Source: Global AI Job Market and Salary Trends 2025 (Kaggle).

Dataset used for educational and analytical purposes.

## Dashboard Preview

![AI Job Market Intelligence Dashboard](powerbi/screenshots/dashboardai.png)
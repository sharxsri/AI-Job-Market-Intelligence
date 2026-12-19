-- ==========================================
-- AI JOB MARKET INTELLIGENCE
-- SQL ANALYSIS
-- ==========================================

USE ai_job_market;


-- 1. Total number of jobs
SELECT COUNT(*) AS total_jobs
FROM jobs;


-- 2. Top 10 job titles
SELECT job_title, COUNT(*) AS total_jobs
FROM jobs
GROUP BY job_title
ORDER BY total_jobs DESC
LIMIT 10;


-- 3. Average salary by job title
SELECT job_title, ROUND(AVG(salary_usd), 2) AS avg_salary
FROM jobs
GROUP BY job_title
ORDER BY avg_salary DESC;


-- 4. Top 10 demanded skills
SELECT skill, COUNT(DISTINCT record_id) AS job_count
FROM job_skills
GROUP BY skill
ORDER BY job_count DESC
LIMIT 10;


-- 5. Salary by experience level
SELECT experience_level,
       COUNT(*) AS total_jobs,
       ROUND(AVG(salary_usd), 2) AS avg_salary
FROM jobs
GROUP BY experience_level
ORDER BY avg_salary;
-- 6. Top 10 company locations
SELECT company_location, COUNT(*) AS total_jobs
FROM jobs
GROUP BY company_location
ORDER BY total_jobs DESC
LIMIT 10;


-- 7. Remote work distribution
SELECT remote_ratio,
       COUNT(*) AS total_jobs,
       ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM jobs), 2) AS percentage
FROM jobs
GROUP BY remote_ratio
ORDER BY remote_ratio;


-- 8. Employment type distribution
SELECT employment_type,
       COUNT(*) AS total_jobs,
       ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM jobs), 2) AS percentage
FROM jobs
GROUP BY employment_type
ORDER BY total_jobs DESC;


-- 9. Overall salary statistics
SELECT COUNT(*) AS total_jobs,
       ROUND(AVG(salary_usd), 2) AS average_salary,
       MIN(salary_usd) AS minimum_salary,
       MAX(salary_usd) AS maximum_salary,
       ROUND(STDDEV(salary_usd), 2) AS salary_std_dev
FROM jobs;


-- 10. Industry-wise job distribution
SELECT industry,
       COUNT(*) AS total_jobs,
       ROUND(AVG(salary_usd), 2) AS avg_salary
FROM jobs
GROUP BY industry
ORDER BY total_jobs DESC;


-- 11. Monthly job posting trends
SELECT DATE_FORMAT(posting_date, '%Y-%m') AS posting_month,
       COUNT(*) AS total_jobs
FROM jobs
GROUP BY posting_month
ORDER BY posting_month;


-- 12. Company size analysis
SELECT company_size,
       COUNT(*) AS total_jobs,
       ROUND(AVG(salary_usd), 2) AS avg_salary
FROM jobs
GROUP BY company_size
ORDER BY total_jobs DESC;


-- 13. Education requirement analysis
SELECT education_required,
       COUNT(*) AS total_jobs,
       ROUND(AVG(salary_usd), 2) AS avg_salary
FROM jobs
GROUP BY education_required
ORDER BY total_jobs DESC;


-- 14. Skill dataset validation
SELECT COUNT(*) AS total_skill_records,
       COUNT(DISTINCT record_id) AS jobs_with_skills,
       COUNT(DISTINCT skill) AS unique_skills
FROM job_skills;


-- 15. Check unmatched skill records
SELECT COUNT(*) AS unmatched_skill_records
FROM job_skills js
LEFT JOIN jobs j
ON js.record_id = j.record_id
WHERE j.record_id IS NULL;
-- write your solution here

WITH grouped AS (
    SELECT
        row_id,
        job_role,
        skills,
        COUNT(job_role) OVER (ORDER BY row_id) AS grp
    FROM job_skills
)
SELECT
    row_id,
    FIRST_VALUE(job_role) OVER (PARTITION BY grp ORDER BY row_id) AS job_role,
    skills
FROM grouped
ORDER BY row_id;
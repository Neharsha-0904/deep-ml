-- Per-department bonus summary
SELECT
    COALESCE(department, 'Unassigned') AS department,
    COUNT(*) AS headcount,
    COUNT(bonus) AS with_bonus,
    ROUND(
        SUM(COALESCE(bonus, 0)) * 1.0 / NULLIF(COUNT(bonus), 0),
        2
    ) AS avg_recorded_bonus,
    ROUND(
        SUM(COALESCE(bonus, 0)) * 1.0 / COUNT(*),
        2
    ) AS avg_bonus_all
FROM employees
GROUP BY department;
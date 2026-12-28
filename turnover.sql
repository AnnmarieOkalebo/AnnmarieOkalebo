WITH periods AS (
    SELECT year, year || '-01-01' AS start_date, year || '-11-30' AS end_date
    FROM (SELECT 2024 AS year UNION ALL SELECT 2025 UNION ALL SELECT 2026)
), observations AS (
    SELECT year, department, employee_id,
           (hire_date < start_date AND (last_working_date IS NULL OR last_working_date >= start_date)) AS opening,
           (hire_date BETWEEN start_date AND end_date) AS hires,
           COALESCE(last_working_date BETWEEN start_date AND end_date, 0) AS exits,
           (hire_date <= end_date AND (last_working_date IS NULL OR last_working_date > end_date)) AS closing,
           voluntary_exit
    FROM employees CROSS JOIN periods
), groups_and_totals AS (
    SELECT * FROM observations
    UNION ALL
    SELECT year, 'TOTAL', employee_id, opening, hires, exits, closing, voluntary_exit
    FROM observations
), counts AS (
    SELECT year, department, SUM(opening) AS opening, SUM(hires) AS hires,
           SUM(exits) AS departures, SUM(closing) AS closing,
           SUM(CASE WHEN exits AND voluntary_exit = 'Yes' THEN 1 ELSE 0 END) AS resignations
    FROM groups_and_totals
    GROUP BY year, department
)
SELECT *, 2.0 * departures / NULLIF(opening + closing, 0) AS turnover,
       opening + hires - departures - closing AS balance_check
FROM counts
ORDER BY year, department = 'TOTAL', department;

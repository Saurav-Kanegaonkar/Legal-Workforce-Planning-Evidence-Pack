-- SQL validation checks for the Legal Workforce Planning Evidence Pack.
-- Designed for SQLite after importing the CSV files with matching table names.

-- 1. Roster keys should be unique.
SELECT employee_id, COUNT(*) AS row_count
FROM workforce_roster
GROUP BY employee_id
HAVING COUNT(*) > 1;

-- 2. Workload records should have positive estimated hours and mapped Legal areas.
SELECT legal_area, COUNT(*) AS bad_rows
FROM legal_workload_intake
WHERE legal_area IS NULL OR estimated_hours <= 0
GROUP BY legal_area;

-- 3. Attrition and mobility events should map to known employees.
SELECT e.employee_id, COUNT(*) AS orphan_events
FROM attrition_and_mobility_events e
LEFT JOIN workforce_roster r ON e.employee_id = r.employee_id
WHERE r.employee_id IS NULL
GROUP BY e.employee_id;

-- 4. Open-role aging queue for planning governance.
SELECT legal_area,
       COUNT(*) AS open_roles,
       SUM(CASE WHEN days_open > 75 THEN 1 ELSE 0 END) AS aged_open_roles,
       ROUND(AVG(days_open), 1) AS avg_days_open
FROM vacancy_pipeline
WHERE recruiting_stage <> 'Filled'
GROUP BY legal_area
ORDER BY aged_open_roles DESC, avg_days_open DESC;

-- 5. Forecast demand should be positive by Legal area and month.
SELECT month, legal_area, forecast_workload_hours, funded_fte_plan
FROM planning_forecast
WHERE forecast_workload_hours <= 0 OR funded_fte_plan <= 0;

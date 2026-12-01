-- Your first SQL. Run it in DuckDB (see SETUP.md), from the project folder.
-- DuckDB can query a CSV file directly. No server, no import step.

-- 1) Look at 10 rows (replace the file name with your actual file)
SELECT *
FROM read_csv('data/raw/eia/EIA930_BALANCE_*.csv', union_by_name = true)
WHERE "UTC Time at End of Hour" >= '2026-01-01 01:00:00'
LIMIT 500;

-- 2) YOUR TURN: count the rows.
SELECT COUNT(*)
FROM electricity_demand;
-- 3) YOUR TURN: find the first and last timestamp (hint: MIN, MAX).
SELECT
    MIN("UTC Time at End of Hour") AS first_time,
    MAX("UTC Time at End of Hour") AS last_time
FROM electricity_demand;
-- 4) YOUR TURN: average demand by hour of day (hint: GROUP BY).
SELECT
    hour("Local Time at End of Hour") AS hour_of_day,
    AVG("Demand (MW)")                AS avg_demand_mw
FROM electricity_demand
GROUP BY hour_of_day
ORDER BY hour_of_day;
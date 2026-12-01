CREATE OR REPLACE TABLE electricity_demand AS
SELECT *
FROM read_csv('data/raw/eia/EIA930_BALANCE_*.csv', union_by_name = true)
WHERE "Balancing Authority" = 'ERCO'
  AND "UTC Time at End of Hour" >= '2019-12-01';



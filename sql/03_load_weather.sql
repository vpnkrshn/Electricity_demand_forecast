CREATE OR REPLACE TABLE raw_weather AS
WITH unpacked AS (
    SELECT
        lower(regexp_extract(filename, '([A-Za-z_]+)\.json$', 1)) AS city,       -- "houston" from the file name
        UNNEST(hourly.time)                 AS time_text,
        UNNEST(hourly.temperature_2m)       AS temperature_c,
        UNNEST(hourly.relative_humidity_2m) AS humidity_pct,
        UNNEST(hourly.precipitation)        AS precipitation_mm,
        UNNEST(hourly.wind_speed_10m)       AS wind_kmh
    FROM read_json('data/raw/weather/*.json', filename = true)
)
SELECT
    DISTINCT city,
    strptime(time_text, '%Y-%m-%dT%H:%M') AS time_utc,               -- text → real timestamp
    temperature_c, humidity_pct, precipitation_mm, wind_kmh
FROM unpacked;  
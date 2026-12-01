"""Download historical hourly weather for the balancing authority's region.

YOU write the code. Follow the steps, and log each choice in DECISIONS.md.

Source: Weather data by Open-Meteo.com (https://open-meteo.com/), CC BY 4.0.
Docs (use the page to build your request URL): https://open-meteo.com/en/docs/historical-weather-api
Archive endpoint: https://archive-api.open-meteo.com/v1/archive
"""

# STEP 1: A grid covers a huge area but weather is per point. Decide which location(s)
#         represent the demand (e.g. the 3-4 biggest cities in Texas). Log the reasoning.

# STEP 2: Choose the variables (temperature is a must; think about humidity and others).

# STEP 3: Request the SAME date range and time zone as your demand data.

# STEP 4: Save the raw response to data/raw/weather/ (one file per location).

# STEP 5: Sanity check: rows, date range, missing values.
#         Respect the free-tier limits (non-commercial use, under 10,000 calls a day).

from datetime import date, timedelta
from pathlib import Path

import requests

URL = "https://archive-api.open-meteo.com/v1/archive"
OUT_DIR = Path("data/raw/weather")
START = "2019-12-01"
END = (date.today() - timedelta(days=7)).isoformat()   # archive lags a few days
VARIABLES = "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m"

CITIES = {
    "houston": (29.76, -95.37),
    "dallas": (32.78, -96.80),
    "san_antonio": (29.42, -98.49),
    "austin": (30.27, -97.74),      #  your blank: add Cities with "city_name": (lattitude,longitude)
}


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for name, (lat, lon) in CITIES.items():
        params = {
            "latitude": lat,
            "longitude": lon,
            "start_date": START,
            "end_date": END,
            "hourly": VARIABLES,
            "timezone": "GMT",          # UTC, to match the demand data
        }
        response = requests.get(URL, params=params, timeout=300)
        response.raise_for_status()
        path = OUT_DIR / f"{name}.json"
        path.write_text(response.text, encoding="utf-8")
        print(f"saved  {path.name}  ({len(response.text) / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
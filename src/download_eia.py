"""Download hourly electricity demand (EIA-930) for one balancing authority.

YOU write the code. Follow the steps, and log each choice in DECISIONS.md.

Source: U.S. Energy Information Administration, Form EIA-930 (public domain).
Grid Monitor (bulk files under the "Download the Data" tab): https://www.eia.gov/electricity/gridmonitor/
Field definitions: https://www.eia.gov/electricity/930-content/about.html
"""

# STEP 1: Decide HOW to get the data, and write the reason in DECISIONS.md:
#   Option A: bulk CSV files from the Grid Monitor "Download the Data" tab (no key needed)
#   Option B: the EIA Open Data API (needs a free API key; store it in a .env file, NEVER in code)

# STEP 2: Choose the balancing authority (suggested: ERCOT, code "ERCO") and the years (3+ years).

# STEP 3: Download the files into data/raw/eia/ and do NOT edit them afterwards.

# STEP 4: Print a quick sanity check: number of rows, first and last timestamp,
#         and how many hours are missing.

# STEP 5: Note the time zone of the timestamps (UTC or local?). This will matter later.

from datetime import date
from pathlib import Path

import requests

URL = "https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_{year}_{half}.csv"
OUT_DIR = Path("data/raw/eia")
HALVES = ["Jan_Jun", "Jul_Dec"]
FIRST_YEAR = 2015                      # ← your blank: the first year you downloaded


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)       # create the folder if missing
    today = date.today()
    current_half = "Jan_Jun" if today.month <= 6 else "Jul_Dec"

    for year in range(FIRST_YEAR, today.year + 1):   # +1 because range() stops before the end
        for half in HALVES:
            is_current = (year == today.year and half == current_half)
            is_future = (year == today.year and half == "Jul_Dec" and current_half == "Jan_Jun")
            if is_future:
                continue                              # that file doesn't exist yet
            if year == 2015 and half == "Jan_Jun":
                continue                              # EIA-930 data starts July 2015
            url = URL.format(year=year, half=half)    # fill the pattern
            path = OUT_DIR / url.split("/")[-1]       # filename = last part of the URL

            if path.exists() and not is_current:
                print(f"skip   {path.name}")
                continue

            response = requests.get(url, timeout=300) # download (big files, so a long timeout)
            response.raise_for_status()               # stop with an error if the download failed
            if response.content.lstrip()[:1] == b"<":
                raise ValueError(f"{url} returned a web page, not a CSV")
            path.write_bytes(response.content)        # save to disk
            print(f"saved  {path.name}  ({len(response.content) / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
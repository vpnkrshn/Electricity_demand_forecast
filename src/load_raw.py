"""Load raw ERCOT demand from the EIA CSV files into DuckDB."""
import duckdb
from pathlib import Path

con = duckdb.connect("electricity.duckdb")                 # 1. connect (creates the file if missing)

query = Path("sql/02_load_raw.sql").read_text()           # 2. read the SQL file as text
con.execute(query)                                         # 3. run it

rows = con.execute("SELECT COUNT(*) FROM electricity_demand").fetchone()[0]
print(f"raw_demand loaded: {rows:,} rows")                # 4. check

con.execute(Path("sql/03_load_weather.sql").read_text())
print(con.execute("SELECT COUNT(*) FROM raw_weather").fetchone()[0], "weather rows")

con.close()                                                # 5. close
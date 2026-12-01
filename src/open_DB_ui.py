"""Open the DuckDB UI on this project's database. Run from the project folder."""

import duckdb

con = duckdb.connect("electricity.duckdb")
con.sql("CALL start_ui()")
input("DuckDB UI running in your browser. Press Enter here to stop.")
con.close()
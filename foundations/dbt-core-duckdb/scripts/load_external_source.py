import duckdb

with duckdb.connect('retail.duckdb') as con:
    con.execute("""
        CREATE SCHEMA IF NOT EXISTS raw
    """)

    con.execute("""
        CREATE OR REPLACE TABLE raw.orders AS
        SELECT *
        FROM read_csv_auto('seeds/raw_orders.csv')
    """)

    con.sql("SELECT * FROM raw.orders").show()
"""Load the transformed MRTS dataset (data/mrts_transformed.csv) into MySQL.

The transform step was done upstream: the raw Census Bureau workbook (one column per
month) was reshaped into one row per business kind x month, with a `type` column for
adjusted / not-adjusted series and note rows removed. The last CSV column holds the
generated INSERT statement for each row.

Usage:
    export MYSQL_HOST=127.0.0.1 MYSQL_USER=root MYSQL_PASSWORD=...
    python load_mrts.py
"""
import csv
import os
from pathlib import Path

import mysql.connector

HERE = Path(__file__).parent


def main() -> None:
    cnx = mysql.connector.connect(
        host=os.environ.get("MYSQL_HOST", "127.0.0.1"),
        port=int(os.environ.get("MYSQL_PORT", "3306")),
        user=os.environ.get("MYSQL_USER", "root"),
        password=os.environ.get("MYSQL_PASSWORD", ""),
    )
    cursor = cnx.cursor()

    for statement in (HERE / "sql" / "01_schema.sql").read_text().split(";"):
        if statement.strip():
            cursor.execute(statement)

    inserted = 0
    with open(HERE / "data" / "mrts_transformed.csv", encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=";")
        next(reader)  # header
        for row in reader:
            insert = row[-1].strip() if row else ""
            if insert.upper().startswith("INSERT"):
                cursor.execute(insert.rstrip(";"))
                inserted += 1

    cnx.commit()
    cursor.close()
    cnx.close()
    print(f"Loaded {inserted} rows into mrts.mrts")


if __name__ == "__main__":
    main()

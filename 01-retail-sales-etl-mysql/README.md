# 01 · Retail Sales ETL & Analysis (MySQL + Python)

End-to-end ETL and analysis of the U.S. Census Bureau **Monthly Retail Trade Survey (MRTS)**, 2019–2021, to understand consumer spending patterns across retail and food-service categories.

## What I built

- **Extract / Transform:** reshaped the raw Census workbook (one column per month, notes mixed with data) into a tidy, vertical table: one row per *business kind × month × year*, with a `type` column separating adjusted from non-adjusted series and all non-data rows removed (`data/mrts_transformed.csv`, 2,678 rows).
- **Load:** MySQL schema (`sql/01_schema.sql`) plus a loader script (`load_mrts.py`) that builds the database from the transformed file.
- **Analysis:** SQL in MySQL Workbench and pandas/Matplotlib in Python to answer business questions:
  - How did total retail and food-service sales trend month by month and year over year?
  - Bookstores vs. sporting goods vs. hobby/toy/game stores: which grew fastest, and is there seasonality?
  - Women's vs. men's clothing: how did each category's share and percentage change evolve, especially around 2020?
  - Rolling time windows to smooth seasonality and compare categories.

The full write-up (abstract, ETL steps, queries, charts and interpretation) is in [`mrts_retail_analysis.ipynb`](mrts_retail_analysis.ipynb).

## Stack

MySQL 8 · Python · pandas · Matplotlib · SQL (aggregations, filtering, ranking)

## Run it

```bash
cp .env.example .env              # set MYSQL_PASSWORD
docker compose up -d              # local MySQL 8
pip install -r requirements.txt
export $(cat .env) && python load_mrts.py
jupyter notebook mrts_retail_analysis.ipynb
```

## Notes

- Source data: [U.S. Census Bureau – Monthly Retail Trade](https://www.census.gov/retail/index.html).
- The notebook was originally run against a local MySQL instance; outputs were cleared and credentials moved to environment variables for publication.

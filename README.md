# Data Engineering Portfolio · MIT xPRO Professional Certificate

Hands-on projects from the **MIT xPRO Professional Certificate in Data Engineering** (2023–2024), curated and documented as a portfolio. They cover the full path from raw data to insight: ETL, relational and NoSQL storage, change data capture, distributed and parallel processing, orchestration, streaming and machine learning.

**Luiz Augusto Reis Akutsu** · Data & AI Engineering Lead · [LinkedIn](https://www.linkedin.com/in/luizakutsu)

## Projects

| # | Project | Highlights | Stack |
|---|---|---|---|
| 01 | [Retail Sales ETL & Analysis](01-retail-sales-etl-mysql) | Census MRTS data reshaped, loaded to MySQL and analyzed for trends, seasonality and category share | MySQL · Python · pandas · Matplotlib |
| 02 | [Flask Bookstore Web App](02-flask-bookstore-web-app) | Sessions, auth decorator, cookie-based cart, file upload, containerized | Flask · Jinja2 · Docker |
| 03 | [Polyglot Persistence Pipeline](03-polyglot-persistence-pipeline) | One relational source replicated to document, key-value and wide-column stores every 5 s | MySQL · MongoDB · Redis · Cassandra · Docker Compose |
| 04 | **[MBTA Real-Time CDC Pipeline](04-mbta-realtime-cdc-pipeline)** ⭐ | Live bus positions → MySQL → **Debezium CDC** → MongoDB, live map, 12-hour route analysis (~41 min average trip) | Python · Flask · MySQL · Debezium · Spring Boot · MongoDB |
| 05 | [Hadoop MapReduce: Sales per Country](05-hadoop-mapreduce-sales) | Java MapReduce job on a Dockerized HDFS/YARN cluster | Java · Hadoop · HDFS · YARN |
| 06 | [Airflow Web-Scraping Pipeline](06-airflow-web-scraping-pipeline) | 6-task DAG: scrape → parse → clean → count → D3 bubble chart | Airflow · BeautifulSoup · D3.js · Docker |
| 07 | [Parallel Computing with Dask & Streaming](07-parallel-computing-dask-streaming) | Dask vs. NumPy/pandas benchmarks on 25M rows, framed TCP streaming | Dask · NumPy · pandas · sockets |
| 08 | [Machine Learning Fundamentals](08-machine-learning-fundamentals) | Naïve Bayes spam filter (98.9% accuracy), K-Means, Q-learning navigation | scikit-learn · NumPy |
| 09 | [IoT Streaming: MQTT & Kafka](09-iot-streaming-mqtt-kafka) | Sensor telemetry over MQTT to ThingsBoard; GPS events through Kafka to a Node.js consumer | MQTT · Kafka · Node.js · Docker |

## Skills map

| Area | Where |
|---|---|
| ETL / data modeling | 01, 03, 04, 06 |
| SQL & relational databases | 01, 03, 04 |
| NoSQL (document, key-value, wide-column) | 03, 04 |
| Change data capture & event streaming | 04, 07, 09 |
| Distributed & parallel processing | 05, 07 |
| Orchestration | 06 |
| APIs & web services | 02, 04, 09 |
| Containers | 02, 03, 04, 05, 06, 09 |
| Machine learning | 08 |

## Conventions

- Every project has its own `README.md` with architecture, results and run instructions.
- Credentials are never committed. Copy `.env.example` to `.env` where provided.
- Notebooks keep their original outputs where they show results. Large raw datasets are linked rather than included.
- Projects were originally built in 2023–2024 during the program. In 2026 the repository was curated for publication: secrets moved to environment variables, Docker Compose files added, and a few incomplete pieces finished. Each project README lists what changed.

## Current work

In production today I build GenAI agents with RAG on Databricks and lead a Connected Car data & AI squad. That work is proprietary, so this repository focuses on the engineering foundations behind it.

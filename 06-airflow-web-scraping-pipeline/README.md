# 06 · Airflow Pipeline: MIT Course Catalog → Word Frequencies → D3

An **Apache Airflow** DAG that scrapes the MIT course catalog, extracts and cleans course titles, counts word frequencies, and publishes the result to an interactive **D3.js** bubble chart. Airflow runs in Docker (webserver, scheduler, Celery worker, Postgres metadata DB, Redis broker).

```
task_zero    install deps (BashOperator)
   └► task_one    pull catalog pages      (urllib, polite 15 s delay)
        └► task_two    combine pages
             └► task_three  extract <h3> titles (BeautifulSoup)
                  └► task_four   clean text (regex)
                       └► task_five   count words → words.json + words.js → viz/index.html
```

## What it shows

- Orchestrating an ETL pipeline as a dependency graph of tasks, scheduled daily with retries.
- Web scraping and text cleaning in Python (BeautifulSoup, regex, `collections.Counter`).
- Delivering the output to a front-end visualization (D3 force-layout bubble chart, bubble size = word frequency).

## Stack

Apache Airflow 2 · Python · BeautifulSoup · Docker Compose (CeleryExecutor, Postgres, Redis) · D3.js

## Run it

```bash
mkdir -p ./logs ./plugins && echo "AIRFLOW_UID=$(id -u)" > .env
docker compose up airflow-init && docker compose up -d
# open http://localhost:8080, enable and trigger the "mit_course_catalog" DAG

cp dags/data/words.js viz/words.js            # publish the latest counts
python -m http.server -d viz 8000             # open http://localhost:8000
```

## Notes

- Built during the MIT xPRO Data Engineering program (Module 23: orchestration with Airflow).
- `docker-compose.yaml` is the official Apache Airflow quick-start file (local development only; default credentials `airflow`/`airflow`).
- The steps outside Airflow (combine → titles → clean → count) can be tested locally against saved HTML pages.

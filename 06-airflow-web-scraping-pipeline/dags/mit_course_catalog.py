"""Airflow DAG: scrape the MIT course catalog, extract course titles, clean them,
count word frequencies and publish the result for a D3 bubble-chart visualization.

task_zero  install dependencies
task_one   pull catalog pages (polite 15 s delay between requests)
task_two   combine pages into one document
task_three extract course titles (<h3>) with BeautifulSoup
task_four  clean titles (punctuation, digits, one-letter tokens)
task_five  count words and write words.json + viz/words.js
"""
import glob
import json
import os
import re
import time
import urllib.request
from collections import Counter

from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago

DATA_DIR = os.environ.get("CATALOG_DATA_DIR", "/opt/airflow/dags/data")
VIZ_DIR = os.environ.get("CATALOG_VIZ_DIR", DATA_DIR)
URLS = [
    "http://student.mit.edu/catalog/m1a.html",
    "http://student.mit.edu/catalog/m1b.html",
    "http://student.mit.edu/catalog/m1c.html",
]


def _path(name):
    os.makedirs(DATA_DIR, exist_ok=True)
    return os.path.join(DATA_DIR, name)


def _store_json(data, name):
    with open(_path(name), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    print(f"Wrote file: {name}")


def catalog():
    for url in URLS:
        filename = url[url.rfind("/") + 1:]
        with urllib.request.urlopen(url) as response:
            data = response.read()
        with open(_path(filename), "wb") as f:
            f.write(data)
        print(f"Pulled: {filename}")
        time.sleep(15)


def combine():
    with open(_path("combo.txt"), "w", encoding="utf-8") as outfile:
        for file in sorted(glob.glob(_path("*.html"))):
            with open(file, "r", encoding="utf-8", errors="ignore") as infile:
                outfile.write(infile.read())


def titles():
    from bs4 import BeautifulSoup

    with open(_path("combo.txt"), "r", encoding="utf-8") as f:
        html = f.read().replace("\n", " ").replace("\r", "")
    soup = BeautifulSoup(html, "html.parser")
    _store_json([h3.text.strip() for h3 in soup.find_all("h3")], "titles.json")


def clean():
    with open(_path("titles.json"), "r", encoding="utf-8") as f:
        raw = json.load(f)
    cleaned = [re.sub(r"\d+", "", re.sub(r"[^\w\s]", "", t)) for t in raw]
    cleaned = [" ".join(w for w in t.split() if len(w) > 1 and w.isalpha()) for t in cleaned]
    _store_json(cleaned, "titles_clean.json")


def count_words():
    with open(_path("titles_clean.json"), "r", encoding="utf-8") as f:
        cleaned = json.load(f)
    counts = Counter(w.lower() for t in cleaned for w in t.split())
    _store_json(counts, "words.json")
    os.makedirs(VIZ_DIR, exist_ok=True)
    with open(os.path.join(VIZ_DIR, "words.js"), "w", encoding="utf-8") as f:
        f.write("scores = " + json.dumps(counts, indent=4) + ";\n")


with DAG(
    "mit_course_catalog",
    start_date=days_ago(1),
    schedule_interval="@daily",
    catchup=False,
) as dag:
    t0 = BashOperator(task_id="task_zero", bash_command="pip install beautifulsoup4", retries=2)
    t1 = PythonOperator(task_id="task_one", python_callable=catalog)
    t2 = PythonOperator(task_id="task_two", python_callable=combine)
    t3 = PythonOperator(task_id="task_three", python_callable=titles)
    t4 = PythonOperator(task_id="task_four", python_callable=clean)
    t5 = PythonOperator(task_id="task_five", python_callable=count_words)

    t0 >> t1 >> t2 >> t3 >> t4 >> t5

# 04 · MBTA Real-Time Bus Pipeline with Change Data Capture

**Capstone project.** A streaming-style pipeline that tracks Boston's MBTA Route 1 buses in real time, stores every position snapshot in MySQL, captures each change with **Debezium CDC** into MongoDB, and analyzes 12 hours of collected data.

![Bus positions by direction](docs/bus_locations_by_direction.png)

## Architecture

```
MBTA v3 API ──(every 10 s)──► ingestion/server.py ──► MySQL (MBTAdb.mbta_buses)
                                   │                         │ binlog
                                   ▼                         ▼
                          live Mapbox map :3000     Debezium embedded engine (Spring Boot)
                                                             │ change events
                                                             ▼
                                                   MongoDB (mbta.bus_changes)

MySQL ──► analysis/mbta_route1_analysis.ipynb (pandas · seaborn)
```

| Component | What it does |
|---|---|
| `ingestion/` | Python + Flask service. Polls the MBTA API every 10 s, writes 11 attributes per vehicle (position, bearing, status, stop sequence, direction, occupancy, speed) to MySQL and serves a live map. |
| `mysql/` | MySQL 8 image with the `mbta_buses` schema, the system of record. |
| `cdc-debezium/` | Spring Boot app running the **embedded Debezium MySQL connector**. Reads the binlog and stores every insert/update/delete as a document in MongoDB, without polling the source table. |
| `analysis/` | Notebook analyzing 12 hours of collected data. |

## Results (12 hours of Route 1 data)

- **Average time to complete the route: ~41 minutes**, measured as the time between consecutive direction changes of the same vehicle.
- Occupancy distribution, direction split and a reconstructed route map from raw GPS points ([`docs/`](docs)).
- Known limitation: the first-to-last-stop speed estimate in section 4 (0.41 km/h) is not realistic, because it pairs stops across different trips of the same vehicle. The next step is to segment trips by `direction_id` change before computing distance over time.

## Stack

Python · Flask · REST APIs · MySQL 8 · Debezium (CDC) · Java / Spring Boot · Maven · MongoDB · Docker Compose · pandas · seaborn · Mapbox GL

## Run it

```bash
cp .env.example .env                 # set MYSQL_PASSWORD and MAPBOX_TOKEN
docker compose up -d --build         # MySQL + MongoDB + Debezium CDC service

cd ingestion
pip install -r requirements.txt
export $(cat ../.env) && python server.py        # http://localhost:3000

# watch CDC events arriving in MongoDB
docker compose exec some-mongo mongosh mbta --eval 'db.bus_changes.countDocuments()'
```

## Notes

- Built during the MIT xPRO Data Engineering program (Modules 14–16: CDC with Debezium, MBTA real-time project).
- The Spring Boot/Debezium skeleton is based on an MIT-licensed template by kogsio (see `cdc-debezium/LICENSE`).
- 2026 clean-up for publication: MySQL schema aligned with all ingested fields, MongoDB sink completed in the CDC listener, credentials and tokens moved to environment variables, Docker Compose added.

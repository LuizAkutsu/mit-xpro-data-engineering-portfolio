# 03 · Polyglot Persistence Pipeline (MySQL · MongoDB · Redis · Cassandra)

A small replication pipeline that writes to a relational **system of record** and propagates the latest state to three NoSQL stores, each chosen for what it does best. All four databases run in Docker.

```
              every 5 s
 scheduler.py ─────────► MySQL (posts)            relational · source of truth
       │                    │ latest 5 rows
       ├────────────────────┼──────► MongoDB        document · idempotent upserts
       ├────────────────────┼──────► Redis          key-value · LastInsertDate cache
       └────────────────────┴──────► Cassandra      wide-column · max timestamp
       ▼
   verification read from every store
```

## What it shows

- Choosing a data model per access pattern: relational for transactions, document for flexible replicas, key-value for hot reads, wide-column for scalable writes.
- Idempotent writes (`update_one(..., upsert=True)`), conditional updates in Cassandra (`IF EXISTS`), and a reset command that clears all four stores.
- Container provisioning both declaratively (`docker-compose.yml`) and programmatically (`create_containers.py`).

## Stack

Python · MySQL 8 · MongoDB · Redis · Apache Cassandra · Docker / Docker Compose

## Run it

```bash
cp .env.example .env                         # set MYSQL_PASSWORD
docker compose up -d
docker compose exec cassandra cqlsh -f /init/cassandra.cql   # once Cassandra is healthy (~1 min)
pip install -r requirements.txt
cd pipeline && export $(cat ../.env) && python scheduler.py
python scheduler.py -clear                   # reset all stores
```

## Notes

- Built during the MIT xPRO Data Engineering program (Modules 12–13: NoSQL databases and containerized data stores).
- 2026 clean-up for publication: credentials and hosts moved to environment variables, SQL/CQL parameterized, deprecated driver calls updated, one connection module per store.

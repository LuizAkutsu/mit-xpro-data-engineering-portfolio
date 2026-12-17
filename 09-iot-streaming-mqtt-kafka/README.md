# 09 · IoT Streaming with MQTT (ThingsBoard) and Kafka

Two event-streaming patterns for sensor and vehicle data, each running in Docker:

```
MQTT  · simulated DHT11 sensor ──MQTT (QoS 1)──► ThingsBoard ──► device dashboards
Kafka · simulated vehicle GPS  ──JSON events──► Kafka topic "vehicle_coordinates" ──► Node.js consumer (REST)
```

| Folder | What it does |
|---|---|
| `mqtt-thingsboard/` | Python publisher sends temperature/humidity telemetry every 3 s over MQTT to a ThingsBoard IoT platform (Postgres-backed) running in Docker. |
| `kafka/producer/` | Python producer creates the topic if needed and streams drifting GPS coordinates as JSON. |
| `kafka/consumer-node/` | Express + `node-rdkafka` service. `GET /consumer` subscribes to the topic and logs each event with partition and offset. |
| `kafka/docker-compose.yml` | Confluent Platform stack: ZooKeeper, Kafka broker, Schema Registry and supporting services. |

## What it shows

- Publish/subscribe messaging for IoT: MQTT topics, QoS and device access tokens.
- Kafka fundamentals: topics, partitions, offsets, consumer groups, JSON serialization, and producers and consumers in two languages.
- Choosing the protocol for the job: lightweight MQTT for constrained devices, Kafka for durable, replayable event streams.

## Stack

Python · paho-mqtt · kafka-python · Node.js · Express · node-rdkafka · Apache Kafka (Confluent Platform) · ThingsBoard · Docker Compose

## Run it

```bash
pip install -r requirements.txt

# MQTT → ThingsBoard (UI on http://localhost:8080; create a device and use its token)
docker compose -f mqtt-thingsboard/docker-compose.yml up -d
THINGSBOARD_TOKEN=<device-token> python mqtt-thingsboard/publish_telemetry.py

# Kafka
docker compose -f kafka/docker-compose.yml up -d
python kafka/producer/publish_vehicle_coordinates.py
cd kafka/consumer-node && npm install && npm start      # then open http://localhost:5000/consumer
```

## Notes

- Built during the MIT xPRO Data Engineering program (Module 24: IoT and streaming).
- `myconsumer.js` is adapted from Confluent's Apache-2.0 example (header kept).
- 2026 clean-up for publication: Kafka producer and REST consumer completed (topic, payload and coordinate simulation), configuration moved to environment variables.

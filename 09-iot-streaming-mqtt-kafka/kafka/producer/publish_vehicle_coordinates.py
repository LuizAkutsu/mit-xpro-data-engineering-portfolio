"""Simulated vehicle GPS: publishes a coordinate every 3 s to a Kafka topic as JSON."""
import json
import os
import random
import time

from kafka import KafkaProducer
from kafka.admin import KafkaAdminClient, NewTopic
from kafka.errors import TopicAlreadyExistsError

BOOTSTRAP = os.environ.get("KAFKA_BOOTSTRAP", "localhost:9092")
TOPIC = os.environ.get("KAFKA_TOPIC", "vehicle_coordinates")

# start near MIT and drift like a vehicle in traffic
lat, lon = 42.3601, -71.0942


def ensure_topic():
    admin = KafkaAdminClient(bootstrap_servers=[BOOTSTRAP])
    try:
        admin.create_topics([NewTopic(name=TOPIC, num_partitions=1, replication_factor=1)])
        print(f"Created topic {TOPIC}")
    except TopicAlreadyExistsError:
        print(f"Topic {TOPIC} exists")
    finally:
        admin.close()


def main():
    global lat, lon
    ensure_topic()
    producer = KafkaProducer(
        bootstrap_servers=[BOOTSTRAP],
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    )
    try:
        while True:
            lat += random.uniform(-0.0005, 0.0005)
            lon += random.uniform(-0.0005, 0.0005)
            event = {"longitude": round(lon, 6), "latitude": round(lat, 6), "ts": time.time()}
            producer.send(TOPIC, value=event)
            print(f"sent {event}")
            time.sleep(3)
    except KeyboardInterrupt:
        pass
    finally:
        producer.flush()
        producer.close()


if __name__ == "__main__":
    main()

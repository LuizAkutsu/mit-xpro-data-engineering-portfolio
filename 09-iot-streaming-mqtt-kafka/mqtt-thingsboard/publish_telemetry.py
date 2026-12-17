"""Simulated DHT11 sensor publishing temperature/humidity telemetry to ThingsBoard over MQTT."""
import json
import os
import random
import time

import paho.mqtt.client as mqtt

HOST = os.environ.get("THINGSBOARD_HOST", "localhost")
PORT = int(os.environ.get("THINGSBOARD_MQTT_PORT", "9883"))
ACCESS_TOKEN = os.environ.get("THINGSBOARD_TOKEN", "DHT11_DEMO_TOKEN")  # device token from ThingsBoard
TOPIC = "v1/devices/me/telemetry"


def main():
    client = mqtt.Client()
    client.username_pw_set(ACCESS_TOKEN)
    client.connect(HOST, PORT, keepalive=60)
    client.loop_start()
    try:
        while True:
            reading = {"temperature": random.randint(0, 100), "humidity": random.randint(50, 100)}
            client.publish(TOPIC, json.dumps(reading), qos=1)
            print(f"published {reading}")
            time.sleep(3)
    except KeyboardInterrupt:
        pass
    finally:
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    main()

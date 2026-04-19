import json
import random
import time
import os
from datetime import datetime, timezone
from azure.iot.device import IoTHubDeviceClient, Message
from dotenv import load_dotenv

load_dotenv()

# 从 .env 读取连接字符串
DEVICE_CONNECTIONS = {
    "Dow's Lake": os.getenv("DEVICE_CONNECTION_STRING_DOW"),
    "Fifth Avenue": os.getenv("DEVICE_CONNECTION_STRING_FIFTH"),
    "NAC": os.getenv("DEVICE_CONNECTION_STRING_NAC")
}

INTERVAL = int(os.getenv("INTERVAL", 10))


def get_status(ice):
    if ice > 30:
        return "Safe"
    elif ice > 20:
        return "Caution"
    else:
        return "Danger"


def generate_sensor_data(location):
    ice = round(random.uniform(20, 40), 1)

    return {
        "location": location,
        "iceThickness": ice,
        "surfaceTemperature": round(random.uniform(-8, 2), 1),
        "snowAccumulation": round(random.uniform(0, 10), 1),
        "externalTemperature": round(random.uniform(-15, 5), 1),
        "status": get_status(ice),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


def create_clients():
    clients = {}

    for location, conn_str in DEVICE_CONNECTIONS.items():
        if not conn_str:
            raise ValueError(f"Missing connection string for {location}")

        client = IoTHubDeviceClient.create_from_connection_string(conn_str)
        client.connect()
        clients[location] = client

    return clients


def main():
    clients = create_clients()
    print("Connected to IoT Hub for all devices.")

    try:
        while True:
            for location, client in clients.items():
                data = generate_sensor_data(location)
                payload = json.dumps(data)

                msg = Message(payload)
                msg.content_encoding = "utf-8"
                msg.content_type = "application/json"

                client.send_message(msg)

                print(f"[{location}] Sent: {payload}")

            print("-" * 40)
            time.sleep(INTERVAL)

    except KeyboardInterrupt:
        print("Stopping simulator...")

    finally:
        for client in clients.values():
            client.disconnect()

        print("Disconnected all clients.")


if __name__ == "__main__":
    main()
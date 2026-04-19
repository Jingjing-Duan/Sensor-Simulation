# Rideau Canal Sensor Simulation

This project simulates IoT sensor devices for the Rideau Canal and sends real-time telemetry data to Azure IoT Hub.

It is designed as a data source for a real-time monitoring system.

---

## Project Overview

The simulator generates environmental data for multiple canal locations, including:

- Ice thickness
- Surface temperature
- Snow accumulation
- External temperature

Each simulated device represents a physical location along the Rideau Canal and continuously sends data to Azure IoT Hub.

---

## Features

- Simulates multiple IoT devices (3 locations)
- Generates real-time sensor data
- Sends telemetry to Azure IoT Hub
- Outputs structured JSON messages
- Includes safety status (Safe / Caution / Danger)

---

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```  

### 2. Configure environment variables  
Create a .env file based on .env.example

### 3. Run the Simulator
    python sensor_simulator.py


## Sample Output

{  
  "location": "Dow's Lake",  
  "iceThickness": 32.5,  
  "surfaceTemperature": -4.2,  
  "snowAccumulation": 3.1,  
  "externalTemperature": -10.6,  
  "timestamp": "2026-04-19T01:33:29.268679+00:00"  
}  
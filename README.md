# Rideau Canal Sensor Simulation

## 1. Overview

This project simulates IoT sensor devices for the Rideau Canal.

The simulator generates environmental data such as ice thickness, temperature, and snow accumulation, and sends the data to Azure IoT Hub in real time.

### Technologies Used
- Python  
- Azure IoT Device SDK (`azure-iot-device`)  
- python-dotenv  

---

## 2. Prerequisites

- Python 3.8 or higher  
- Azure account  
- Azure IoT Hub created  
- Three registered IoT devices (one per location)  

---

## 3. Installation

Clone the repository:

```bash
git clone https://github.com/your-repo/sensor-simulation
cd sensor-simulation
```

Install dependencies:
```bash
pip install -r requirements.txt
```  
---

## 4. Configuration

Create a `.env` file based on `.env.example`:

```env
DEVICE_CONNECTION_STRING_DOW=
DEVICE_CONNECTION_STRING_FIFTH=
DEVICE_CONNECTION_STRING_NAC=
INTERVAL=10
```

- Each device requires its own connection string  
- Make sure variable names match the code  
- Do NOT commit `.env` to GitHub  

---

## 5. Usage

Run the simulator:

```bash
python sensor_simulator.py
```


The simulator will:
- Connect to Azure IoT Hub  
- Generate sensor data at regular intervals  
- Send telemetry data for each location  

---

## 6. Code Structure

### Main File
- `sensor_simulator.py`  
  The main script that runs the simulation and sends data  

---

### Key Components

#### `generate_sensor_data(location)`
Generates random sensor values for a specific location.

#### `get_status(iceThickness)`
Determines safety status based on ice thickness.

#### `create_clients()`
Creates IoT Hub device clients using connection strings.

#### `main()`
Runs the simulation loop and sends data continuously.

---

## 7. Sensor Data Format

### JSON Schema

Each message contains:

- location  
- iceThickness  
- surfaceTemperature  
- snowAccumulation  
- externalTemperature  
- status  
- timestamp  

---

### Example Output

```json
{
  "location": "Dow's Lake",
  "iceThickness": 32.4,
  "surfaceTemperature": -4.1,
  "snowAccumulation": 2.5,
  "externalTemperature": -10.2,
  "timestamp": "2026-04-19T01:33:29.268679+00:00"
}
```

## 8. Troubleshooting

### Issue 1: ModuleNotFoundError

**Cause:** Required package is not installed  

**Solution:**
```bash
python -m pip install python-dotenv azure-iot-device
```

### Issue 2: Missing connection string

**Cause:** `.env` file is missing or not configured  

**Solution:**
- Make sure a `.env` file exists in the project root  
- Fill in all connection string values  
- Ensure variable names match the code  

---

### Issue 3: IoT Hub connection failed

**Cause:** Invalid or incorrect connection string  

**Solution:**
- Verify connection strings in Azure IoT Hub  
- Regenerate keys if necessary  
- Check device registration  

---

### Issue 4: Data not sending

**Cause:** Device client is not connected  

**Solution:**
- Ensure `client.connect()` runs successfully  
- Check internet connection  
- Verify IoT Hub status  

---

### Issue 5: Environment variables not loading

**Cause:** `.env` file not detected  

**Solution:**
- Ensure `.env` file is in the same directory as the script  
- Check that `load_dotenv()` is called in the code  





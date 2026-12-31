# Virtual Sensor Monitor — Interface Specification

## 1. Overview
This specification defines the virtual data interface for a simulated multi-sensor monitoring system handling **Voltage**, **Current**, and **Temperature** telemetry.

## 2. Communication & Data Format
* **Transport Layer (Simulated):** Serial UART / JSON Telemetry Frame over local file input (`practice-data.csv`, `mock-input.json`).
* **Sampling Interval:** 1 sample per hour (ISO-8601 UTC timestamp format: `YYYY-MM-DDTHH:MM:SSZ`).

## 3. Data Schema & Units

| Field Name | Data Type | Unit | Constraints / Allowed Values | Description |
| :--- | :--- | :--- | :--- | :--- |
| `sample_id` | String | N/A | Format: `SAMPLE-XXXX` | Unique identifier for each telemetry reading |
| `timestamp` | String | ISO-8601 | UTC (`Z`) | Time when the sensor reading was captured |
| `sensor` | Enum / String | N/A | `voltage`, `current`, `temperature` | Virtual sensor channel identifier |
| `value` | Integer / Float | `V` / `A` / `°C` | `>= 0` | Measured sensor reading (`voltage` in Volts `V`, `current` in Amperes `A`, `temperature` in Celsius `°C`) |
| `threshold` | Integer / Float | `V` / `A` / `°C` | `> 0` | Upper operating limit for the corresponding sensor |
| `status` | Enum / String | N/A | `open`, `pending`, `closed` | Ticket/alert lifecycle state |

## 4. Threshold & Validation Logic
* **Normal State (`NORMAL`):** `value <= threshold`
* **Alert State (`THRESHOLD_EXCEEDED`):** `value > threshold`
*
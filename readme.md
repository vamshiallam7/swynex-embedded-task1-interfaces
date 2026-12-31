# SWYNEX Embedded Systems Internship — Task 1: Define Interfaces

## Original-to-Output Workflow
1. **Input Ingestion:** Reads raw sensor telemetry from `practice-data.csv` and `mock-input.json`.
2. **Interface Mapping:** Parses each record into a typed `SensorReading` structure with defined units (`V`, `A`, `°C`).
3. **Validation & Threshold Check:** Verifies schema integrity (`sensor` channel, `status` enum, non-negative values) and compares `value` against `threshold`.
4. **Output & Evidence:** Logs evaluated states (`NORMAL` vs. `THRESHOLD_EXCEEDED`) and verifies results against `validation-template.csv`.

## Assumptions
* `voltage` is measured in Volts (`V`), `current` in Amperes (`A`), and `temperature` in degrees Celsius (`°C`).
* All timestamps follow UTC (`Z`) format.
* A reading strictly greater than `threshold` triggers an alert.

## Setup & Reproduction
1. Ensure Python 3.10+ is installed locally.
2. Place `practice-data.csv` and `sensor_interface.py` in the same folder.
3. Run:
   ```bash
   python sensor_interface.py
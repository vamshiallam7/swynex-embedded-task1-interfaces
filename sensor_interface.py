import csv
from dataclasses import dataclass

VALID_SENSORS = {"voltage": "V", "current": "A", "temperature": "°C"}
VALID_STATUSES = {"open", "pending", "closed"}


@dataclass
class SensorReading:
    sample_id: str
    timestamp: str
    sensor: str
    value: float
    threshold: float
    status: str


def validate_row(row: dict) -> tuple[str, str]:
    required_fields = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]

    # T02: Check for missing or empty fields
    for field in required_fields:
        if field not in row or row[field] is None or str(row[field]).strip() == "":
            return "ERROR_MISSING_INPUT", f"Missing or empty field: {field}"

    sensor = row["sensor"].strip()
    status = row["status"].strip()

    # T03: Check sensor and status constraints
    if sensor not in VALID_SENSORS:
        return "ERROR_CONSTRAINT_VIOLATION", f"Unsupported sensor type: {sensor}"
    if status not in VALID_STATUSES:
        return "ERROR_CONSTRAINT_VIOLATION", f"Invalid status value: {status}"

    try:
        value = float(row["value"])
        threshold = float(row["threshold"])
    except ValueError:
        return "ERROR_CONSTRAINT_VIOLATION", "Non-numeric value or threshold"

    if value < 0 or threshold <= 0:
        return "ERROR_CONSTRAINT_VIOLATION", f"Value ({value}) or threshold ({threshold}) out of bounds"

    # T01: Normal input evaluation
    unit = VALID_SENSORS[sensor]
    state = "THRESHOLD_EXCEEDED" if value > threshold else "NORMAL"
    return state, f"{row['sample_id']} | {sensor}: {value}{unit} (Max: {threshold}{unit}) -> {state}"


def run_validation_suite(csv_path: str):
    print("=== RUNNING PRACTICE DATA ===")
    with open(csv_path, mode="r", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            code, msg = validate_row(row)
            print(f"[{code}] {msg}")

    print("\n=== RUNNING SYNTHETIC EDGE-CASE TESTS (T01, T02, T03) ===")
    synthetic_tests = [
        {"test_id": "T01", "sample_id": "SAMPLE-0001", "timestamp": "2026-01-01T08:00:00Z", "sensor": "voltage", "value": "42", "threshold": "60", "status": "open"},
        {"test_id": "T02", "sample_id": "SYN-0002", "timestamp": "2026-01-02T08:00:00Z", "sensor": "voltage", "value": "", "threshold": "60", "status": "open"},
        {"test_id": "T03", "sample_id": "SYN-0003", "timestamp": "2026-01-02T09:00:00Z", "sensor": "pressure", "value": "-10", "threshold": "50", "status": "open"},
    ]
    for test in synthetic_tests:
        tid = test.pop("test_id")
        code, msg = validate_row(test)
        print(f"{tid} -> [{code}] {msg}")


if __name__ == "__main__":
    run_validation_suite("practice-data.csv")
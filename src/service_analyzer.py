# Byte - AI Infrastructure Assistant
# Service Health Analyzer

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "examples" / "dns_failure.json"


def analyze_services(services):
    for service in services:
        name = service["Service"]
        status = service["Status"]

        if status == "Running":
            print(f"[OK] {name} is running.")

        elif status == "Stopped":
            print(f"[ALERT] {name} is stopped.")

        else:
            print(f"[WARNING] {name} status: {status}")


if __name__ == "__main__":
    with DATA_FILE.open("r", encoding="utf-8-sig") as file:
        services = json.load(file)

    print("=== Byte Infrastructure Health Check ===")
    analyze_services(services)


import requests
import json
from pathlib import Path


url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 12.97,
    "longitude": 77.59,
    "hourly": "temperature_2m,relative_humidity_2m",
    "forecast_days": 1,
    "timezone": "Asia/Kolkata",
}

response = requests.get(url, params=params, timeout=10)
response.raise_for_status()

data = response.json()

responses = response.raise_for_status()
times, temps, humidities = data["hourly"]["time"], data["hourly"]["temperature_2m"], data["hourly"]["relative_humidity_2m"]
clean_rows = []

for t, temp, hum in zip(times, temps, humidities): 
    clean_rows.append({
        "city": "Bengaluru",
        "timestamp": t,
        "temperature_c": temp,
        "humidity_pct": hum,
    })


print(clean_rows)


output_dir = Path("data/raw/")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "bengaluru.json"
with open(output_file, "w") as f:
    json.dump(data, f, indent=2)

output_dir = Path("data/silver")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "bengaluru_hourly.json"
with open(output_file, "w") as f:
    json.dump(clean_rows, f, indent=2)


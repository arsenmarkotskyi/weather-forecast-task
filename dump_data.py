from datetime import datetime, timedelta

import requests
import json

API_KEY = "38becd97154a490e942201955240612"
url = f"http://api.weatherapi.com/v1/forecast.json?key={API_KEY}&q=Kyiv&days=2&aqi=no&alerts=no"

resp = requests.get(url)
data = resp.json()

tomorrow = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

forecast_tomorrow = data["forecast"]["forecastday"][1]

with open("weather_dump.json", "w", encoding="utf-8") as f:
    json.dump(forecast_tomorrow, f, ensure_ascii=False, indent=2)



print(json.dumps(forecast_tomorrow, indent=2))

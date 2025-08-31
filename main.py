import requests
from prettytable import PrettyTable
from datetime import datetime, timedelta

API_KEY = "38becd97154a490e942201955240612"
BASE_URL = "http://api.weatherapi.com/v1/forecast.json"

cities = ["Chisinau", "Madrid", "Kyiv", "Amsterdam"]

tomorrow = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

table = PrettyTable()
table.field_names = ["City", "Date", "Min Temp (°C)", "Max Temp (°C)", "Humidity (%)", "Wind (kph)", "Wind Dir"]

for city in cities:
    params = {
        "key": API_KEY,
        "q": city,
        "days": 2,
        "aqi": "no",
        "alerts": "no"
    }
    response = requests.get(BASE_URL, params=params)
    data = response.json()

    forecast = data["forecast"]["forecastday"][1]
    day = forecast["day"]
    hour = forecast["hour"][0]

    table.add_row([
        city,
        tomorrow,
        day["mintemp_c"],
        day["maxtemp_c"],
        day["avghumidity"],
        day["maxwind_kph"],
        hour["wind_dir"]
    ])

print(table)

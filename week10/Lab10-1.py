import requests

def main():
    url = "https://api.open-meteo.com/v1/forecast"
    cities = [
        {"name": "基隆", "lat": 25.1276, "lon": 121.7392},
        {"name": "台北", "lat": 25.0330, "lon": 121.5654},
        {"name": "台中", "lat": 24.1477, "lon": 120.6736},
        {"name": "高雄", "lat": 22.6273, "lon": 120.3014},
    ]

    results = []

    print("===== 各縣市即時天氣查詢 =====")
    for city in cities:
        params = {
            "latitude": city["lat"],
            "longitude": city["lon"],
            "current_weather": True,
        }
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            current = data["current_weather"]
            temp = current["temperature"]
            windspeed = current["windspeed"]

            results.append({
                "city": city["name"],
                "temp": temp,
                "windspeed": windspeed,
            })
            print(f"{city['name']}：氣溫 {temp} °C，風速 {windspeed} km/h")
        except requests.RequestException as e:
            print(f"{city['name']}：查詢失敗 ({e})")

    if results:
        max_city = max(results, key=lambda x: x["temp"])
        min_city = min(results, key=lambda x: x["temp"])

        print()
        print("===== 氣溫比較 =====")
        print(f"最高氣溫：{max_city['city']} {max_city['temp']} °C")
        print(f"最低氣溫：{min_city['city']} {min_city['temp']} °C")


if __name__ == "__main__":
    main()

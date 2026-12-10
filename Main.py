import requests
from datetime import datetime

# Replace with your free API key from https://openweathermap.org
API_KEY = "YOUR_OPENWEATHER_API_KEY"
BASE_WEATHER_URL = "https://openweathermap.org"
BASE_FORECAST_URL = "https://openweathermap.org"


def get_current_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"  # Use "imperial" for Fahrenheit
    }
    try:
        response = requests.get(BASE_WEATHER_URL, params=params, timeout=10)
        data = response.json()

        if response.status_code != 200:
            print(f"\n[Error] {data.get('message', 'Could not fetch weather data.').capitalize()}")
            return

        city_name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        wind_speed = data["wind"]["speed"]
        condition = data["weather"][0]["description"].title()

        print("\n" + "=" * 42)
        print(f"   CURRENT WEATHER: {city_name.upper()}, {country}")
        print("=" * 42)
        print(f"  Condition   : {condition}")
        print(f"  Temperature : {temp:.1f}°C (Feels like {feels_like:.1f}°C)")
        print(f"  Humidity    : {humidity}%")
        print(f"  Wind Speed  : {wind_speed} m/s")
        print(f"  Pressure    : {pressure} hPa")
        print("=" * 42)

    except requests.exceptions.RequestException as e:
        print(f"\n[Network Error] Unable to connect to OpenWeather API: {e}")


def get_forecast(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    try:
        response = requests.get(BASE_FORECAST_URL, params=params, timeout=10)
        data = response.json()

        if response.status_code != 200:
            print(f"\n[Error] {data.get('message', 'Could not fetch forecast data.').capitalize()}")
            return

        city_name = data["city"]["name"]
        country = data["city"]["country"]

        print("\n" + "=" * 48)
        print(f"   5-DAY FORECAST (12:00 PM): {city_name.upper()}, {country}")
        print("=" * 48)

        shown_days = 0
        for entry in data["list"]:
            # Pick the midday forecast (12:00:00) for each upcoming day
            if "12:00:00" in entry["dt_txt"]:
                date_obj = datetime.strptime(entry["dt_txt"], "%Y-%m-%d %H:%M:%S")
                day_str = date_obj.strftime("%a, %d %b")
                temp = entry["main"]["temp"]
                humidity = entry["main"]["humidity"]
                desc = entry["weather"][0]["description"].title()
                print(f"  {day_str:<12} | {temp:>5.1f}°C | Hum: {humidity:>2}% | {desc}")
                shown_days += 1

        if shown_days == 0:
            print("  No midday forecast entries available right now.")
        print("=" * 48)

    except requests.exceptions.RequestException as e:
        print(f"\n[Network Error] Unable to connect to OpenWeather API: {e}")


def main():
    print("==========================================")
    print("      LIVE PYTHON WEATHER DASHBOARD       ")
    print("==========================================")

    if API_KEY == "YOUR_OPENWEATHER_API_KEY":
        print("\n[Note] Remember to replace YOUR_OPENWEATHER_API_KEY with your actual OpenWeatherMap API key!")

    while True:
        print("\n1. Check Current Weather")
        print("2. Check 5-Day Forecast")
        print("3. Full Weather Report (Current + Forecast)")
        print("4. Exit")

        choice = input("\nChoose an option (1-4): ").strip()

        if choice in {"1", "2", "3"}:
            city = input("Enter city name (e.g., Delhi, London, Tokyo): ").strip()
            if not city:
                print("[Warning] City name cannot be empty.")
                continue

            if choice == "1":
                get_current_weather(city)
            elif choice == "2":
                get_forecast(city)
            elif choice == "3":
                get_current_weather(city)
                get_forecast(city)

        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
  

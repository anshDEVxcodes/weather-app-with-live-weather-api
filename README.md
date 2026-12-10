# Live Weather App (OpenWeather API)

A Python command-line application that connects to the OpenWeatherMap REST API to fetch real-time city weather conditions, humidity, wind speed, and 5-day forecasts.

## Features
- **Real-Time Weather:** Fetches live temperature, "feels like" temperature, humidity, atmospheric pressure, and wind speed for any city.
- **5-Day Forecast:** Displays upcoming midday weather conditions and temperature trends.
- **Full Weather Report:** Combines current weather and the 5-day forecast in a single view.
- **Error Handling:** Gracefully handles invalid city names, missing API keys, and network timeouts.

## How to Run

1. **Clone or download the repository:**
   ```bash
   git clone https://github.com
   ```
2. **Navigate to the project folder:**
   ```bash
   cd weather-app-with-live-weather-api
   ```
3. **Install the required library:**
   ```bash
   pip install requests
   ```
4. **Add your OpenWeatherMap API key:**
   - Sign up for a free API key at [openweathermap.org](https://openweathermap.org).
   - Open `main.py` and replace `"YOUR_OPENWEATHER_API_KEY"` with your actual key.
5. **Run the application:**
   ```bash
   python main.py
   ```

## Requirements
- Python 3.x
- `requests` library
- 

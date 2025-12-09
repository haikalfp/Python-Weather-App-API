# 🌤️ Weather App

A simple Python command-line application that fetches and displays current weather information for any city using the OpenWeatherMap API.

## Features

- Get current weather for any city worldwide
- Displays temperature (Celsius), humidity, weather description, and wind speed
- Clean and user-friendly output
- Comprehensive error handling (invalid city, no internet, etc.)

## Prerequisites

- Python 3.7 or higher
- An OpenWeatherMap API key (free tier available)

## Getting Your API Key

1. Visit [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for a free account
3. Navigate to "API Keys" in your account dashboard
4. Copy your API key

## Installation

1. Clone or download this repository

2. Navigate to the project directory:
   ```bash
   cd "Weather App API"
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Option 1: Set API key as environment variable (recommended)

**Windows (PowerShell):**
```powershell
$env:OPENWEATHERMAP_API_KEY = "your_api_key_here"
python weather_app.py
```

**Windows (CMD):**
```cmd
set OPENWEATHERMAP_API_KEY=your_api_key_here
python weather_app.py
```

**Linux/macOS:**
```bash
export OPENWEATHERMAP_API_KEY="your_api_key_here"
python weather_app.py
```

### Option 2: Enter API key when prompted

Simply run the application and enter your API key when prompted:
```bash
python weather_app.py
```

## Example Output

```
==================================================
       🌤️  Welcome to the Weather App! 🌤️
==================================================

Enter city name (or 'quit' to exit): London

🔍 Fetching weather data for 'London'...

==================================================
  Weather in London, GB
==================================================
  🌡️  Temperature:    15°C (Feels like 14°C)
  💧 Humidity:       72%
  ☁️  Description:    Partly cloudy
  💨 Wind Speed:     4.12 m/s
==================================================
```

## Error Handling

The app handles the following errors gracefully:
- Invalid city names
- Invalid API keys
- No internet connection
- Request timeouts
- General API errors

## License

This project is open source and available under the MIT License.

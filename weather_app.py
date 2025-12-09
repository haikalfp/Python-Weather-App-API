"""
Simple Weather App using OpenWeatherMap API

This application fetches and displays current weather information
for any city using the OpenWeatherMap API.
"""

import requests
import sys
from datetime import datetime, timezone, timedelta


def get_weather(city: str, api_key: str) -> dict:
    """
    Fetch weather data from OpenWeatherMap API.
    
    Args:
        city: Name of the city to get weather for
        api_key: OpenWeatherMap API key
        
    Returns:
        Dictionary containing weather data
        
    Raises:
        requests.exceptions.RequestException: If API request fails
        ValueError: If city is not found or API key is invalid
    """
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"  # Use Celsius for temperature
    }
    
    response = requests.get(base_url, params=params, timeout=10)
    
    if response.status_code == 401:
        raise ValueError("Invalid API key. Please check your OpenWeatherMap API key.")
    elif response.status_code == 404:
        raise ValueError(f"City '{city}' not found. Please check the city name.")
    elif response.status_code != 200:
        raise ValueError(f"API error: {response.status_code} - {response.reason}")
    
    return response.json()


def display_weather(weather_data: dict) -> None:
    """
    Display weather information in a formatted way.
    
    Args:
        weather_data: Dictionary containing weather data from API
    """
    city_name = weather_data["name"]
    country = weather_data["sys"]["country"]
    
    # Extract weather details
    temp_c = weather_data["main"]["temp"]
    temp_f = (temp_c * 9/5) + 32
    feels_like_c = weather_data["main"]["feels_like"]
    feels_like_f = (feels_like_c * 9/5) + 32
    
    humidity = weather_data["main"]["humidity"]
    description = weather_data["weather"][0]["description"].capitalize()
    wind_speed = weather_data["wind"]["speed"]
    
    # Display formatted output
    print("\n" + "=" * 50)
    print(f"  Weather in {city_name}, {country}")
    print("=" * 50)
    print(f"  🌡️  Temperature:    {temp_c:.1f}°C / {temp_f:.1f}°F")
    print(f"                      (Feels like {feels_like_c:.1f}°C / {feels_like_f:.1f}°F)")
    print(f"  💧 Humidity:       {humidity}%")
    print(f"  ☁️  Description:    {description}")
    print(f"  💨 Wind Speed:     {wind_speed} m/s")
    print("=" * 50 + "\n")


def get_api_key() -> str:
    """
    Get API key from environment variable or prompt user.
    
    Returns:
        OpenWeatherMap API key
    """
    import os
    
    # Try to get API key from environment variable
    api_key = os.environ.get("OPENWEATHERMAP_API_KEY")
    
    if not api_key:
        print("\nNo API key found in environment variables.")
        print("You can get a free API key at: https://openweathermap.org/api")
        api_key = input("Enter your OpenWeatherMap API key: ").strip()
    
    if not api_key:
        raise ValueError("API key is required to fetch weather data.")
    
    return api_key


def get_forecast(city: str, api_key: str) -> dict:
    """
    Fetch weather forecast from OpenWeatherMap API.
    
    Args:
        city: Name of the city to get forecast for
        api_key: OpenWeatherMap API key
        
    Returns:
        Dictionary containing forecast data
    """
    base_url = "https://api.openweathermap.org/data/2.5/forecast"
    
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }
    
    response = requests.get(base_url, params=params, timeout=10)
    
    if response.status_code != 200:
        # We don't raise here, we just return empty or let the caller handle it.
        # But for consistency, let's raise if it's a critical error, 
        # or return None to indicate no forecast available.
        # Re-using the same error handling logic might be better:
        if response.status_code == 404:
             raise ValueError(f"City '{city}' not found for forecast.")
        raise ValueError(f"Forecast API error: {response.status_code}")
    
    return response.json()


def display_forecast(forecast_data: dict) -> None:
    """
    Display forecast for the rest of the day.
    
    Args:
        forecast_data: Dictionary containing forecast data
    """
    if not forecast_data:
        return

    # Get city timezone offset in seconds
    timezone_offset = forecast_data["city"]["timezone"]
    
    # Current UTC time
    now_utc = datetime.now(timezone.utc)
    
    # Calculate current local time in the city
    city_local_now = now_utc + timedelta(seconds=timezone_offset)
    today_date = city_local_now.date()
    
    print(f"  📅 Forecast for the rest of today ({today_date}):")
    print("-" * 50)
    
    found_forecast = False
    
    for item in forecast_data["list"]:
        # Item time is in UTC
        item_dt_utc = datetime.fromtimestamp(item["dt"], tz=timezone.utc)
        item_local_time = item_dt_utc + timedelta(seconds=timezone_offset)
        
        # Check if it's still the same day in local time
        if item_local_time.date() == today_date:
            # Check if it's in the future (ignore past intervals for today)
            if item_local_time > city_local_now:
                found_forecast = True
                time_str = item_local_time.strftime("%H:%M")
                
                temp_c = item["main"]["temp"]
                temp_f = (temp_c * 9/5) + 32
                
                desc = item["weather"][0]["description"].capitalize()
                
                # Check for rain/snow
                precip = ""
                if "rain" in item:
                    rain_3h = item["rain"].get("3h", 0)
                    if rain_3h > 0:
                        precip = f" | 🌧️ Rain: {rain_3h}mm"
                if "snow" in item:
                    snow_3h = item["snow"].get("3h", 0)
                    if snow_3h > 0:
                        precip += f" | ❄️ Snow: {snow_3h}mm"
                
                print(f"  {time_str} | {temp_c:5.1f}°C / {temp_f:5.1f}°F | {desc:<15}{precip}")
    
    if not found_forecast:
        print("  No more forecast updates for today.")
    
    print("=" * 50 + "\n")


def main():
    """Main function to run the weather app."""
    # Fix Windows console encoding for emojis
    import sys
    import io
    if sys.platform == "win32":
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    
    print("\n" + "=" * 50)
    print("       🌤️  Welcome to the Weather App! 🌤️")
    print("=" * 50)
    
    try:
        # Get API key
        api_key = get_api_key()
        
        while True:
            # Get city name from user
            city = input("\nEnter city name (or 'quit' to exit): ").strip()
            
            if city.lower() in ["quit", "exit", "q"]:
                print("\nThank you for using the Weather App. Goodbye! 👋\n")
                break
            
            if not city:
                print("❌ Please enter a valid city name.")
                continue
            
            try:
                # Fetch and display weather
                print(f"\n🔍 Fetching weather data for '{city}'...")
                weather_data = get_weather(city, api_key)
                display_weather(weather_data)
                
                # Fetch and display forecast
                forecast_data = get_forecast(city, api_key)
                display_forecast(forecast_data)
                
            except ValueError as e:
                print(f"\n❌ Error: {e}")
                
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Connection Error: Unable to connect to the internet.")
        print("   Please check your internet connection and try again.")
        sys.exit(1)
        
    except requests.exceptions.Timeout:
        print("\n❌ Timeout Error: The request timed out.")
        print("   Please try again later.")
        sys.exit(1)
        
    except requests.exceptions.RequestException as e:
        print(f"\n❌ Request Error: {e}")
        sys.exit(1)
        
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()

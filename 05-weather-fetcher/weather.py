#!/usr/bin/env python3
"""Weather Fetcher — CLI tool to fetch weather from wttr.in."""

import sys
import urllib.request
import urllib.error
import json
import argparse
from typing import Dict, Optional


def fetch_weather(city: str, format_type: str = "default") -> Optional[Dict]:
    """Fetch weather data for a city from wttr.in.
    
    Args:
        city: City name or location
        format_type: Output format (default, json, oneline)
    
    Returns:
        Weather data as dict, or None on error
    """
    encoded_city = city.replace(" ", "+")
    
    if format_type == "json":
        url = f"https://wttr.in/{encoded_city}?format=j1"
    else:
        url = f"https://wttr.in/{encoded_city}?format=4"
    
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "curl/7.68.0"})
        with urllib.request.urlopen(req, timeout=15) as response:
            data = response.read().decode("utf-8")
            if format_type == "json":
                return json.loads(data)
            return {"text": data}
    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code}")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None


def display_current(data: Dict) -> None:
    """Display current weather conditions from JSON data."""
    current = data.get("current_condition", [{}])[0]
    location = data.get("nearest_area", [{}])[0]
    
    city = location.get("areaName", [{}])[0].get("value", "Unknown")
    country = location.get("country", [{}])[0].get("value", "")
    temp_c = current.get("temp_C", "N/A")
    temp_f = current.get("temp_F", "N/A")
    desc = current.get("weatherDesc", [{}])[0].get("value", "Unknown")
    humidity = current.get("humidity", "N/A")
    wind = current.get("windspeedKmph", "N/A")
    
    print(f"
┌─── Weather for {city}, {country}")
    print(f"│")
    print(f"│  Temperature: {temp_c}°C ({temp_f}°F)")
    print(f"│  Conditions:  {desc}")
    print(f"│  Humidity:    {humidity}%")
    print(f"│  Wind:        {wind} km/h")
    print(f"└───")


def display_forecast(data: Dict, days: int = 3) -> None:
    """Display weather forecast for upcoming days."""
    forecast = data.get("weather", [])
    
    print(f"
Forecast ({min(days, len(forecast))} days):")
    print("-" * 40)
    
    for day in forecast[:days]:
        date = day.get("date", "N/A")
        max_temp = day.get("maxtempC", "N/A")
        min_temp = day.get("mintempC", "N/A")
        desc = day.get("hourly", [{}])[0].get("weatherDesc", [{}])[0].get("value", "N/A")
        
        print(f"{date}  High: {max_temp}°C  Low: {min_temp}°C  {desc}")


def main() -> None:
    """CLI entry point for weather fetching."""
    parser = argparse.ArgumentParser(description="Fetch weather data from wttr.in")
    parser.add_argument("city", help="City name or location")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    parser.add_argument("--forecast", "-f", type=int, default=3, help="Days of forecast (default: 3)")
    
    args = parser.parse_args()
    
    data = fetch_weather(args.city, format_type="json")
    if not data:
        sys.exit(1)
    
    if args.json:
        print(json.dumps(data, indent=2))
        return
    
    display_current(data)
    display_forecast(data, args.forecast)


if __name__ == "__main__":
    main()

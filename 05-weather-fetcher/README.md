# 05 - Weather Fetcher

A CLI tool to fetch weather data from wttr.in.

## Features

- Current weather conditions (temperature, humidity, wind, conditions)
- Multi-day forecast
- JSON output option for scripting
- No API key required (uses wttr.in)

## Usage

```bash
cd 05-weather-fetcher

# Current weather
python weather.py "New York"

# Weather with 5-day forecast
python weather.py London -f 5

# Raw JSON output
python weather.py Tokyo --json
```

## Example Output

```
┌─── Weather for New York, United States of America
│
│  Temperature: 22°C (72°F)
│  Conditions:  Partly cloudy
│  Humidity:    65%
│  Wind:        15 km/h
└───

Forecast (3 days):
----------------------------------------
2026-06-01  High: 25°C  Low: 18°C  Partly cloudy
2026-06-02  High: 27°C  Low: 19°C  Sunny
2026-06-03  High: 24°C  Low: 17°C  Cloudy
```

## Project Structure

```
05-weather-fetcher/
├── weather.py    # Main script
└── README.md     # Documentation
```

## Requirements

- Python 3.8+
- No external dependencies (uses only stdlib)

## CLI Options

| Flag | Description |
|------|-------------|
| `city` | City name (required) |
| `-f, --forecast` | Number of forecast days (default: 3) |
| `--json` | Output raw JSON data |

## Data Source

Powered by [wttr.in](https://wttr.in) — a weather service for the terminal.


import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
AIR_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

TIMEOUT = 20


def search_city(city):
    response = requests.get(
        GEOCODING_URL,
        params={
            "name": city,
            "count": 5,
            "language": "en",
            "format": "json"
        },
        timeout=TIMEOUT
    )

    response.raise_for_status()
    results = response.json().get("results", [])

    if not results:
        raise ValueError(f"No location found for: {city}")

    return results


def get_weather(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "precipitation,"
            "wind_speed_10m,"
            "wind_direction_10m,"
            "weather_code"
        ),
        "hourly": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "precipitation_probability,"
            "precipitation,"
            "wind_speed_10m"
        ),
        "daily": (
            "temperature_2m_max,"
            "temperature_2m_min,"
            "precipitation_sum,"
            "precipitation_probability_max,"
            "wind_speed_10m_max"
        ),
        "forecast_days": 7,
        "timezone": "auto"
    }

    response = requests.get(
        WEATHER_URL,
        params=params,
        timeout=TIMEOUT
    )

    response.raise_for_status()

    return response.json()


def get_air_quality(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "pm10,"
            "pm2_5,"
            "carbon_monoxide,"
            "nitrogen_dioxide,"
            "sulphur_dioxide,"
            "ozone,"
            "us_aqi"
        ),
        "hourly": "pm2_5,pm10,us_aqi",
        "forecast_days": 2,
        "timezone": "auto"
    }

    response = requests.get(
        AIR_URL,
        params=params,
        timeout=TIMEOUT
    )

    response.raise_for_status()

    return response.json()
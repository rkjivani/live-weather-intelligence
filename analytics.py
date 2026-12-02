
import pandas as pd


def get_hourly_dataframe(weather_data):

    hourly = weather_data.get("hourly", {})

    return pd.DataFrame({
        "time": hourly.get("time", []),
        "temperature": hourly.get("temperature_2m", []),
        "humidity": hourly.get("relative_humidity_2m", []),
        "rain_probability": hourly.get(
            "precipitation_probability", []
        ),
        "precipitation": hourly.get("precipitation", []),
        "wind_speed": hourly.get("wind_speed_10m", [])
    })


def get_daily_dataframe(weather_data):

    daily = weather_data.get("daily", {})

    return pd.DataFrame({
        "date": daily.get("time", []),
        "max_temperature": daily.get("temperature_2m_max", []),
        "min_temperature": daily.get("temperature_2m_min", []),
        "precipitation": daily.get("precipitation_sum", []),
        "rain_probability": daily.get(
            "precipitation_probability_max", []
        ),
        "max_wind_speed": daily.get("wind_speed_10m_max", [])
    })


def get_weather_insights(weather_data):

    current = weather_data["current"]
    daily = weather_data.get("daily", {})

    temperature = current.get("temperature_2m")
    humidity = current.get("relative_humidity_2m")
    wind = current.get("wind_speed_10m")

    insights = []

    if temperature is not None:
        if temperature >= 35:
            insights.append("High temperature conditions detected.")
        elif temperature <= 5:
            insights.append("Cold weather conditions detected.")
        else:
            insights.append("Temperature is within the selected normal range.")

    if humidity is not None and humidity >= 80:
        insights.append("High humidity conditions detected.")

    if wind is not None and wind >= 40:
        insights.append("High wind speed detected.")

    precipitation = daily.get("precipitation_sum", [])

    if precipitation and max(precipitation) >= 20:
        insights.append("A high precipitation day is forecast.")

    if not insights:
        insights.append("No threshold-based weather alerts detected.")

    return insights


def history_to_dataframe(records):

    df = pd.DataFrame(records)

    if not df.empty:
        df["recorded_at"] = pd.to_datetime(
            df["recorded_at"], utc=True
        )

        df = df.sort_values("recorded_at")

    return df
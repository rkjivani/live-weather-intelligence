
import pandas as pd

from analytics import (
    get_hourly_dataframe,
    get_daily_dataframe,
    history_to_dataframe
)


def test_hourly_dataframe():
    data = {
        "hourly": {
            "time": ["2026-12-01T10:00"],
            "temperature_2m": [20.0],
            "relative_humidity_2m": [50],
            "precipitation_probability": [10],
            "precipitation": [0.0],
            "wind_speed_10m": [12.0]
        }
    }

    result = get_hourly_dataframe(data)

    assert len(result) == 1
    assert result.iloc[0]["temperature"] == 20.0


def test_daily_dataframe():
    data = {
        "daily": {
            "time": ["2026-12-01"],
            "temperature_2m_max": [25],
            "temperature_2m_min": [15],
            "precipitation_sum": [2],
            "precipitation_probability_max": [30],
            "wind_speed_10m_max": [15]
        }
    }

    result = get_daily_dataframe(data)

    assert len(result) == 1
    assert result.iloc[0]["max_temperature"] == 25


def test_history_dataframe():
    records = [{
        "city": "Boston",
        "temperature": 20,
        "recorded_at": "2026-12-01T10:00:00+00:00"
    }]

    result = history_to_dataframe(records)

    assert len(result) == 1
    assert result["temperature"].iloc[0] == 20

import sqlite3
import json
from pathlib import Path
from datetime import datetime, timezone

DB_PATH = Path("data/weather_intelligence.db")


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    return conn


def initialize_database():
    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS weather_snapshots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT NOT NULL,
                country TEXT,
                latitude REAL,
                longitude REAL,
                temperature REAL,
                humidity REAL,
                apparent_temperature REAL,
                precipitation REAL,
                wind_speed REAL,
                weather_code INTEGER,
                recorded_at TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS air_quality_snapshots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT NOT NULL,
                pm2_5 REAL,
                pm10 REAL,
                ozone REAL,
                nitrogen_dioxide REAL,
                carbon_monoxide REAL,
                sulphur_dioxide REAL,
                us_aqi REAL,
                recorded_at TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_weather_city_time
            ON weather_snapshots(city, recorded_at)
        """)


def save_weather(city, country, latitude, longitude, data):

    current = data.get("current", {})

    recorded_at = datetime.now(timezone.utc).isoformat()

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO weather_snapshots (
                city, country, latitude, longitude,
                temperature, humidity,
                apparent_temperature, precipitation,
                wind_speed, weather_code, recorded_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            city,
            country,
            latitude,
            longitude,
            current.get("temperature_2m"),
            current.get("relative_humidity_2m"),
            current.get("apparent_temperature"),
            current.get("precipitation"),
            current.get("wind_speed_10m"),
            current.get("weather_code"),
            recorded_at
        ))


def save_air_quality(city, data):

    current = data.get("current", {})

    recorded_at = datetime.now(timezone.utc).isoformat()

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO air_quality_snapshots (
                city, pm2_5, pm10, ozone,
                nitrogen_dioxide, carbon_monoxide,
                sulphur_dioxide, us_aqi, recorded_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            city,
            current.get("pm2_5"),
            current.get("pm10"),
            current.get("ozone"),
            current.get("nitrogen_dioxide"),
            current.get("carbon_monoxide"),
            current.get("sulphur_dioxide"),
            current.get("us_aqi"),
            recorded_at
        ))


def get_weather_history(city, limit=500):

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT *
            FROM weather_snapshots
            WHERE city = ?
            ORDER BY recorded_at DESC
            LIMIT ?
        """, (city, limit)).fetchall()

    return [dict(row) for row in rows]


def get_air_history(city, limit=500):

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT *
            FROM air_quality_snapshots
            WHERE city = ?
            ORDER BY recorded_at DESC
            LIMIT ?
        """, (city, limit)).fetchall()

    return [dict(row) for row in rows]
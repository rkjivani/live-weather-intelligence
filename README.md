
# 🌍 Live Weather Intelligence & Environmental Analytics

An end-to-end data analytics platform using real-world
weather and air-quality APIs.

## Features

- Live API data collection
- Global city search
- Current weather analysis
- Hourly weather forecasting
- Seven-day weather forecasting
- Air-quality monitoring
- PM2.5 and PM10 analysis
- SQLite historical data storage
- Interactive Plotly dashboards
- Weather trend analysis
- CSV data exports
- Automated testing

## Technology Stack

Python, REST APIs, Pandas, SQLite,
Streamlit, Plotly, SQL, Pytest

## Data Sources

- Open-Meteo Weather API
- Open-Meteo Air Quality API
- Open-Meteo Geocoding API

## Installation

Clone the repository:

    git clone YOUR_REPOSITORY_URL

Navigate into the project:

    cd live-weather-intelligence-platform

Create a virtual environment:

    python -m venv venv

Activate it:

    venv\Scripts\activate

Install dependencies:

    pip install -r requirements.txt

Run the application:

    streamlit run app.py

## Run Tests

    pytest -v

## Database

SQLite stores weather and air-quality snapshots
collected from the APIs.

## Data Attribution

Weather and air-quality data:
https://open-meteo.com/

Data license: CC BY 4.0

## Developer

Rushi Jivani

Master's Student in Data Science
University of Massachusetts Dartmouth

import streamlit as st
import pandas as pd
import plotly.express as px

from weather_api import (
    search_city,
    get_weather,
    get_air_quality
)

from database import (
    initialize_database,
    save_weather,
    save_air_quality,
    get_weather_history,
    get_air_history
)

from analytics import (
    get_hourly_dataframe,
    get_daily_dataframe,
    get_weather_insights,
    history_to_dataframe
)


st.set_page_config(
    page_title="Weather Intelligence",
    page_icon="🌍",
    layout="wide"
)

initialize_database()

st.title("🌍 Live Weather Intelligence Platform")
st.caption(
    "Real-time API-powered weather and environmental analytics"
)

st.sidebar.header("Location Settings")

city = st.sidebar.text_input(
    "Enter city",
    value="Boston"
)

if st.sidebar.button("Fetch Live Data", type="primary"):

    try:
        locations = search_city(city)

        st.session_state.locations = locations

        if len(locations) == 1:
            st.session_state.selected_location = 0
        else:
            st.session_state.selected_location = None

    except Exception as exc:
        st.error(f"Location search failed: {exc}")


locations = st.session_state.get("locations", [])

if locations:

    options = [
        (
            f"{item['name']}, "
            f"{item.get('admin1', '')}, "
            f"{item.get('country', '')}"
        )
        for item in locations
    ]

    selected = st.selectbox(
        "Select the correct location",
        range(len(options)),
        format_func=lambda x: options[x],
        key="location_choice"
    )

    location = locations[selected]

    if st.button("Load Weather & Air Quality"):

        try:
            latitude = location["latitude"]
            longitude = location["longitude"]

            with st.spinner("Retrieving live API data..."):

                weather = get_weather(latitude, longitude)
                air = get_air_quality(latitude, longitude)

                save_weather(
                    location["name"],
                    location.get("country"),
                    latitude,
                    longitude,
                    weather
                )

                save_air_quality(
                    location["name"],
                    air
                )

                st.session_state.weather = weather
                st.session_state.air = air
                st.session_state.active_city = location["name"]
                st.session_state.country = location.get("country", "")
                st.session_state.latitude = latitude
                st.session_state.longitude = longitude

            st.success("Live data retrieved and saved successfully!")

        except Exception as exc:
            st.error(f"API request failed: {exc}")


weather = st.session_state.get("weather")
air = st.session_state.get("air")

if weather and air:

    current = weather.get("current", {})
    air_current = air.get("current", {})

    active_city = st.session_state.active_city

    st.subheader(
        f"Weather Overview: {active_city}, "
        f"{st.session_state.country}"
    )

    st.caption(
        f"Coordinates: {st.session_state.latitude}, "
        f"{st.session_state.longitude}"
    )

    st.caption(
        f"Weather model timestamp: "
        f"{current.get('time', 'Not available')}"
    )

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Temperature",
        f"{current.get('temperature_2m', 'N/A')} °C"
    )

    col2.metric(
        "Humidity",
        f"{current.get('relative_humidity_2m', 'N/A')} %"
    )

    col3.metric(
        "Wind Speed",
        f"{current.get('wind_speed_10m', 'N/A')} km/h"
    )

    col4.metric(
        "Feels Like",
        f"{current.get('apparent_temperature', 'N/A')} °C"
    )

    st.markdown("---")

    st.subheader("Air Quality Monitoring")

    a, b, c, d = st.columns(4)

    a.metric(
        "US AQI",
        air_current.get("us_aqi", "N/A")
    )

    b.metric(
        "PM2.5",
        air_current.get("pm2_5", "N/A"),
        help="Fine particulate matter, µg/m³"
    )

    c.metric(
        "PM10",
        air_current.get("pm10", "N/A"),
        help="Particulate matter, µg/m³"
    )

    d.metric(
        "Ozone",
        air_current.get("ozone", "N/A"),
        help="Ozone concentration, µg/m³"
    )

    st.caption(
        "Air quality values are model-based estimates. "
        "They are not a substitute for official local monitoring."
    )

    st.markdown("---")

    tab1, tab2, tab3, tab4 = st.tabs([
        "Hourly Forecast",
        "7-Day Forecast",
        "Weather Insights",
        "Historical Database"
    ])

    with tab1:

        hourly_df = get_hourly_dataframe(weather)

        st.subheader("Hourly Weather Forecast")

        fig = px.line(
            hourly_df,
            x="time",
            y="temperature",
            markers=True,
            title="Hourly Temperature Forecast",
            labels={
                "time": "Time",
                "temperature": "Temperature (°C)"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

        fig2 = px.line(
            hourly_df,
            x="time",
            y="rain_probability",
            title="Rain Probability",
            labels={
                "time": "Time",
                "rain_probability": "Probability (%)"
            }
        )

        st.plotly_chart(fig2, use_container_width=True)

        st.dataframe(
            hourly_df,
            use_container_width=True
        )

        st.download_button(
            "Download Hourly Forecast",
            hourly_df.to_csv(index=False),
            "hourly_weather.csv",
            "text/csv"
        )

    with tab2:

        daily_df = get_daily_dataframe(weather)

        st.subheader("Seven-Day Weather Forecast")

        fig = px.bar(
            daily_df,
            x="date",
            y=["max_temperature", "min_temperature"],
            barmode="group",
            title="Daily Temperature Forecast"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            daily_df,
            use_container_width=True
        )

        st.download_button(
            "Download Daily Forecast",
            daily_df.to_csv(index=False),
            "daily_weather.csv",
            "text/csv"
        )

    with tab3:

        st.subheader("Automated Weather Insights")

        for insight in get_weather_insights(weather):
            st.info(insight)

        st.subheader("Weather and Environmental Summary")

        st.write({
            "Temperature": current.get("temperature_2m"),
            "Humidity": current.get("relative_humidity_2m"),
            "Wind Speed": current.get("wind_speed_10m"),
            "Precipitation": current.get("precipitation"),
            "PM2.5": air_current.get("pm2_5"),
            "US AQI": air_current.get("us_aqi")
        })

    with tab4:

        st.subheader("Collected Weather History")

        history = get_weather_history(active_city)

        if history:

            history_df = history_to_dataframe(history)

            st.write(
                "These are actual API snapshots collected "
                "by your application."
            )

            fig = px.line(
                history_df,
                x="recorded_at",
                y="temperature",
                markers=True,
                title="Collected Temperature History"
            )

            st.plotly_chart(fig, use_container_width=True)

            st.dataframe(
                history_df,
                use_container_width=True
            )

            st.download_button(
                "Export Historical Records",
                history_df.to_csv(index=False),
                "weather_history.csv",
                "text/csv"
            )

        else:
            st.info("No historical snapshots collected yet.")

else:

    st.info(
        "Enter a city in the sidebar, click Fetch Live Data, "
        "select a location, and click Load Weather & Air Quality."
    )


st.markdown("---")

st.caption(
    "Weather data powered by Open-Meteo | "
    "Air quality powered by Open-Meteo | "
    "Data attribution: CC BY 4.0"
)

st.markdown(
    "[Open-Meteo](https://open-meteo.com/) | "
    "[API Documentation](https://open-meteo.com/en/docs)"
)
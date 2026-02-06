from meteostat import Point, Daily
import pandas as pd
from datetime import timedelta

def fetch_race_weather(lat, lon, race_date):
    location = Point(lat, lon)

    start = race_date
    end = race_date + timedelta(days=1)

    data = Daily(location, start, end).fetch()

    if data.empty:
        return None

    return {
        "precip_mm": data['prcp'].iloc[0]
    }

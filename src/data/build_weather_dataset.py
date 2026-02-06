import pandas as pd
from src.weather.fetch_weather import fetch_race_weather
from src.weather.process_weather import process_weather_features

def build_weather_dataset(df, circuits):
    base = (
        df[['raceId', 'circuitId', 'date']]
        .drop_duplicates()
        .merge(circuits[['circuitId', 'lat', 'lng']], on='circuitId', how='left')
    )

    rows = []

    for _, row in base.iterrows():
        raw = fetch_race_weather(
            lat=row['lat'],
            lon=row['lng'],
            race_date=pd.to_datetime(row['date'])
        )

        precip = None if raw is None else raw["precip_mm"]
        processed = process_weather_features(precip)

        rows.append({
            "raceId": row['raceId'],
            "precip_mm": precip,
            **processed
        })

    return pd.DataFrame(rows)
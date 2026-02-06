def process_weather_features(precip_mm, rain_threshold=1.0):
    if precip_mm is None:
        return {
            "rain_probability": 0.0,
            "is_wet_race": 0
        }

    return {
        "rain_probability": min(precip_mm / 10, 1.0),
        "is_wet_race": int(precip_mm >= rain_threshold)
    }
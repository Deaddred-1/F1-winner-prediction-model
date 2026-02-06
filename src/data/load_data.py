import pandas as pd

RAW_DATA_PATH = "data/raw"
PROCESSED_DATA_PATH = "data/processed"


def load_raw_data():
    results = pd.read_csv(f"{RAW_DATA_PATH}/results.csv")
    races = pd.read_csv(f"{RAW_DATA_PATH}/races.csv")
    qualifying = pd.read_csv(f"{RAW_DATA_PATH}/qualifying.csv")
    sprint = pd.read_csv(f"{RAW_DATA_PATH}/sprint_results.csv")
    circuits = pd.read_csv(f"{RAW_DATA_PATH}/circuits.csv")

    return results, races, qualifying, sprint, circuits


def load_weather_data():
    return pd.read_csv(f"{PROCESSED_DATA_PATH}/weather_by_race.csv")

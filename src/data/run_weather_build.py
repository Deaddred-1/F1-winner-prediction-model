import pandas as pd

from src.data.load_data import load_raw_data
from src.data.build_dataset import build_base_dataset
from src.data.build_weather_dataset import build_weather_dataset


def main():
    results, races, _, _ = load_raw_data()

    df = build_base_dataset(results, races)

    circuits = pd.read_csv("data/raw/circuits.csv")
    circuits = circuits[["circuitId", "lat", "lng"]]

    weather_df = build_weather_dataset(df, circuits)

    weather_df.to_csv(
        "data/processed/weather_by_race.csv",
        index=False
    )

    print("Weather dataset built and saved to data/processed/weather_by_race.csv")


if __name__ == "__main__":
    main()

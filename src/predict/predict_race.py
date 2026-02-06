import pandas as pd
from src.model.features import FEATURES


def predict_race(model, df, race_id):
    race_df = df[df["raceId"] == race_id].copy()

    if race_df.empty:
        raise ValueError("Race ID not found in dataset")

    race_df["win_proba"] = model.predict_proba(
        race_df[FEATURES]
    )[:, 1]

    race_df = race_df.sort_values(
        "win_proba", ascending=False
    )

    return race_df[
        ["driverId", "constructorId", "grid", "win_proba"]
    ]
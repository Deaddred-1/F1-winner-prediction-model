import pandas as pd
from src.model.features import FEATURES
from src.predict.calibration import temperature_scale


def predict_future_race(model, df, future_inputs):
    RECENT_YEARS = 3
    latest_year = df["year"].max()

    active_df = df[df["year"] >= latest_year - RECENT_YEARS]

    base = (
        active_df
        .sort_values("date")
        .groupby("driverId", as_index=False)
        .tail(1)
        .copy()
    )

    drivers = pd.read_csv("data/raw/drivers.csv")

    surname_to_id = (
        drivers
        .assign(surname_lower=drivers["surname"].str.lower())
        .set_index("surname_lower")["driverId"]
        .to_dict()
    )

    grid_map = {}
    for pos, name in enumerate(future_inputs["grid_order"], start=1):
        key = name.strip().lower()
        if key in surname_to_id:
            grid_map[surname_to_id[key]] = pos

    base["grid"] = base["driverId"].map(grid_map).fillna(20)

    base["circuitId"] = future_inputs["circuitId"]

    base["has_sprint"] = 0
    base["sprint_pos"] = -1

    base["is_wet_race"] = int(future_inputs.get("is_wet_race", 0))
    base["rain_probability"] = (
        1.0 if base["is_wet_race"].iloc[0] == 1 else 0.0
    )

    for col in FEATURES:
        if col not in base.columns:
            base[col] = df[col].mean()
        else:
            base[col] = base[col].fillna(df[col].mean())

    raw_probs = model.predict_proba(base[FEATURES])[:, 1]

    base["win_proba"] = temperature_scale(
        raw_probs, temperature=1.8
    )

    base = base.sort_values("win_proba", ascending=False)

    return base[
        ["driverId", "constructorId", "grid", "win_proba"]
    ]

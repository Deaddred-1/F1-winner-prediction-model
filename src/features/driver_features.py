def add_driver_features(df):
    df = df.sort_values(['driverId','date']).copy()

    df['avg_finish_last_5'] = (
        df.groupby('driverId')['position']
          .shift(1)
          .rolling(5)
          .mean()
    )

    df['avg_finish_at_track'] = (
        df.groupby(['driverId','circuitId'])['position']
          .shift(1)
          .expanding()
          .mean()
    )

    df["avg_finish_last_3"] = (
        df.groupby("driverId")["position"]
            .shift(1)
            .rolling(3)
            .mean()
    )

    df["avg_finish_last_1"] = (
        df.groupby("driverId")["position"]
          .shift(1)
    )

    return df

def add_wet_driver_skill(df):
    wet_only = df[df["is_wet_race"] == 1].copy()

    wet_only["wet_driver_skill"] = (
        wet_only.groupby("driverId")["position"]
                .shift(1)
                .expanding()
                .mean()
    )

    df = df.merge(
        wet_only[["raceId", "driverId", "wet_driver_skill"]],
        on=["raceId", "driverId"],
        how="left"
    )

    df["wet_skill_effect"] = (
        df["wet_driver_skill"] * df["is_wet_race"]
    )

    return df
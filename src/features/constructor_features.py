def add_constructor_features(df):
    df = df.sort_values(['constructorId','date'])

    df['constructor_avg_last_5'] = (
        df.groupby('constructorId')['position']
          .shift(1)
          .rolling(5)
          .mean()
    )

    df['constructor_win'] = (df['position'] == 1).astype(int)

    df['constructor_win_rate_season'] = (
        df.groupby(['constructorId','year'])['constructor_win']
          .shift(1)
          .expanding()
          .mean()
    )

    df["constructor_avg_last_3"] = (
        df.groupby("constructorId")["position"]
          .shift(1)
          .rolling(3)
          .mean()
    )

    df["constructor_avg_last_1"] = (
        df.groupby("constructorId")["position"]
          .shift(1)
    )

    return df

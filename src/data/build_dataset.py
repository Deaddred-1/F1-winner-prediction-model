import pandas as pd

def build_base_dataset(results, races):
    results = results[['raceId','driverId','constructorId','grid','position']].copy()
    results['position'] = pd.to_numeric(results['position'], errors='coerce')
    results['grid'] = pd.to_numeric(results['grid'], errors='coerce')

    results = (
        results
        .groupby(['raceId','driverId'], as_index=False)
        .agg({
            'position': 'min',
            'grid': 'min',
            'constructorId': 'first'
        })
    )

    max_grid = results['grid'].max()
    results['position'] = results['position'].fillna(max_grid + 1)
    results['grid'] = results['grid'].fillna(max_grid + 1)

    races = races[['raceId','year','round','circuitId','date']].copy()
    races['date'] = pd.to_datetime(races['date'])

    df = results.merge(races, on='raceId', how='left')

    # coz only 1 winner per race
    df['win'] = 0
    idx = df.groupby('raceId')['position'].idxmin()
    df.loc[idx, 'win'] = 1

    return df


def add_qualifying_and_sprint(df, qualifying, sprint):
    qualifying = qualifying[['raceId','driverId','position']].copy()
    qualifying['qualifying_pos'] = pd.to_numeric(
        qualifying['position'], errors='coerce'
    )

    qualifying = (
        qualifying
        .groupby(['raceId','driverId'], as_index=False)
        .agg({'qualifying_pos':'min'})
    )

    df = df.merge(qualifying, on=['raceId','driverId'], how='left')

    sprint = sprint[['raceId','driverId','position']].copy()
    sprint['sprint_pos'] = pd.to_numeric(sprint['position'], errors='coerce')

    sprint = (
        sprint
        .groupby(['raceId','driverId'], as_index=False)
        .agg({'sprint_pos':'min'})
    )

    df = df.merge(sprint, on=['raceId','driverId'], how='left')

    df['has_sprint'] = df['sprint_pos'].notna().astype(int)
    df['sprint_pos'] = df['sprint_pos'].fillna(-1)

    return df

def add_weather_features(df, weather_df):
    return df.merge(
        weather_df[["raceId", "rain_probability", "is_wet_race"]],
        on="raceId",
        how="left"
    )
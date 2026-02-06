import pandas as pd


def choose_past_race():
    races = pd.read_csv("data/raw/races.csv")

    name_col = "raceName" if "raceName" in races.columns else "name"

    min_year = races["year"].min()
    max_year = races["year"].max()

    print(f"\nAvailable years: {min_year} – {max_year}")
    year = int(input("Enter race year: ").strip())

    races_year = races[races["year"] == year]
    if races_year.empty:
        raise ValueError("No races found for this year")

    print(f"\nAvailable races in {year}:")
    for i, (_, row) in enumerate(races_year.iterrows()):
        print(f"{i+1}. {row[name_col]}")

    idx = int(input("Choose race number: ")) - 1
    chosen = races_year.iloc[idx]

    return chosen["raceId"], chosen[name_col], chosen["date"]

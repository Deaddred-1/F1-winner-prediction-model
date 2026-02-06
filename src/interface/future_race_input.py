import pandas as pd


def get_future_race_inputs(drivers, circuits):
    print("\nChoose circuit:")
    for i, row in enumerate(circuits.itertuples()):
        print(f"{i+1}. {row.name}")

    cidx = int(input("Choose circuit number: ")) - 1
    circuit = circuits.iloc[cidx]

    print("\nEnter grid positions (P1 → P10, comma-separated):")
    grid_names = input().split(",")

    grid_names = [d.strip() for d in grid_names]

    weather = input("\nAssume weather (dry/wet): ").strip().lower()
    is_wet = 1 if weather == "wet" else 0

    return {
        "circuitId": circuit["circuitId"],
        "grid_order": grid_names,
        "is_wet_race": is_wet,
    }
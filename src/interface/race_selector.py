import pandas as pd

def choose_prediction_mode():
    print("\nChoose prediction mode:")
    print("1. Past / Scheduled race")
    print("2. Future race (manual assumptions)")

    choice = input("Enter choice (1 or 2): ").strip()
    if choice not in {"1", "2"}:
        raise ValueError("Invalid choice")

    return int(choice)
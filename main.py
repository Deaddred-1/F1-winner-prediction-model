from src.data.load_data import load_raw_data
from src.data.build_dataset import build_base_dataset, add_qualifying_and_sprint
from src.data.build_weather_dataset import build_weather_dataset
from src.features.driver_features import add_driver_features, add_wet_driver_skill
from src.features.constructor_features import add_constructor_features
from src.model.train_xgb import train_model_xgb
from src.model.evaluate import top1_accuracy, topk_accuracy
from src.predict.predict_race import predict_race
from src.predict.predict_future_race import predict_future_race
from src.utils.mappings import load_name_mappings
from src.interface.race_selector import choose_prediction_mode
from src.interface.past_race_selector import choose_past_race
from src.interface.future_race_input import get_future_race_inputs

FUTURE_PREDICT_MODE = True     #Train on full data if True
SHOW_EVAL_METRICS = True       #Print Top-1 / Top-3 accuracy
TOP_K = 3

results, races, qualifying, sprint, circuits = load_raw_data()

df = build_base_dataset(results, races)
df = add_qualifying_and_sprint(df, qualifying, sprint)
df = add_driver_features(df)
df = add_constructor_features(df)

weather_df = build_weather_dataset(df, circuits)
df = df.merge(weather_df, on="raceId", how="left")

df = add_wet_driver_skill(df)

if FUTURE_PREDICT_MODE:
    train_df = df.copy()
else:
    train_df = df[df["year"] <= 2021].copy()

model = train_model_xgb(train_df)

if SHOW_EVAL_METRICS:
    eval_df = df[df["year"] >= 2022].copy()

    if not eval_df.empty:
        top1 = top1_accuracy(model, eval_df)
        top3 = topk_accuracy(model, eval_df, k=TOP_K)

        print("\nModel Evaluation (held-out seasons)")
        print(f"Top-1 Accuracy: {top1:.3f}")
        print(f"Top-{TOP_K} Accuracy: {top3:.3f}")
        print(
            "\nNote: Accuracy metrics apply only to historical races.\n"
            "Future scenario predictions are assumption-based.\n"
        )
    else:
        print("\n Not enough future data available for evaluation.\n")

driver_map, constructor_map = load_name_mappings()

mode = choose_prediction_mode()

if mode == 1:
    #Past/scheduled race
    race_id, race_name, race_date = choose_past_race()
    preds = predict_race(model, df, race_id)

    print(f"\nRace selected: {race_name} ({race_date})\n")

else:
    #Future race(manual assumptions)
    future_inputs = get_future_race_inputs(df, circuits)
    preds = predict_future_race(model, df, future_inputs)

    print("\nFuture race prediction (manual assumptions)\n")

preds["driver"] = preds["driverId"].map(driver_map)
preds["team"] = preds["constructorId"].map(constructor_map)
preds["win_%"] = (preds["win_proba"] * 100).round(1)

print("Predicted Race Outcome")
print("-" * 40)

for _, row in preds.head(TOP_K).iterrows():
    print(
        f"{row['driver']:15s} | "
        f"{row['team']:12s} | "
        f"Grid: {int(row['grid']):2d} | "
        f"Win chance: {row['win_%']:4.1f}%"
    )

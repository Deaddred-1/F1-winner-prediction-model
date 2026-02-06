from src.model.features import FEATURES, TARGET


def top1_accuracy(model, df):
    df = df.copy()
    df["win_proba"] = model.predict_proba(df[FEATURES])[:, 1]

    pred = (
        df.sort_values(["raceId", "win_proba"], ascending=[True, False])
          .groupby("raceId")
          .head(1)
    )

    return pred[TARGET].mean()

def topk_accuracy(model, df, k=3):
    df = df.copy()
    df["win_proba"] = model.predict_proba(df[FEATURES])[:, 1]

    topk = (
        df.sort_values(["raceId", "win_proba"], ascending=[True, False])
          .groupby("raceId")
          .head(k)
    )

    return topk.groupby("raceId")["win"].max().mean()

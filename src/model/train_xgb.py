import xgboost as xgb
from src.model.features import FEATURES, TARGET


def train_model_xgb(train_df):
    X = train_df[FEATURES]
    y = train_df[TARGET]

    model = xgb.XGBClassifier(
        n_estimators=300,
        max_depth=5,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        objective="binary:logistic",
        eval_metric="logloss",
        random_state=42,
        n_jobs=-1,
    )

    model.fit(X, y)
    return model

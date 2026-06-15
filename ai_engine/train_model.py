import pandas as pd
from sklearn.ensemble import IsolationForest

from ai_engine.model_manager import save_model


def train():

    df = pd.read_csv(
        "data/processed/processed_features.csv"
    )

    model = IsolationForest(
        contamination=0.05,
        random_state=42
    )

    model.fit(df)

    save_model(model)

    print("[INFO] Training completed")


if __name__ == "__main__":
    train()
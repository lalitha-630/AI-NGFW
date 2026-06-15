import joblib
import os

MODEL_PATH = "models/model.pkl"


def save_model(model):
    os.makedirs("models", exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"[INFO] Model saved to {MODEL_PATH}")


def load_model():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            "Model not found. Train model first."
        )

    return joblib.load(MODEL_PATH)
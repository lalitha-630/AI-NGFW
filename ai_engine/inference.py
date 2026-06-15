from ai_engine.model_manager import load_model


def predict(features_df):

    model = load_model()

    prediction = model.predict(features_df)

    return prediction[0]
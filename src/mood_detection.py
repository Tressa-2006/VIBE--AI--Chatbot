from pathlib import Path
import joblib

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "mood_classifier.joblib"

def load_model():
    if not MODEL_PATH.exists():
        from src.train_model import train
        train()
    return joblib.load(MODEL_PATH)

def predict_mood(text, model=None):
    model = model or load_model()
    probabilities = model.predict_proba([text])[0]
    best_index = probabilities.argmax()
    return model.classes_[best_index], float(probabilities[best_index])

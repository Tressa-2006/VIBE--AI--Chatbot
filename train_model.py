import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
import joblib

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "mood_training_data.csv"
MODEL_DIR = ROOT / "models"
MODEL_DIR.mkdir(exist_ok=True)

def train():
    data = pd.read_csv(DATA).dropna()
    X_train, X_test, y_train, y_test = train_test_split(
        data["text"], data["mood"], test_size=0.25, random_state=42, stratify=data["mood"]
    )
    model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), stop_words="english")),
        ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced"))
    ])
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    print(f"Test accuracy: {accuracy_score(y_test, predictions):.3f}")
    print("\\nClassification report:\\n", classification_report(y_test, predictions, zero_division=0))
    print("Confusion matrix (label order):", model.classes_)
    print(confusion_matrix(y_test, predictions))
    joblib.dump(model, MODEL_DIR / "mood_classifier.joblib")
    print(f"Saved model to {MODEL_DIR / 'mood_classifier.joblib'}")
    return model

if __name__ == "__main__":
    train()

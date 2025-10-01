#model gelistirme
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import joblib
import json
import os

def train_model():
    df = pd.read_csv("data/processed/iris_features.csv")

    # Sayısal kolonlar (target ve id hariç)
    X = df.drop(["id", "species", "target"], axis=1)
    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    train_acc = model.score(X_train, y_train)
    test_acc = accuracy_score(y_test, preds)
    conf_matrix = confusion_matrix(y_test, preds)

    print(f"Train doğruluk skoru: {train_acc:.4f}")
    print(f"Test doğruluk skoru: {test_acc:.4f}")
    print("Test seti confusion matrix:")
    print(conf_matrix)

    os.makedirs("models", exist_ok=True)
    joblib.dump(model, "models/iris_model.pkl")
    print("Model kaydedildi -> models/iris_model.pkl")

    # Metrics JSON kaydet
    os.makedirs("data/processed", exist_ok=True)
    metrics = {
        "train_accuracy": train_acc,
        "test_accuracy": test_acc,
        "confusion_matrix": conf_matrix.tolist()
    }
    with open("data/processed/train_test_scores.json", "w") as f:
        json.dump(metrics, f)
    print("Metrics kaydedildi -> data/processed/train_test_scores.json")
    # Model eğitmeden önce bu satırı ekle:
    print("Kullanılan feature'lar:", X.columns.tolist())

if __name__ == "__main__":
    train_model()

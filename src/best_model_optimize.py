#best model optimize
import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

def optimize_model():
    df = pd.read_csv("data/processed/iris_features.csv")

    X = df.drop(["id", "species", "target"], axis=1)
    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    param_grid = {
        "n_estimators": [50, 100, 200],
        "max_depth": [2, 4, 6, None]
    }

    grid = GridSearchCV(RandomForestClassifier(random_state=42), param_grid, cv=3, scoring="accuracy")
    grid.fit(X_train, y_train)

    print(f"En iyi parametreler: {grid.best_params_}")
    print(f"En iyi skor (CV): {grid.best_score_:.4f}")

    os.makedirs("models", exist_ok=True)
    joblib.dump(grid.best_estimator_, "models/best_model.pkl")
    print("En iyi model kaydedildi -> models/best_model.pkl")

if __name__ == "__main__":
    optimize_model()

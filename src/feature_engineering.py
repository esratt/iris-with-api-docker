# feature engineering
import pandas as pd
import os

def feature_engineering():
    df = pd.read_csv("data/processed/iris_clean.csv")

    # Kolon isimlerini küçük harf ve boşluksuz yapıyoruz
    df.columns = [col.strip().replace(" ", "").lower() for col in df.columns]
    print("Kolonlar:", df.columns)

    # Yeni özellikler
    df["sepal_ratio"] = df["sepallengthcm"] / df["sepalwidthcm"]
    df["petal_ratio"] = df["petallengthcm"] / df["petalwidthcm"]

    # Hedef kolon
    df["target"] = df["species"]

    os.makedirs("data/processed", exist_ok=True)
    df.to_csv("data/processed/iris_features.csv", index=False)
    print("Feature engineering sonrası veri kaydedildi -> data/processed/iris_features.csv")

if __name__ == "__main__":
    feature_engineering()

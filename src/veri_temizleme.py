# veri_temizleme.py
import pandas as pd
import os

def clean_data():
    df = pd.read_csv("data/raw/iris.csv")

    # Sütun adlarını küçültme
    df.columns = [col.lower() for col in df.columns]

    os.makedirs("data/processed", exist_ok=True)
    df.to_csv("data/processed/iris_clean.csv", index=False)
    print("Temizlenmiş veri kaydedildi -> data/processed/iris_clean.csv")

if __name__ == "__main__":
    clean_data()

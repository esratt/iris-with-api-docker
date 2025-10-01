#runn pipeline
import os
import subprocess

def run_pipeline():
    """
    Bu script DVC pipeline'ını çalıştırır:
    1. Temizleme
    2. Feature Engineering
    3. Model Eğitimi
    4. Model Optimizasyonu
    """

    print("🚀 DVC pipeline başlatılıyor...")

    # DVC repro komutu çalıştırılıyor
    try:
        subprocess.run(["dvc", "repro"], check=True)
        print("\n✅ Pipeline başarıyla tamamlandı!")
    except subprocess.CalledProcessError as e:
        print("\n❌ Pipeline çalıştırılırken hata oluştu:")
        print(e)

if __name__ == "__main__":
    run_pipeline()

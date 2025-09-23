# Iris MLOps Pipeline

Bu proje, **Iris veri seti** üzerinde uçtan uca bir **MLOps pipeline** uygulamasıdır. 
Pipeline, veri temizleme, özellik mühendisliği, model eğitimi ve model optimizasyonu adımlarını içerir ve tüm aşamalar **DVC ile takip edilir**.

## 📁 Klasör Yapısı

iris/
├─ data/
│ ├─ raw/ # Ham veri
│ ├─ processed/ # İşlenmiş veriler ve metrics
├─ models/ # Eğitilmiş modeller
├─ src/ # Python scriptleri
├─ run_pipeline.py # Pipeline’ı tek komutla çalıştırır
├─ dvc.yaml # DVC pipeline tanımı
├─ dvc.lock # DVC lock dosyası
├─ .dvcignore # DVC ignore dosyası
└─ .gitignore # Git ignore dosyası



## Kurulum

```bash
git clone https://github.com/kullaniciadi/iris-mlops.git
cd iris-mlops
python -m venv env
.\env\Scripts\activate   # Windows
pip install --upgrade pip
pip install -r requirements.txt
pip install dvc

python run_pipeline.py

Sırasıyla çalıştırır:

veri_temizleme.py → veri temizleme

feature_engineering.py → özellik mühendisliği

model_gelistirme.py → model eğitimi

best_model_optimize.py → model optimizasyonu

Çıktılar

data/processed/iris_clean.csv → Temizlenmiş veri

data/processed/iris_features.csv → Feature mühendisliği sonrası veri

data/processed/train_test_scores.json → Eğitim ve test skorları + confusion matrix

models/iris_model.pkl → Temel model

models/best_model.pkl → En iyi model (optimize edilmiş)

Notlar

Git sadece gerekli script ve küçük dosyaları takip eder.

Büyük veriler ve modeller DVC ile yönetilir.

Pipeline küçük veri setlerinde overfitting gösterebilir; test seti performansına dikkat edin.


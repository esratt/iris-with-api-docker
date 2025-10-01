# Dockerfile
FROM python:3.9-slim

WORKDIR /app

# Sistem bağımlılıklarını yükle
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Requirements dosyasını kopyala ve bağımlılıkları yükle
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Tüm proje dosyalarını kopyala
COPY . .

# Gerekli dizinleri oluştur
RUN mkdir -p data/raw data/processed models

# Port bilgisi
EXPOSE 5000

# API'yi çalıştır
CMD ["python", "api.py"]
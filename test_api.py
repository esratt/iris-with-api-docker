#test api
import requests

# Test verisi
data = {
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4,
    "petal_width": 0.2
}

# API'ye istek gönder
response = requests.post("http://localhost:5000/predict", json=data)
print("Status Code:", response.status_code)
print("Response:", response.json())
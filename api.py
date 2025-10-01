from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

model = joblib.load("models/iris_model.pkl")
print("✅ Model loaded")

# ANA SAYFA - BU KESİNLİKLE OLSUN
@app.route('/')
def home():
    return '''
    <html>
    <body>
        <h1>🌺 IRIS TAHMIN</h1>
        <button onclick="tahminEt()">TAHMİN ET</button>
        <div id="sonuc"></div>
        
        <script>
            async function tahminEt() {
                try {
                    const response = await fetch('/predict', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({
                            sepal_length: 5.1,
                            sepal_width: 3.5,
                            petal_length: 1.4,
                            petal_width: 0.2
                        })
                    });
                    
                    const result = await response.json();
                    document.getElementById('sonuc').innerHTML = 
                        "TAHMİN: " + result.prediction;
                        
                } catch (error) {
                    document.getElementById('sonuc').innerHTML = "HATA";
                }
            }
        </script>
    </body>
    </html>
    '''

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        
        features = [
            float(data['sepal_length']),
            float(data['sepal_width']),
            float(data['petal_length']),
            float(data['petal_width'])
        ]
        
        prediction = model.predict([features])[0]
        probability = model.predict_proba([features])[0]
        
        class_names = ['Iris-setosa', 'Iris-versicolor', 'Iris-virginica']
        prediction_idx = int(prediction)
        
        result = {
            "prediction": class_names[prediction_idx],
            "confidence": float(max(probability)),
            "status": "success"
        }
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    print("🚀 API starting on http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)
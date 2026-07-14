
from flask import Flask, request, jsonify
from src.predict import predict_transaction

app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    features = [
        data["amount"],
        data["oldbalance"],
        data["newbalance"],
        data["location"],
        data["time"]
    ]
    result = predict_transaction(features)
    return jsonify({"prediction": result})

if __name__ == "__main__":
    app.run(debug=True)


from flask import Flask, render_template, request, jsonify
from inference import predict_pm25
from pathlib import Path
import json

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / 'uncertainty.json', 'r') as file:
    uncertainty = json.load(file)

error_margin = uncertainty['error_margin']

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        if request.is_json:
            payload = request.get_json()
            input_data = payload['input_data']
        else:
            input_data = json.loads(request.form['input_data'])

        prediction = predict_pm25(input_data)

        lower = max(0, prediction - error_margin)
        upper = max(0, prediction + error_margin)

        return jsonify({
            'predicted_pm25': round(prediction, 3),
            'lower_bound': round(lower, 3),
            'upper_bound': round(upper, 3),
            'error_margin': round(error_margin, 3),
            'unit': 'µg/m³',
            'purpose': 'Educational air quality forecasting',
            'limitations': 'Approximate uncertainty range, not a guaranteed confidence interval.'
        })

    except (ValueError, KeyError, TypeError) as error:
        return jsonify({'error': str(error)}), 400

if __name__ == '__main__':
    app.run(debug=False, port=5000)

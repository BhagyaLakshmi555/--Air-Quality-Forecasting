
import numpy as np
import tensorflow as tf
import joblib
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Load trained model
model = tf.keras.models.load_model(
    BASE_DIR / 'air_quality_model.keras',
    compile=False
)

# Load scaler
scaler = joblib.load(BASE_DIR / 'scaler.pkl')

# Load configuration
with open(BASE_DIR / 'config.json', 'r') as file:
    config = json.load(file)

# Prediction function
def predict_pm25(input_data, preprocessed=False):

    data = np.asarray(input_data, dtype=np.float32)

    if data.shape != (24, 15):
        raise ValueError("Input must contain 24 rows and 15 features.")

    if not np.isfinite(data).all():
        raise ValueError("Input must contain valid finite numbers.")

    if not preprocessed:
        data = scaler.transform(data)

    data = data.reshape(1, 24, 15)

    prediction = model.predict(data, verbose=0)

    return float(prediction.flatten()[0])

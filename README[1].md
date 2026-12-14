
# Air Quality Forecasting System

## Project Overview

This project uses a Long Short-Term Memory (LSTM) model
to forecast PM2.5 concentrations using historical air
quality and meteorological data.

## Technologies Used

- Python
- TensorFlow
- Keras
- Flask
- NumPy
- Pandas
- Scikit-learn
- HTML, CSS and JavaScript

## Model Information

- Model: LSTM
- Input: 24 hours of historical data
- Features: 15
- Output: Predicted PM2.5 concentration

## Application Features

- PM2.5 concentration forecasting
- Web-based user interface
- Input validation
- Estimated uncertainty range
- Educational purpose and limitations

## Testing Results

### Parity Testing

All three notebook and application parity tests passed
with matching predictions to three decimal places.

### Unseen Input Testing

- Low Pollution: 13.400 µg/m³
- Moderate Pollution: 46.432 µg/m³
- High Pollution: 186.443 µg/m³

All three synthetic input requests returned HTTP status 200.

## Prediction Uncertainty

The estimated error margin is 31.364 µg/m³,
calculated using validation errors.

This is an approximate uncertainty range and not
a guaranteed confidence interval.

## Installation

Install the required libraries:

    pip install -r requirements.txt

Run the application:

    python app.py

Open the browser at:

    http://127.0.0.1:5000

## Limitations

The model was trained on historical Beijing air quality
data. Predictions may not generalise to other locations
or future environmental conditions.

This application is intended for educational purposes
and should not be used for medical or safety decisions.

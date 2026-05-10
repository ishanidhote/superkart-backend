import os
import joblib
import numpy as np
import pandas as pd
from flask import Flask, request, jsonify

app = Flask(__name__)

# Load the trained pipeline
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'superkart_model.pkl')
model = joblib.load(MODEL_PATH)

FEATURE_COLUMNS = [
    'Product_Weight',
    'Product_Sugar_Content',
    'Product_Allocated_Area',
    'Product_Type',
    'Product_MRP',
    'Store_Size',
    'Store_Location_City_Type',
    'Store_Type',
    'Store_Age',
]

@app.route('/', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({'status': 'SuperKart Forecasting API is running'}), 200


@app.route('/predict', methods=['POST'])
def predict():
    """
    Predict Product_Store_Sales_Total for one or more records.

    Expected JSON payload:
    {
        "data": [
            {
                "Product_Weight": 12.5,
                "Product_Sugar_Content": "Low Sugar",
                "Product_Allocated_Area": 0.06,
                "Product_Type": "Dairy",
                "Product_MRP": 150.0,
                "Store_Size": "Medium",
                "Store_Location_City_Type": "Tier 2",
                "Store_Type": "Supermarket Type2",
                "Store_Age": 22
            }
        ]
    }
    """
    try:
        payload = request.get_json(force=True)
        records = payload.get('data', [])
        if not records:
            return jsonify({'error': 'No data provided'}), 400

        df_input = pd.DataFrame(records)

        # Validate columns
        missing_cols = [c for c in FEATURE_COLUMNS if c not in df_input.columns]
        if missing_cols:
            return jsonify({'error': f'Missing columns: {missing_cols}'}), 400

        predictions = model.predict(df_input[FEATURE_COLUMNS]).tolist()
        return jsonify({'predictions': predictions}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7860)

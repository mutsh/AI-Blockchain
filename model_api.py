from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import hashlib 

# Load your model pipeline
model = joblib.load("your_model.pkl")

# Define column names in the same order as training data
column_names = [
'CELL_LINE_NAME',
 'TCGA_DESC',
 'DRUG_ID',
 'DRUG_NAME',
 'PUTATIVE_TARGET',
 'PATHWAY_NAME',
 'MIN_CONC',
 'MAX_CONC',
 'AUC',
 'RMSE',
 'Z_SCORE'
]

app = Flask(__name__)
CORS(app)

@app.route("/predict", methods=["POST"])
def predict():
    try:
        input_data = request.json["input"]

        # Wrap the list in a DataFrame with the expected column names
        df_input = pd.DataFrame([input_data], columns=column_names)

        prediction = model.predict(df_input)[0]
        prediction_hash = hashlib.sha256(str(prediction).encode()).hexdigest()
        data_hash = hashlib.sha256(str(input_data).encode()).hexdigest()

        return jsonify({
            "input": input_data,
            "prediction": prediction,
            "prediction_hash": prediction_hash,
            "data_hash": data_hash
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True, port=5000)

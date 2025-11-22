from flask import Flask, request, render_template
import joblib
import numpy as np

app = Flask(__name__)

# Load new small model and label encoder
model = joblib.load("xgb_small.pkl")
label_encoder = joblib.load("label_encoder_small.pkl")

# 5 features used in training
selected_features = [
    "Flow Duration",
    "Tot Fwd Pkts",
    "Tot Bwd Pkts",
    "Flow IAT Mean",
    "Fwd IAT Tot"
]

@app.route("/", methods=["GET", "POST"])
def home():
    prediction_result = None

    if request.method == "POST":
        try:
            # Extract form values in correct order
            input_data = [
                float(request.form["flow_duration"]),
                float(request.form["tot_fwd_pkts"]),
                float(request.form["tot_bwd_pkts"]),
                float(request.form["flow_iat_mean"]),
                float(request.form["fwd_iat_tot"])
            ]

            input_array = np.array([input_data])

            # Predict
            pred = model.predict(input_array)[0]
            pred_label = label_encoder.inverse_transform([pred])[0]

            prediction_result = f"Predicted Traffic Type: {pred_label}"

        except Exception as e:
            prediction_result = f"Error: {str(e)}"

    return render_template("home.html", prediction=prediction_result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)

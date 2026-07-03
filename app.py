from flask import Flask, render_template, request
import pandas as pd
import pickle
import joblib
import random

app = Flask(__name__)

# ============================================================
# LOAD MODEL
# ============================================================

with open("models/plant_disease_model.pkl", "rb") as f:
    model = pickle.load(f)

label_encoders = joblib.load("models/label_encoders.pkl")
target_encoder = joblib.load("models/target_encoder.pkl")

# ============================================================
# HOME PAGE
# ============================================================

@app.route("/")
def home():

    crop_types = label_encoders["crop_type"].classes_

    seasons = label_encoders["season"].classes_

    nitrogen_levels = label_encoders["nitrogen_level"].classes_

    disease_types = label_encoders["disease_type"].classes_

    return render_template(
        "index.html",
        crop_types=crop_types,
        seasons=seasons,
        nitrogen_levels=nitrogen_levels,
        disease_types=disease_types
    )

# ============================================================
# PREDICT
# ============================================================

@app.route("/predict", methods=["POST"])
def predict():

    try:

        record_id = random.randint(1000,9999)

        crop_type = request.form["crop_type"]
        season = request.form["season"]

        temperature = float(request.form["temperature_C"])
        humidity = float(request.form["humidity_percent"])
        rainfall = float(request.form["rainfall_mm"])
        soil_moisture = float(request.form["soil_moisture_percent"])
        leaf_wetness = float(request.form["leaf_wetness_hours"])
        wind_speed = float(request.form["wind_speed_kmph"])
        soil_ph = float(request.form["soil_pH"])

        nitrogen = request.form["nitrogen_level"]

        previous_history = int(request.form["previous_disease_history"])

        days = int(request.form["days_since_planting"])

        disease_occurred = int(request.form["disease_occurred"])

        disease_type = request.form["disease_type"]

        # ======================================
        # LABEL ENCODING
        # ======================================

        crop_type = label_encoders["crop_type"].transform([crop_type])[0]

        season = label_encoders["season"].transform([season])[0]

        nitrogen = label_encoders["nitrogen_level"].transform([nitrogen])[0]

        disease_type = label_encoders["disease_type"].transform([disease_type])[0]

        # ======================================
        # CREATE DATAFRAME
        # ======================================

        input_df = pd.DataFrame([{

            "record_id":record_id,

            "crop_type":crop_type,

            "season":season,

            "temperature_C":temperature,

            "humidity_percent":humidity,

            "rainfall_mm":rainfall,

            "soil_moisture_percent":soil_moisture,

            "leaf_wetness_hours":leaf_wetness,

            "wind_speed_kmph":wind_speed,

            "soil_pH":soil_ph,

            "nitrogen_level":nitrogen,

            "previous_disease_history":previous_history,

            "days_since_planting":days,

            "disease_occurred":disease_occurred,

            "disease_type":disease_type

        }])

        prediction = model.predict(input_df)

        result = target_encoder.inverse_transform(prediction)[0]

        return render_template(
            "result.html",
            prediction=result
        )

    except Exception as e:

        return f"<h2>Error</h2><br>{e}"

# ============================================================
# RUN APP
# ============================================================

if __name__ == "__main__":

    app.run(debug=True)
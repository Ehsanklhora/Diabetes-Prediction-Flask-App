
from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load trained model and scaler
model = joblib.load('diabetes_model.pkl')
scaler = joblib.load('diabetes_scaler.pkl')


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():

    try:
        # Get input values
        pregnancies = float(request.form['Pregnancies'])
        glucose = float(request.form['Glucose'])
        blood_pressure = float(request.form['BloodPressure'])
        skin_thickness = float(request.form['SkinThickness'])
        insulin = float(request.form['Insulin'])
        bmi = float(request.form['BMI'])
        diabetes_pedigree = float(request.form['DiabetesPedigreeFunction'])
        age = float(request.form['Age'])

        # Validate input values
        values = [
            pregnancies, glucose, blood_pressure,
            skin_thickness, insulin, bmi,
            diabetes_pedigree, age
        ]

        if not all(np.isfinite(value) for value in values):
            raise ValueError("Invalid input")

        if not (0 <= pregnancies <= 20 and
                0 <= glucose <= 300 and
                0 <= blood_pressure <= 200 and
                0 <= skin_thickness <= 100 and
                0 <= insulin <= 1000 and
                0 <= bmi <= 80 and
                0 <= diabetes_pedigree <= 3 and
                1 <= age <= 120):

            return render_template(
                'index.html',
                prediction="Please enter values within valid ranges."
            )

        # Prepare input data
        input_data = np.array([[
            pregnancies,
            glucose,
            blood_pressure,
            skin_thickness,
            insulin,
            bmi,
            diabetes_pedigree,
            age
        ]])

        # Scale input data
        scaled_data = scaler.transform(input_data)

        # Make prediction
        result = model.predict(scaled_data)[0]
        probability = model.predict_proba(scaled_data)[0][1] * 100

        if result == 1:
            prediction = "Diabetes Detected"
        else:
            prediction = "No Diabetes Detected"

        return render_template(
    'index.html',
    prediction=prediction,
    probability=round(probability, 2)
)
        

    except (ValueError, TypeError, KeyError):
        return render_template(
            'index.html',
            prediction="Please enter valid numbers in all fields."
        )

    except Exception:
        app.logger.exception("Prediction error")
        return render_template(
            'index.html',
            prediction="Something went wrong. Please try again."
        )


if __name__ == '__main__':
    app.run(debug=True)

# Diabetes Prediction Flask App

A Machine Learning-powered web application that predicts the likelihood of diabetes based on user-provided medical information.

## Project Overview

This project uses a trained Machine Learning model to predict whether a person may have diabetes based on selected health-related inputs.

The application is built with Python and Flask and provides a simple, user-friendly web interface.

## Features

- Diabetes prediction using Machine Learning.
- Estimated diabetes probability.
- User-friendly web interface.
- Input validation and error handling.
- Prediction results displayed clearly.
- Responsive and attractive design.

## Technologies Used

- Python
- Flask
- NumPy
- Scikit-learn
- Joblib
- HTML
- CSS

## Machine Learning Model

The application uses a trained Logistic Regression model and a StandardScaler for preprocessing input data.

## Project Structure

```text
Diabetes-Flask-App/
│
├── app.py
├── diabetes_model.pkl
├── diabetes_scaler.pkl
├── requirements.txt
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/Ehsanklhora/Diabetes-Prediction-Flask-App.git
```

2. Navigate to the project folder:

```bash
cd Diabetes-Prediction-Flask-App
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## Disclaimer

This application is developed for educational and informational purposes only. It is not a substitute for professional medical diagnosis or advice.

## Author

**Ehsan Ali**

GitHub: [Ehsanklhora](https://github.com/Ehsanklhora)

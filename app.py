import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Heart Disease Predictor",
    page_icon="❤️",
    layout="wide"
)

st.title("❤️ Heart Disease Prediction System")
st.write("Compare Multiple Machine Learning Classification Algorithms")

# Select Algorithm
algo = st.selectbox(
    "Select Classification Algorithm",
    [
        "LogisticRegression",
        "DecisionTree",
        "RandomForest",
        "SVM",
        "NaiveBayes",
        "KNN"
    ]
)

# User Inputs

age = st.number_input("Age", 1, 100, 30)

sex = st.selectbox(
    "Sex",
    ["M", "F"]
)

chest_pain = st.selectbox(
    "Chest Pain Type",
    ["ATA", "NAP", "ASY", "TA"]
)

resting_bp = st.number_input(
    "Resting Blood Pressure",
    50,
    250,
    120
)

cholesterol = st.number_input(
    "Cholesterol",
    0,
    700,
    200
)

fasting_bs = st.selectbox(
    "Fasting Blood Sugar",
    [0, 1]
)

resting_ecg = st.selectbox(
    "Resting ECG",
    ["Normal", "ST", "LVH"]
)

max_hr = st.number_input(
    "Maximum Heart Rate",
    50,
    250,
    150
)

exercise_angina = st.selectbox(
    "Exercise Angina",
    ["Y", "N"]
)

oldpeak = st.number_input(
    "Old Peak",
    0.0,
    10.0,
    1.0
)

st_slope = st.selectbox(
    "ST Slope",
    ["Up", "Flat", "Down"]
)

# Encoding

sex_map = {
    "M": 1,
    "F": 0
}

cp_map = {
    "ASY": 0,
    "ATA": 1,
    "NAP": 2,
    "TA": 3
}

ecg_map = {
    "LVH": 0,
    "Normal": 1,
    "ST": 2
}

angina_map = {
    "N": 0,
    "Y": 1
}

slope_map = {
    "Down": 0,
    "Flat": 1,
    "Up": 2
}

# Predict

if st.button("Predict"):

    model = joblib.load(
        f"models/{algo}.pkl"
    )

    data = pd.DataFrame(
        {
            "Age": [age],
            "Sex": [sex_map[sex]],
            "ChestPainType": [cp_map[chest_pain]],
            "RestingBP": [resting_bp],
            "Cholesterol": [cholesterol],
            "FastingBS": [fasting_bs],
            "RestingECG": [ecg_map[resting_ecg]],
            "MaxHR": [max_hr],
            "ExerciseAngina": [angina_map[exercise_angina]],
            "Oldpeak": [oldpeak],
            "ST_Slope": [slope_map[st_slope]]
        }
    )

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("⚠ Heart Disease Detected")
    else:
        st.success("✅ No Heart Disease Detected")

        
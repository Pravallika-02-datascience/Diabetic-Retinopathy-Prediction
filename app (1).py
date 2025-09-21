import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("/content/best_model (5).joblib")

st.set_page_config(page_title="Diabetic Retinopathy Prediction", layout="centered")
st.title("👁️ Diabetic Retinopathy Prediction App")

st.write("This app predicts whether a patient has **Diabetic Retinopathy** based on health vitals.")

# Inputs
age = st.number_input("Age", min_value=1, max_value=120, value=50)
systolic_bp = st.number_input("Systolic Blood Pressure", min_value=50, max_value=250, value=120)
diastolic_bp = st.number_input("Diastolic Blood Pressure", min_value=30, max_value=150, value=80)
cholesterol = st.number_input("Cholesterol", min_value=50, max_value=400, value=180)
ID = st.number_input("Patient ID", min_value=1, value=1)

# Prediction
if st.button("🔍 Predict"):
    X_new = pd.DataFrame([[ID, age, systolic_bp, diastolic_bp, cholesterol]],
                         columns=["ID","age","systolic_bp","diastolic_bp","cholesterol"])
    prediction = model.predict(X_new)[0]
    probability = model.predict_proba(X_new)[0][1]

    st.subheader("Result:")
    if prediction == 1:
        st.error(f"⚠️ High risk of Retinopathy (Probability: {round(probability*100, 2)}%)")
    else:
        st.success(f"✅ No Retinopathy Detected (Probability: {round(probability*100, 2)}%)")

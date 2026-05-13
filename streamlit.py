# app.py

import streamlit as st
import pandas as pd
import joblib

# Load scaler and model
scaler = joblib.load("Scaler.pkl")
model = joblib.load("Model.pkl")

# Streamlit Page Config
st.set_page_config(page_title="Loan Prediction App", page_icon="💰", layout="centered")

# Title
st.title("💰 Loan Approval Prediction")
st.write("Enter applicant details to predict loan approval status.")

st.divider()

# User Inputs
married = st.selectbox("Married", ["Yes", "No"])

applicant_income = st.number_input(
    "Applicant Income",
    min_value=0,
    value=5000,
    step=100
)

education = st.selectbox("Education", ["Graduate", "Not Graduate"])

loan_amount = st.number_input(
    "Loan Amount",
    min_value=0,
    value=150,
    step=10
)

credit_history = st.selectbox("Credit History", [1.0, 0.0])

# Convert categorical values
married = 1 if married == "Yes" else 0
education = 1 if education == "Graduate" else 0

# Create DataFrame
input_data = pd.DataFrame({
    "Married": [married],
    "ApplicantIncome": [applicant_income],
    "Education": [education],
    "LoanAmount": [loan_amount],
    "Credit_History": [credit_history]
})

# Scale Input
scaled_data = scaler.transform(input_data)

# Prediction Button
if st.button("Predict Loan Status"):
    prediction = model.predict(scaled_data)

    if prediction[0] == 1:
        st.success("✅ Loan Approved")
    else:
        st.error("❌ Loan Rejected")

st.divider()
st.caption("Built with Streamlit & Machine Learning")


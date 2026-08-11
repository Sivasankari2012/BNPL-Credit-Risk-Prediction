import streamlit as st
import joblib
import pandas as pd

# Load trained model
model = joblib.load("loan_model.pkl")

# Page configuration
st.set_page_config(
    page_title="BNPL Credit Risk Assessment",
    page_icon="💳",
    layout="centered"
)

# Title
st.title("💳 AI-Powered BNPL Credit Risk Assessment")
st.write("Machine Learning based Loan Approval Prediction System")

# Customer Information
st.header("👤 Customer Information")

age = st.number_input(
    "Age",
    min_value=18,
    max_value=100,
    value=25
)
income = st.number_input(
    "Annual Income",
    min_value=10000,
    value=50000
)
employment = st.number_input(
    "Employment Length (Years)",
    min_value=0,
    value=5
)

# Loan Information
st.header("💰 Loan Information")

loan_amount = st.number_input(
    "Loan Amount",
    min_value=1000,
    value=10000
)
interest_rate = st.number_input(
    "Interest Rate (%)",
    min_value=1.0,
    value=10.5
)

# Credit Information
st.header("📊 Credit Information")
default_history = st.selectbox(
    "Previous Default History",
    ["No", "Yes"]
)
credit_history = st.number_input(
    "Credit History Length",
    min_value=1,
    value=5
)

if st.button("🔍 Assess Credit Risk"):

    default_value = 1 if default_history == "Yes" else 0

    loan_percent_income = loan_amount / income

    # Data preparation
    input_data = pd.DataFrame({
        "person_age": [age],
        "person_income": [income],
        "person_home_ownership": [2],
        "person_emp_length": [employment],
        "loan_intent": [2],
        "loan_grade": [1],
        "loan_amnt": [loan_amount],
        "loan_int_rate": [interest_rate],
        "loan_percent_income": [loan_percent_income],
        "cb_person_default_on_file": [default_value],
        "cb_person_cred_hist_length": [credit_history]
    })

    prediction = model.predict(input_data)

    st.header("📊 Credit Risk Assessment Result")

    # Probability Score
    if hasattr(model, "predict_proba"):
        probability = model.predict_proba(input_data)
        approval_score = probability[0][0] * 100

        st.metric(
            "Approval Probability",
            f"{approval_score:.2f}%"
        )
        if approval_score >= 75:
            risk = "Low Risk 🟢"

        elif approval_score >= 50:
            risk = "Medium Risk 🟡"

        else:
            risk = "High Risk 🔴"

        st.write("### Risk Category")
        st.info(risk)

    # Final Decision
    if prediction[0] == 0:
        st.success("✅ Loan Approved")
    else:
        st.error("❌ Loan Rejected")

    # Customer Summary

    st.write("### Customer Summary")
    summary = pd.DataFrame({
        "Feature": [
            "Age",
            "Annual Income",
            "Loan Amount",
            "Employment Years",
            "Interest Rate"
        ],
        "Value": [
            age,
            income,
            loan_amount,
            employment,
            interest_rate
        ]
    })
    st.table(summary)
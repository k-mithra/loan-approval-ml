import streamlit as st
import pickle
import numpy as np

st.title("Loan Approval Prediction")

model = pickle.load(open("model.pkl", "rb"))

# Basic Inputs
ai = st.number_input("Applicant Income")
ci = st.number_input("Coapplicant Income")
age = st.number_input("Age")
dep = st.number_input("Dependents")
cs = st.number_input("Credit Score")
el = st.number_input("Existing Loans")
dti = st.number_input("DTI Ratio")
sav = st.number_input("Savings")
cv = st.number_input("Collateral Value")
la = st.number_input("Loan Amount")
lt = st.number_input("Loan Term")
edu = st.number_input("Education Level (0/1)")

# Simple selections (convert to 0/1)
emp = st.selectbox("Employment Status", ["Salaried", "Self-employed", "Unemployed"])
marital = st.selectbox("Marital Status", ["Single", "Married"])
purpose = st.selectbox("Loan Purpose", ["Car", "Education", "Home", "Personal"])
property_area = st.selectbox("Property Area", ["Semiurban", "Urban", "Rural"])
gender = st.selectbox("Gender", ["Male", "Female"])
employer = st.selectbox("Employer Category", ["Government", "MNC", "Private", "Unemployed"])

# Encoding
emp_s, emp_se, emp_u = 0,0,0
if emp=="Salaried": emp_s=1
elif emp=="Self-employed": emp_se=1
else: emp_u=1

mar_single = 1 if marital=="Single" else 0

lp_car, lp_edu, lp_home, lp_per = 0,0,0,0
if purpose=="Car": lp_car=1
elif purpose=="Education": lp_edu=1
elif purpose=="Home": lp_home=1
else: lp_per=1

pa_semi, pa_urban = 0,0
if property_area=="Semiurban": pa_semi=1
elif property_area=="Urban": pa_urban=1

gen_male = 1 if gender=="Male" else 0

ec_gov, ec_mnc, ec_priv, ec_unemp = 0,0,0,0
if employer=="Government": ec_gov=1
elif employer=="MNC": ec_mnc=1
elif employer=="Private": ec_priv=1
else: ec_unemp=1

# Final input (VERY IMPORTANT ORDER)
input_data = np.array([[ai, ci, age, dep, cs, el, dti, sav, cv, la, lt, edu,
                        emp_s, emp_se, emp_u,
                        mar_single,
                        lp_car, lp_edu, lp_home, lp_per,
                        pa_semi, pa_urban,
                        gen_male,
                        ec_gov, ec_mnc, ec_priv, ec_unemp]])

# Prediction
if st.button("Predict"):
    result = model.predict(input_data)
    if result[0] == 1:
        st.success("Loan Approved ✅")
    else:
        st.error("Loan Not Approved ❌")
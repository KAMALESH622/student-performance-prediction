
import streamlit as st
import pandas as pd
import joblib

# Load trained models
marks_model = joblib.load("student_marks_model.pkl")
result_model = joblib.load("student_result_model.pkl")

st.set_page_config(page_title="Student Performance Prediction", page_icon="🎓")

st.title("🎓 Student Performance Prediction")
st.write("Predict a student's final marks and academic result using Machine Learning.")

st.subheader("Enter Student Details")

# Student information
school = st.selectbox("School", ["GP", "MS"])
sex = st.selectbox("Gender", ["F", "M"])
age = st.slider("Age", 15, 22, 17)
studytime = st.selectbox("Weekly Study Time", [1, 2, 3, 4])
failures = st.selectbox("Past Class Failures", [0, 1, 2, 3])
schoolsup = st.selectbox("Extra School Support", ["yes", "no"])
famsup = st.selectbox("Family Support", ["yes", "no"])
internet = st.selectbox("Internet Access", ["yes", "no"])
absences = st.number_input("Number of Absences", min_value=0, max_value=100, value=2)

# Previous grades
g1 = st.slider("First Period Grade (G1)", 0, 20, 10)
g2 = st.slider("Second Period Grade (G2)", 0, 20, 10)

# Prepare input
input_data = pd.DataFrame([{
    "school": school,
    "sex": sex,
    "age": age,
    "studytime": studytime,
    "failures": failures,
    "schoolsup": schoolsup,
    "famsup": famsup,
    "internet": internet,
    "absences": absences,
    "G1": g1,
    "G2": g2
}])

st.subheader("Prediction")

if st.button("Predict Student Performance"):
    st.info("The prediction will work only if these input columns match the features used during model training.")
    st.write("Input details:", input_data)

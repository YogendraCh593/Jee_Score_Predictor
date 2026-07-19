import streamlit as st
import pandas as pd
import pickle

st.set_page_config(
    page_title="JEE Score Predictor",
    
    layout="centered"
)

with open("jee_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title(" JEE Score Predictor")

st.write("Enter the student details below.")

study_hours = st.slider(
    "Study Hours Per Day",
    0.0,
    15.0,
    6.0
)

practice_hours = st.slider(
    "Practice Hours Per Day",
    0.0,
    10.0,
    3.0
)

pyqs = st.number_input(
    "Number of PYQs Solved",
    0,
    500,
    100
)

attendance = st.slider(
    "Attendance Percentage",
    0,
    100,
    80
)

materials = st.selectbox(
    "Study Material Used",
    [
        "NCERT Only",
        "NCERT + Coaching",
        "Coaching + Books",
        "Everything"
    ]
)

mock_attempted = st.checkbox("Mock Test Attempted")

if mock_attempted:
    mock_score = st.slider(
        "Average Mock Test Score",
        0,
        300,
        150
    )
else:
    mock_score = None

if st.button("Predict JEE Score"):

    student = pd.DataFrame(
        {
            "Study_Hours":[study_hours],
            "Practice_Hours":[practice_hours],
            "PYQs_Solved":[pyqs],
            "Attendance_Percent":[attendance],
            "Materials_Used":[materials],
            "Mock_Test_Average":[mock_score]
        }
    )

    prediction = model.predict(student)[0]

    prediction = max(0, min(300, prediction))

    st.success(f"Predicted JEE Score : {prediction:.2f} / 300")

    st.progress(int(prediction / 300 * 100))

    if prediction < 120:
        st.error("Needs Improvement")
        st.write("Focus on concepts and solve more PYQs.")

    elif prediction < 180:
        st.warning("Average Performance")
        st.write("Increase mock test practice and improve accuracy.")

    elif prediction < 240:
        st.info("Good Performance")
        st.write("You are on the right track. Keep practicing.")

    else:
        st.success("Excellent Performance")
        st.write("Strong chance of scoring well in JEE.")

st.write("---")

st.subheader("Sample Dataset")

df = pd.read_excel("JEE_Score_Dataset_400.xlsx")

st.dataframe(df.head())

st.write("---")


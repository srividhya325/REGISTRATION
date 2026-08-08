import streamlit as st
import pandas as pd

# Load course data
courses = pd.read_csv("courses.csv")

st.title("AI-Powered Registration Assistant")

st.header("Student Details")

student_name = st.text_input("Student Name")
cgpa = st.number_input("Current CGPA", min_value=0.0, max_value=10.0, step=0.1)

completed_courses = st.multiselect(
    "Completed Courses",
    [
        "Programming Fundamentals",
        "Data Structures",
        "Database Management Systems"
    ]
)

st.header("Eligibility Check")

eligible = []
ineligible = []

for _, row in courses.iterrows():
    if (
        row["Prerequisite"] in completed_courses and
        cgpa >= row["Min_CGPA"]
    ):
        eligible.append(row["Course"])
    else:
        ineligible.append(row["Course"])

st.subheader("Eligible Courses")
if eligible:
    for course in eligible:
        st.success(course)
else:
    st.warning("No eligible courses found.")

st.subheader("Not Eligible Courses")
for course in ineligible:
    st.error(course)

st.header("Registration Guidance")

question = st.text_input("Ask a registration question")

if question:
    question = question.lower()

    if "eligible" in question:
        st.write("You can register for the courses shown in the eligible list.")
    elif "cgpa" in question:
        st.write(f"Your current CGPA is {cgpa}.")
    elif "register" in question:
        st.write("Select eligible courses and submit your registration.")
    elif "prerequisite" in question:
        st.write("Each course requires completion of its prerequisite course.")
    else:
        st.write("Please contact the academic office for further assistance.")
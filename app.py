import csv
import streamlit as st

st.title("AI Student Marks Prediction System")

hours_list = []
marks_list = []

with open("student_data.csv", mode="r", newline="", encoding="utf-8") as file:
  reader = csv.DictReader(file)
  for row in reader:
    hours_list.append(float(row["Study_Hours"]))
    marks_list.append(float(row["Marks"]))

n = len(hours_list)
mean_x = sum(hours_list) / n
mean_y = sum(marks_list) / n

num = sum((x - mean_x) * (y - mean_y) for x, y in zip(hours_list, marks_list))
den = sum((x - mean_x) ** 2 for x in hours_list)

m = num / den if den != 0 else 0
b = mean_y - m * mean_x

study_hours = st.number_input(
    "Student ne kitne ghante parhai ki?",
    min_value=0.0,
    max_value=24.0,
    value=6.5,
    step=0.5,
)

if st.button("Predict Marks"):
  predicted = m * study_hours + b
  st.success(f"Predicted Marks: {predicted:.2f}%")
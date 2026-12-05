import csv
import streamlit as st

# Page config for clean mobile app look
st.set_page_config(page_title="AI Student Marks Prediction", page_icon="🎓")

# Hide Fork, GitHub icon, and bottom Streamlit badge (keep 3-dots menu)
hide_streamlit_style = """
    <style>
    [data-testid="stToolbarActions"] {
        display: none !important;
    }
    .stAppDeployButton {
        display: none !important;
    }
    footer {visibility: hidden;}
    div[data-testid="stStatusWidget"] {visibility: hidden;}
    div[class*="viewerBadge"] {display: none !important;}
    </style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

st.title("🎓 AI Student Marks Prediction System")

# Load dataset and train Linear Regression model (y = mx + b)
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

# User Inputs
study_hours = st.number_input(
    "Student ne kitne ghante parhai ki?",
    min_value=0.0,
    max_value=24.0,
    value=6.5,
    step=0.5,
)

target_marks = st.slider(
    "Apne Target Marks (%) select karein:",
    min_value=40,
    max_value=100,
    value=85,
    step=5,
)

if st.button("Predict Marks & Get AI Plan"):
    # Forward Prediction (clamped between 0 and 100)
    raw_predicted = m * study_hours + b
    predicted = max(0.0, min(100.0, raw_predicted))

    st.success(f"📊 Predicted Marks: **{predicted:.2f}%**")

    st.divider()
    st.subheader("🧠 AI Study Plan & Target Marks Coach")

    # Performance Category & Smart Study Advice
    if predicted < 50:
        st.error("⚠️ **Status: High Risk (Needs Immediate Focus)**")
        st.write(
            "**AI Advice:** Abhi ke study hours ke mutabiq marks kam rehne ka khatra hai. "
            "Rozana mobile/social media distractions kam karein aur core topics ki daily revision shuru karein."
        )
    elif predicted < 75:
        st.warning("📈 **Status: Average Track (Good Potential)**")
        st.write(
            "**AI Advice:** Aap passing aur average zone mein hain, lekin thori si extra consistency se "
            "score kaafi behtar ho sakta hai. Rozana past papers aur practice questions solve karein."
        )
    else:
        st.info("🌟 **Status: Strong Track (Excellent Performance)**")
        st.write(
            "**AI Advice:** Aapki tayari bohot zabardast chal rahi hai! Is routine ko barqarar rakhein "
            "aur top position ke liye weak topics ko refine karein."
        )

    # Reverse Prediction for Target Marks: x = (y - b) / m
    if m > 0:
        required_hours = (target_marks - b) / m
        required_hours = max(0.0, min(24.0, required_hours))
        extra_hours = required_hours - study_hours

        st.markdown(f"🎯 **Target Goal ({target_marks}% Marks) Analysis:**")
        if extra_hours > 0:
            st.write(
                f"• Is target tak pohanchne ke liye aapko rozana taqreeban **{required_hours:.1f} ghante** parhna hoga.\n"
                f"• Aapko apne current schedule mein **+{extra_hours:.1f} ghante** rozana barhane honge."
            )
        else:
            st.write(
                f"• Mubarak ho! Aapke current **{study_hours:.1f} ghante** aapke **{target_marks}%** target ke liye kaafi hain "
                f"(minimum zaroorat taqreeban **{required_hours:.1f} ghante** hai)."
            )

import csv
import streamlit as st

# Page config for clean mobile app look
st.set_page_config(page_title="AI Student Marks Prediction", page_icon="🎓", layout="centered")

# Professional Mobile UI + Hide bottom Streamlit/GitHub badges & title link icon
custom_mobile_css = """
    <style>
    /* Upar wala Fork aur GitHub icon hide (3 dots menu baqi rahega) */
    [data-testid="stToolbarActions"],
    .stAppDeployButton {
        display: none !important;
    }

    /* Title ke saath jo chhota link icon (🔗) aata hai usay hide karein */
    [data-testid="stHeaderActionElements"],
    .stMarkdown a[href^="#"] {
        display: none !important;
    }

    /* Neeche wala Blue Avatar aur Red Streamlit Crown Badge poori tarah hide karein */
    footer,
    [data-testid="stFooter"],
    [data-testid="stStatusWidget"],
    [data-testid="stDecoration"],
    div[class*="viewerBadge"],
    div[class*="profileContainer"],
    div[class*="hostedWithStreamlit"],
    a[href*="streamlit.io"],
    a[href*="share.streamlit.io"] {
        display: none !important;
        visibility: hidden !important;
        opacity: 0 !important;
        height: 0 !important;
        width: 0 !important;
        pointer-events: none !important;
    }

    /* Mobile screen par top padding kam aur clean layout */
    .block-container {
        padding-top: 1.5rem !important;
        padding-bottom: 2rem !important;
    }

    /* Predict Button ko full-width aur professional look dein */
    div.stButton > button {
        width: 100%;
        border-radius: 10px;
        padding: 0.65rem 1rem;
        font-weight: 600;
        font-size: 1rem;
        background: linear-gradient(90deg, #10b981, #059669);
        color: white;
        border: none;
        box-shadow: 0 4px 12px rgba(16, 185, 129, 0.25);
    }
    div.stButton > button:hover {
        background: linear-gradient(90deg, #059669, #047857);
        color: white;
    }
    </style>
"""
st.markdown(custom_mobile_css, unsafe_allow_html=True)

# Clean Professional App Header
st.markdown(
    """
    <div style="text-align: center; padding: 10px 0 18px 0;">
        <div style="font-size: 2.4rem;">🎓</div>
        <h2 style="margin: 4px 0; font-weight: 700;">AI Student Marks Prediction</h2>
        <p style="color: #9ca3af; font-size: 0.92rem; margin: 0;">
            Smart Academic Score Predictor & AI Study Coach
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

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
    "📚 Rozana kitne ghante parhai ki? (Study Hours)",
    min_value=0.0,
    max_value=24.0,
    value=6.5,
    step=0.5,
)

target_marks = st.slider(
    "🎯 Apne Target Marks (%) select karein:",
    min_value=40,
    max_value=100,
    value=85,
    step=5,
)

st.write("")
if st.button("Predict Marks & Get AI Plan"):
    raw_predicted = m * study_hours + b
    predicted = max(0.0, min(100.0, raw_predicted))

    # Highlighted Score Card
    st.markdown(
        f"""
        <div style="
            background: rgba(16, 185, 129, 0.12);
            border: 1px solid rgba(16, 185, 129, 0.4);
            border-radius: 12px;
            padding: 16px;
            text-align: center;
            margin-top: 10px;
        ">
            <div style="font-size: 0.9rem; color: #a7f3d0;">Predicted Exam Score</div>
            <div style="font-size: 2.2rem; font-weight: 800; color: #10b981;">{predicted:.2f}%</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()
    st.subheader("🧠 AI Study Plan & Target Marks Coach")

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

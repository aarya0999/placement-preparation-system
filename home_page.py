
# Buttons for both projects
import streamlit as st
import subprocess
import webbrowser
import sys
import os

st.set_page_config(page_title="Placement Prediction System", page_icon="🎓", layout="centered")

# --- Custom CSS for Styling ---
st.markdown("""
    <style>
        body {
            background: linear-gradient(135deg, #f0f4ff, #e8f0fe);
        }
        .title {
            text-align: center;
            font-size: 38px;
            color: #1E3A8A;
            font-weight: 900;
            margin-bottom: 0.5em;
        }
        .subtitle {
            text-align: center;
            font-size: 18px;
            color: #3B82F6;
            margin-bottom: 2em;
        }
        .button {
            background-color: #2563EB;
            color: white;
            padding: 12px 25px;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        .button:hover {
            background-color: #1D4ED8;
            transform: scale(1.05);
        }
        .footer {
            text-align: center;
            color: #6B7280;
            margin-top: 40px;
            font-size: 14px;
        }
    </style>
""", unsafe_allow_html=True)

# --- Page Content ---
st.markdown("<h1 class='title'>🎓 Placement Preparation System</h1>", unsafe_allow_html=True)
#st.markdown("<p class='subtitle'>Select a project to get started</p>", unsafe_allow_html=True)

col1, col2,col3 = st.columns(3)

# --- Project 1 Card ---
with col1:
    st.markdown("### 🧾 Evaluation Based on Achievements")
    st.markdown("Evaluate your performance and achievements intelligently.")
    if st.button("🚀 Launch Evaluation App", key="eval", use_container_width=True):
        eval_path = os.path.join(os.getcwd(), "Evaluation based on achievements", "Eval_app.py")
        subprocess.Popen([sys.executable, "-m", "streamlit", "run", eval_path])
        st.success("Launching Evaluation App...")
    st.markdown("</div>", unsafe_allow_html=True)

# --- Project 2 Card ---
with col2:
    st.markdown("### 🧠 Quiz Generator")
    st.markdown("Generate and attempt quizzes for interview preparation.")
    if st.button("🧩 Launch Quiz App", key="quiz", use_container_width=True):
        quiz_path = os.path.join(os.getcwd(), "Quize", "Quize_app.py")
        subprocess.Popen([sys.executable, "-m", "streamlit", "run", quiz_path])
        st.success("Launching Quiz Generator...")
    st.markdown("</div>", unsafe_allow_html=True)
    
    # --- Project 3 Card ---
with col3:
    st.markdown("### 🧠 Resume Maker")
    st.markdown("Create professional resumes effortlessly.")
    if st.button("🧩 Launch Resume Maker App", key="Resume", use_container_width=True):
        resume_path = os.path.join(os.getcwd(), "resume maker", "resume.html")
        webbrowser.open_new_tab(resume_path)
        st.success("Opening Resume Maker in your browser...")

# --- Footer ---
#st.markdown("<p class='footer'>Developed by <b>Muhammad Danish,</b> © 2025</p>", unsafe_allow_html=True)



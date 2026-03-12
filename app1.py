import streamlit as st

st.title("🎓 Student Evaluation")
st.write("Fill the student details below:")

# Inputs
cgpa = st.number_input("CGPA", 0.0, 10.0, 7.0, step=0.1)
comm = st.selectbox("Communication Skill", ["Low", "Satisfactory", "Better", "Good", "Excellent"])
interns = st.number_input("Internships", 0, 10,2, 1)
projects = st.number_input("Projects", 0, 10,2, 1)

# Thresholds
cgpa_thresh = 6.0
comm_levels = {"Low": 1, "Satisfactory": 2, "Better": 3, "Good": 4, "Excellent": 5}
comm_thresh = 3  # 'Better' or above
intern_thresh = 1
proj_thresh = 7

if st.button("Predict Placement"):
    improvements = []
    weak_count = 0  # count how many inputs are below threshold

    # Check each condition
    if cgpa < cgpa_thresh:
        improvements.append("📘 Focus on improving your academic performance (CGPA).")
        weak_count += 1
    if comm_levels[comm] < comm_thresh:
        improvements.append("💬 Try to improve your communication skills through practice and interaction.")
        weak_count += 1
    if interns < intern_thresh:
        improvements.append("💼 Gain more internship experience to strengthen your profile.")
        weak_count += 1
    if projects < proj_thresh:
        improvements.append("🧠 Work on more practical projects to build strong technical skills.")
        weak_count += 1

    # Decision logic
    if weak_count >= 2:
        st.error("❌ Student may NOT be placed currently.\n\n**Suggestions for Improvement:**\n\n" + "\n".join(improvements))
    else:
        st.success("✅ Great! You are likely to be placed.")
        if improvements:
            st.info("💡 **Area to Improve:**\n\n" + "\n".join(improvements))

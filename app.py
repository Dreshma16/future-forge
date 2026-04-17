import streamlit as st
import pandas as pd

st.title("🎯 FutureForge - Career Planner")

# FILE PATH (MAKE SURE FILE IS IN SAME FOLDER)
file = "FutureForge_Full_Dataset.xlsx"

# MAIN CATEGORY
category = st.selectbox(
    "Who are you?",
    ["Student", "Private Job Seeker", "Government Job Aspirant"]
)

# ---------------- STUDENT ----------------
if category == "Student":

    data = pd.read_excel(file, sheet_name="Colleges")

    rank = st.number_input("Enter your Rank", min_value=1)
    budget = st.number_input("Enter your Budget (₹ Lakhs)", min_value=1.0)

    if st.button("Get Colleges"):

        result = data[
            (data["Rank Cutoff"] >= rank) &
            (data["Fees (₹ Lakhs)"] <= budget)
        ]

        if result.empty:
            st.warning("No colleges found")
        else:
            st.success("Recommended Colleges")
            st.dataframe(result)

# ---------------- PRIVATE JOB ----------------
elif category == "Private Job Seeker":

    data = pd.read_excel(file, sheet_name="Private Jobs")

    level = st.selectbox("Select Job Level", ["High", "Medium", "Low"])

    if st.button("Show Jobs"):

        result = data[data["Level"] == level]

        if result.empty:
            st.warning("No jobs found")
        else:
            st.success("Job Opportunities")
            st.dataframe(result)

# ---------------- GOVT JOB ----------------
elif category == "Government Job Aspirant":

    data = pd.read_excel(file, sheet_name="Government Jobs")

    group = st.selectbox("Select Group", ["Group 1", "Group 2", "Group 3"])

    if st.button("Show Govt Jobs"):

        result = data[data["Group"] == group]

        if result.empty:
            st.warning("No jobs found")
        else:
            st.success("Government Jobs")
            st.dataframe(result)
            st.subheader("🧠 Career Guidance")

career = st.selectbox(
    "Select your target career",
    ["Software Developer", "Data Scientist", "Cyber Security", "Government Job"]
)
career_info = {
    "Software Developer": {
        "skills": ["Python", "DSA", "Web Development"],
        "salary": "5-20 LPA",
        "growth": "High"
    },
    "Data Scientist": {
        "skills": ["Python", "Machine Learning", "Statistics"],
        "salary": "6-25 LPA",
        "growth": "High"
    },
    "Cyber Security": {
        "skills": ["Networking", "Linux", "Security Tools"],
        "salary": "5-18 LPA",
        "growth": "High"
    },
    "Government Job": {
        "skills": ["Aptitude", "GK", "Reasoning"],
        "salary": "3-10 LPA",
        "growth": "Stable"
    }
}
if st.button("Show Career Details", key="career_btn"):

    info = career_info[career]

    st.write("💰 Salary:", info["salary"])
    st.write("📈 Growth:", info["growth"])
    st.write("🧠 Required Skills:", info["skills"])
def roadmap(career):
    plans = {
        "Software Developer": [
            "Year 1: Learn programming",
            "Year 2: Data Structures",
            "Year 3: Build projects",
            "Year 4: Internship",
            "Year 5: Job"
        ],
        "Data Scientist": [
            "Year 1: Python + Math",
            "Year 2: Statistics",
            "Year 3: ML Projects",
            "Year 4: Internship",
            "Year 5: Job"
        ]
    }
    return plans.get(career, [])

if st.button("Show 5-Year Plan", key="roadmap_btn"):

    info = career_info[career]

    st.write("💰 Salary:", info["salary"])
    st.write("📈 Growth:", info["growth"])
    st.write("🧠 Required Skills:", info["skills"])
    
if st.button("Check Skill Gap", key="skill_btn"):

    plan = roadmap(career)

    for step in plan:
        st.write(step)
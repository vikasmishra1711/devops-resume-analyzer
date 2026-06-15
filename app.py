import streamlit as st

st.set_page_config(page_title="DevOps Resume Analyzer")

st.title("🚀 DevOps Resume Analyzer")

name = st.text_input("Enter Your Name")

skills = st.multiselect(
    "Select Your Skills",
    [
        "Linux",
        "Git",
        "Docker",
        "Jenkins",
        "Ansible",
        "AWS",
        "Kubernetes"
    ]
)

experience = st.slider(
    "Years of Experience",
    0,
    10,
    1
)

if st.button("Analyze Resume"):

    score = len(skills) * 10 + experience * 5

    if score > 100:
        score = 100

    st.success(
        f"{name}, your DevOps Readiness Score is {score}%"
    )
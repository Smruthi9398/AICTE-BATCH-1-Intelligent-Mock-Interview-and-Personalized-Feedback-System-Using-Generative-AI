import streamlit as st

st.title("Interview Dashboard")

option = st.selectbox(
    "Choose Interview Type",
    [
        "Java",
        "Python",
        "DSA",
        "HR"
    ]
)

if st.button("Start Interview"):

    st.success(
        f"{option} Interview Started"
    )
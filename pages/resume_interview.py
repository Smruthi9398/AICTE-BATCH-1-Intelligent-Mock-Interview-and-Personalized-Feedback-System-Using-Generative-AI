import streamlit as st

from utils.resume_parser import extract_resume_text
from ai.resume_question_generator import generate_questions

st.title("Resume Based Interview")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file:

    resume_text = extract_resume_text(
        uploaded_file
    )

    st.success(
        "Resume Uploaded Successfully"
    )

    if st.button(
        "Generate Questions"
    ):

        with st.spinner(
            "Generating..."
        ):

            questions = generate_questions(
                resume_text
            )

        st.write(questions)
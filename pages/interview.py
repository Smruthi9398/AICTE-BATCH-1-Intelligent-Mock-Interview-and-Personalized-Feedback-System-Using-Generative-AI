import streamlit as st
from ai.gemini_feedback import evaluate_answer
from utils.save_result import save_result

from interview.java_questions import java_questions
from interview.python_questions import python_questions
from interview.dsa_questions import dsa_questions
from interview.hr_questions import hr_questions

st.title("Mock Interview")

domain = st.selectbox(
    "Select Domain",
    [
        "Java",
        "Python",
        "DSA",
        "HR"
    ]
)

if domain == "Java":
    questions = java_questions

elif domain == "Python":
    questions = python_questions

elif domain == "DSA":
    questions = dsa_questions

else:
    questions = hr_questions

for i, q in enumerate(questions):

    st.subheader(
        f"Question {i+1}"
    )

    st.write(q)

    answer = st.text_area(
        "Your Answer",
        key=i
    )

    if st.button(
        f"Evaluate Question {i+1}"
    ):

        with st.spinner(
            "Gemini is evaluating..."
        ):

            feedback = evaluate_answer(
                q,
                answer
            )
            save_result(
                domain,
                q,
                answer,
                 feedback
            )

        st.success(
            "Evaluation Completed"
        )
        st.write(feedback)
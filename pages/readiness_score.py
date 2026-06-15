import streamlit as st
import sqlite3
import pandas as pd

from ai.readiness_analyzer import analyze_readiness
from utils.pdf_generator import generate_pdf

st.title("AI Readiness Score")

if "username" not in st.session_state:

    st.warning(
        "Please login first."
    )

else:

    username = st.session_state["username"]

    conn = sqlite3.connect(
        "database/interview.db"
    )

    df = pd.read_sql_query(
        """
        SELECT *
        FROM interview_results
        WHERE username=?
        """,
        conn,
        params=(username,)
    )

    conn.close()

    if len(df) == 0:

        st.warning(
            "No interview data found."
        )

    else:

        st.subheader(
            f"{username}'s Readiness Report"
        )

        if "report" not in st.session_state:
            st.session_state.report = None

        if st.button(
            "Generate Readiness Report"
        ):

            with st.spinner(
                "Analyzing..."
            ):

                interview_data = (
                    df.to_string()
                )

                st.session_state.report = (
                    analyze_readiness(
                        interview_data
                    )
                )

        if st.session_state.report:

            st.success(
                "Analysis Complete"
            )

            st.write(
                st.session_state.report
            )

            pdf_file = generate_pdf(
                st.session_state.report
            )

            with open(
                pdf_file,
                "rb"
            ) as file:

                st.download_button(
                    label="📥 Download Report",
                    data=file,
                    file_name=f"{username}_Interview_Report.pdf",
                    mime="application/pdf"
                )
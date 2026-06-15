import sqlite3
import streamlit as st


def save_result(
    domain,
    question,
    answer,
    feedback
):

    username = st.session_state.get(
        "username",
        "Unknown"
    )

    conn = sqlite3.connect(
        "database/interview.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO interview_results
        (
            username,
            domain,
            question,
            answer,
            feedback
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            username,
            domain,
            question,
            answer,
            feedback
        )
    )

    conn.commit()
    conn.close()
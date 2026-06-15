import streamlit as st
import sqlite3
import pandas as pd

st.title("Interview History")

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

    st.write(
        f"Logged in as: {username}"
    )

    st.dataframe(
        df,
        use_container_width=True
    )
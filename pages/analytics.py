import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

st.title("Interview Analytics")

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
            f"{username}'s Analytics"
        )

        domain_count = (
            df["domain"]
            .value_counts()
            .reset_index()
        )

        domain_count.columns = [
            "Domain",
            "Count"
        ]

        fig = px.bar(
            domain_count,
            x="Domain",
            y="Count",
            title="Questions Attempted"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )
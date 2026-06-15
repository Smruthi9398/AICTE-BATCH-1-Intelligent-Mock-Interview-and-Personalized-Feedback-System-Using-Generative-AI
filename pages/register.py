import streamlit as st
import sqlite3

st.title("Register")

username = st.text_input("Username")

email = st.text_input("Email")

password = st.text_input(
    "Password",
    type="password"
)

if st.button("Register"):

    conn = sqlite3.connect(
        "database/interview.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO users
        (username,email,password)
        VALUES(?,?,?)
        """,
        (
            username,
            email,
            password
        )
    )

    conn.commit()

    conn.close()

    st.success(
        "Registration Successful"
    )
import streamlit as st
if "username" in st.session_state:

    st.success(
        f"Welcome, {st.session_state['username']} 👋"
    )

st.set_page_config(
    page_title="AI Mock Interview System",
    page_icon="🎯",
    layout="wide"
)

# Show logged-in user
if "username" in st.session_state:

    st.sidebar.success(
        f"👤 {st.session_state['username']}"
    )

    if st.sidebar.button("Logout"):

        st.session_state.clear()

        st.rerun()

st.title(
    "🎯 Intelligent Mock Interview and Personalized Feedback System Using Generative AI"
)

# Welcome Message
if "username" in st.session_state:

    st.success(
        f"Welcome, {st.session_state['username']} 👋"
    )

st.markdown("---")

st.header("📌 Project Overview")

st.write("""
This project helps students prepare for interviews using Artificial Intelligence.

The system can:

• Conduct Mock Interviews

• Generate Resume-Based Questions

• Provide Personalized Feedback

• Analyze Performance

• Calculate AI Readiness Score
""")

st.markdown("---")

st.header("🚀 Features")

col1, col2 = st.columns(2)

with col1:

    st.success("AI Mock Interview")

    st.success("Resume-Based Interview")

    st.success("Personalized Feedback")

with col2:

    st.success("Interview Analytics")

    st.success("AI Readiness Score")

    st.success("Performance Tracking")

st.markdown("---")

st.header("🎯 Project Details")

st.write(
    "**Project Title:** Intelligent Mock Interview and Personalized Feedback System Using Generative AI"
)

st.write(
    "**Domain:** Artificial Intelligence & Machine Learning"
)

st.write(
    "**SDG:** SDG 4 - Quality Education"
)

st.markdown("---")

st.header("👩‍💻 Project Team")

st.markdown("""
### Team Members

- Smruthi
- Karishma
- Nikhat
""")

st.markdown("---")

st.success(
    "Welcome to the AI Mock Interview System 🚀"
)
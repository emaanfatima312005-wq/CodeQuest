
import streamlit as st

from utils.database import (
    initialize_database,
    register_student,
    authenticate_student,
)


def register_callback():
    """Register a student and automatically log them in."""

    name = st.session_state.get("register_name", "").strip()
    username = st.session_state.get("register_username", "").strip()
    password = st.session_state.get("register_password", "")
    experience = st.session_state.get("register_experience")

    success, message = register_student(
        name,
        username,
        password,
        experience,
    )

    if success:
        student = authenticate_student(username, password)

        st.session_state["current_student"] = student
        st.session_state["authenticated"] = True
        st.session_state["auth_message"] = None
    else:
        st.session_state["auth_message"] = message


def login_callback():
    """Authenticate an existing student."""

    username = st.session_state.get("login_username", "")
    password = st.session_state.get("login_password", "")

    student = authenticate_student(username, password)

    if student:
        st.session_state["current_student"] = student
        st.session_state["authenticated"] = True
        st.session_state["auth_message"] = None
    else:
        st.session_state["auth_message"] = (
            "Incorrect username or password. Please try again."
        )


def show_auth():
    initialize_database()

    st.markdown(
        """
        <div style="text-align:center; padding:25px 0 10px;">
            <h1>🤖 CodeQuest</h1>
            <p style="font-size:18px;">
                Your journey to becoming a Python master starts here.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    login_tab, register_tab = st.tabs(
        ["🔐 Login", "✨ Create Account"]
    )

    with login_tab:
        st.subheader("Welcome Back!")
        st.write("Continue your Python learning journey.")

        with st.form("login_form"):
            st.text_input(
                "Username",
                key="login_username",
                placeholder="Enter your username",
            )

            st.text_input(
                "Password",
                type="password",
                key="login_password",
                placeholder="Enter your password",
            )

            st.form_submit_button(
                "Login to CodeQuest",
                type="primary",
                use_container_width=True,
                on_click=login_callback,
            )

    with register_tab:
        st.subheader("Create Your Student Account")
        st.write("Your personal learning progress will be saved.")

        with st.form("register_form"):
            st.text_input(
                "Full Name",
                key="register_name",
                placeholder="Enter your full name",
            )

            st.text_input(
                "Username",
                key="register_username",
                placeholder="Choose a username",
            )

            st.text_input(
                "Password",
                type="password",
                key="register_password",
                placeholder="At least 8 characters",
            )

            st.selectbox(
                "Your Python Experience",
                [
                    "Complete Beginner",
                    "I know the basics",
                    "I can write simple programs",
                    "I am comfortable with Python",
                ],
                key="register_experience",
            )

            st.form_submit_button(
                "Create My Account",
                type="primary",
                use_container_width=True,
                on_click=register_callback,
            )

    message = st.session_state.get("auth_message")

    if message:
        st.error(message)

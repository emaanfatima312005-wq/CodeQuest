
import streamlit as st

from utils.session import initialize_session


def start_assessment():
    """Save player information and navigate to assessment."""

    st.session_state["player_name"] = st.session_state["onboarding_name"]
    st.session_state["python_experience"] = st.session_state[
        "onboarding_experience"
    ]
    st.session_state["navigation"] = "Assessment"


def show_onboarding():
    initialize_session()

    st.title("🚀 Welcome to CodeQuest!")
    st.subheader("Your journey to becoming a Python master starts here.")

    st.write(
        "CodeQuest is a game-based Python learning platform. "
        "You will guide a robot through different missions, solve "
        "programming challenges, earn XP, and unlock new worlds."
    )

    st.divider()

    st.header("👤 Create Your Player Profile")

    st.text_input(
        "What should we call you?",
        value=st.session_state.player_name,
        key="onboarding_name",
        placeholder="Enter your name",
    )

    st.selectbox(
        "How much Python do you know?",
        [
            "Complete Beginner",
            "I know the basics",
            "I can write simple programs",
            "I am comfortable with Python",
        ],
        key="onboarding_experience",
    )

    st.button(
        "Continue to Assessment 🚀",
        type="primary",
        use_container_width=True,
        on_click=start_assessment,
    )

    st.divider()

    st.header("🎮 What Awaits You?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🧩 Learn")
        st.write(
            "Practice Python conditionals, loops, and debugging."
        )

    with col2:
        st.markdown("### 🏆 Earn")
        st.write(
            "Complete missions and collect experience points."
        )

    with col3:
        st.markdown("### 🗺️ Explore")
        st.write(
            "Unlock new missions as your programming skills grow."
        )

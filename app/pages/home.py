
import streamlit as st

from game.game_engine import get_all_missions
from game.rewards import calculate_level
from utils.session import initialize_session


def show_home():
    initialize_session()

    st.title("🤖 Welcome to CodeQuest!")
    st.subheader("Your Python adventure starts here.")

    st.write(
        "Learn Python programming through interactive robot missions. "
        "Solve challenges, fix bugs, earn XP, and become a Python master!"
    )

    st.divider()

    # Player overview
    total_xp = st.session_state.total_xp
    level = calculate_level(total_xp)
    completed = len(st.session_state.completed_missions)
    total_missions = len(get_all_missions())

    col1, col2, col3 = st.columns(3)

    col1.metric("⭐ Your XP", total_xp)
    col2.metric("🏆 Your Level", level)
    col3.metric("🎯 Missions Completed", f"{completed}/{total_missions}")

    st.divider()

    # Learning categories
    st.header("🗺️ Explore Your Learning World")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🔀 Conditionals")
        st.write("Teach your robot to make decisions using if-else statements.")

    with col2:
        st.markdown("### 🔁 Loops")
        st.write("Automate repetitive tasks using Python loops.")

    with col3:
        st.markdown("### 🐞 Debugging")
        st.write("Find mistakes and repair broken programs.")

    st.divider()

    # Mission overview
    st.header("🚀 Start Your Adventure")

    missions = get_all_missions()

    for mission in missions:
        completed_status = (
            "✅ Completed"
            if mission.id in st.session_state.completed_missions
            else "🔒 Available"
        )

        with st.container(border=True):
            st.markdown(f"### {mission.title}")
            st.write(mission.description)
            st.caption(
                f"{mission.category} | {mission.difficulty} | "
                f"{mission.xp} XP | {completed_status}"
            )

    st.divider()

    st.info(
        "💡 Tip: Complete missions to earn XP and track your "
        "learning progress on your Dashboard."
    )

import streamlit as st

from game.game_engine import get_all_missions
from game.rewards import calculate_level
from utils.session import initialize_session


def show_home():
    initialize_session()

    st.title("🤖 Welcome to CodeQuest!")
    st.subheader("Your Python adventure starts here.")

    st.write(
        "Learn Python programming through interactive robot missions. "
        "Solve challenges, fix bugs, earn XP, and become a Python master!"
    )

    st.divider()

    # Player overview
    total_xp = st.session_state.total_xp
    level = calculate_level(total_xp)
    completed = len(st.session_state.completed_missions)
    total_missions = len(get_all_missions())

    col1, col2, col3 = st.columns(3)

    col1.metric("⭐ Your XP", total_xp)
    col2.metric("🏆 Your Level", level)
    col3.metric("🎯 Missions Completed", f"{completed}/{total_missions}")

    st.divider()

    # Learning categories
    st.header("🗺️ Explore Your Learning World")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🔀 Conditionals")
        st.write("Teach your robot to make decisions using if-else statements.")

    with col2:
        st.markdown("### 🔁 Loops")
        st.write("Automate repetitive tasks using Python loops.")

    with col3:
        st.markdown("### 🐞 Debugging")
        st.write("Find mistakes and repair broken programs.")

    st.divider()

    # Mission overview
    st.header("🚀 Start Your Adventure")

    missions = get_all_missions()

    for mission in missions:
        completed_status = (
            "✅ Completed"
            if mission.id in st.session_state.completed_missions
            else "🔒 Available"
        )

        with st.container(border=True):
            st.markdown(f"### {mission.title}")
            st.write(mission.description)
            st.caption(
                f"{mission.category} | {mission.difficulty} | "
                f"{mission.xp} XP | {completed_status}"
            )

    st.divider()

    st.info(
        "💡 Tip: Complete missions to earn XP and track your "
        "learning progress on your Dashboard."
    )

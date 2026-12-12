
import streamlit as st
import plotly.express as px

from game.game_engine import get_all_missions
from game.rewards import calculate_level, calculate_level_progress
from utils.session import initialize_session


def show_dashboard():
    initialize_session()

    st.title("📊 Player Dashboard")
    st.write("Track your Python learning adventure.")

    total_xp = st.session_state.total_xp
    completed = st.session_state.completed_missions
    missions = get_all_missions()

    total_missions = len(missions)
    completed_count = len(completed)
    remaining = total_missions - completed_count

    level = calculate_level(total_xp)
    level_progress = calculate_level_progress(total_xp)

    # Player statistics
    st.subheader("🏆 Your Statistics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("⭐ Total XP", total_xp)
    col2.metric("🏅 Level", level)
    col3.metric("✅ Completed", completed_count)
    col4.metric("📚 Remaining", remaining)

    st.divider()

    # Level progress
    st.subheader("🎯 Level Progress")

    st.progress(level_progress / 100)

    st.write(
        f"**{level_progress}/100 XP** towards Level {level + 1}"
    )

    st.divider()

    # Mission completion chart
    st.subheader("🗺️ Mission Progress")

    progress_data = {
        "Status": ["Completed", "Remaining"],
        "Missions": [completed_count, remaining],
    }

    fig = px.pie(
        progress_data,
        names="Status",
        values="Missions",
        title="Your Mission Completion",
        hole=0.55,
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Mission status
    st.subheader("📋 Mission Status")

    for mission in missions:
        is_completed = mission.id in completed

        if is_completed:
            st.success(
                f"✅ {mission.title} — Completed ({mission.xp} XP)"
            )
        else:
            st.info(
                f"🔒 {mission.title} — Not completed"
            )

    st.divider()

    # Recent activity
    st.subheader("🕒 Recent Activity")

    activity = st.session_state.recent_activity

    if activity:
        for item in reversed(activity[-5:]):
            st.write(
                f"🎉 Completed **{item['mission_title']}** "
                f"and earned **{item['xp_earned']} XP**"
            )
    else:
        st.write("No completed missions yet. Start playing to see your activity!")

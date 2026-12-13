
import streamlit as st

from game.game_engine import get_all_missions
from game.rewards import calculate_level
from utils.session import initialize_session, load_student_progress


# --------------------------------------------------
# NAVIGATION CALLBACKS
# --------------------------------------------------

def go_to_world_map():
    st.session_state["navigation"] = "World Map"


def open_home_mission(mission_id):
    st.session_state["selected_mission"] = mission_id
    st.session_state["navigation"] = "Gameplay"


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

def show_home():
    initialize_session()
    load_student_progress()

    missions = get_all_missions()

    total_xp = st.session_state.total_xp
    level = calculate_level(total_xp)
    completed = st.session_state.completed_missions

    total_missions = len(missions)
    completed_count = len(completed)
    progress = completed_count / total_missions if total_missions else 0

    # Hero section
    st.markdown(
        """
        <div class="cq-hero">
            <div class="cq-hero-content">
                <div class="cq-eyebrow">YOUR PYTHON ADVENTURE</div>
                <h1>Welcome to CodeQuest!</h1>
                <p>
                    Learn Python, complete missions, earn XP,
                    and help your robot explore a world of code.
                </p>
            </div>
            <div class="cq-robot">🤖</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")

    # Main navigation button
    st.button(
        "🚀 Continue Your Adventure",
        type="primary",
        use_container_width=True,
        on_click=go_to_world_map,
    )

    st.write("")

    # Player overview
    st.markdown("### Your Player Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("⭐ Level", level)
    col2.metric("⚡ Total XP", total_xp)
    col3.metric("🏆 Completed", completed_count)
    col4.metric("🗺️ Total Missions", total_missions)

    st.write("")

    # Adventure progress
    st.markdown(
        f"""
        <div class="cq-panel">
            <div class="cq-panel-heading">
                <span>🗺️ Adventure Progress</span>
                <strong>{completed_count}/{total_missions} Missions</strong>
            </div>
            <div class="cq-progress-track">
                <div class="cq-progress-fill"
                     style="width: {progress * 100:.1f}%;">
                </div>
            </div>
            <p class="cq-muted">
                {progress * 100:.0f}% of your Python adventure completed.
                Keep going!
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")

    # Learning topics
    st.markdown("### 🧠 Explore Your Learning Topics")
    st.caption("Build your Python skills one concept at a time.")

    topics = [
        {
            "icon": "🔢",
            "name": "Basic Operations",
            "description": "Variables, calculations and expressions.",
        },
        {
            "icon": "🔀",
            "name": "Conditionals",
            "description": "Teach your robot to make decisions.",
        },
        {
            "icon": "🔁",
            "name": "Loops",
            "description": "Automate repetitive tasks with loops.",
        },
        {
            "icon": "🎯",
            "name": "Loops & Conditionals",
            "description": "Combine decisions and repetition.",
        },
        {
            "icon": "🧩",
            "name": "Recursion",
            "description": "Solve problems using recursive functions.",
        },
    ]

    topic_columns = st.columns(3)

    for index, topic in enumerate(topics):
        with topic_columns[index % 3]:
            st.markdown(
                f"""
                <div class="cq-topic-card">
                    <div class="cq-topic-icon">{topic["icon"]}</div>
                    <h4>{topic["name"]}</h4>
                    <p>{topic["description"]}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.write("")

    # Next missions
    st.markdown("### 🚀 Your Next Missions")

    next_missions = [
        mission
        for mission in missions
        if mission.id not in completed
    ][:3]

    if next_missions:
        for mission in next_missions:
            with st.container(border=True):
                col1, col2 = st.columns([4, 1])

                with col1:
                    st.markdown(
                        f"**Mission {mission.id}: {mission.title}**"
                    )
                    st.caption(
                        f"{mission.category} · "
                        f"{mission.difficulty} · "
                        f"{mission.xp} XP"
                    )

                with col2:
                    st.write("")
                    st.button(
                        "View",
                        key=f"home_mission_{mission.id}",
                        on_click=open_home_mission,
                        args=(mission.id,),
                    )

    else:
        st.success(
            "Amazing! You've completed every available mission!"
        )

    st.write("")

    # Learning tip
    st.info(
        "💡 Learning tip: Try solving challenges independently first. "
        "Use hints and your AI Learning Assistant whenever you need guidance."
    )

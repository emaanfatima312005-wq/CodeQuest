
import streamlit as st

from game.game_engine import get_all_missions
from utils.session import initialize_session
from game.rewards import calculate_level


# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------

def open_mission(mission_id, mission_label):
    st.session_state["selected_mission"] = mission_id
    st.session_state["gameplay_mission_selector"] = mission_label
    st.session_state["navigation"] = "Gameplay"


# --------------------------------------------------
# TOPIC INFORMATION
# --------------------------------------------------

TOPIC_INFO = {
    "basic_operations": {
        "name": "Basic Operations",
        "icon": "🔢",
        "description": "Learn variables, calculations and expressions.",
        "color": "#22D3EE",
    },
    "conditionals": {
        "name": "Conditionals",
        "icon": "🔀",
        "description": "Teach your robot to make decisions.",
        "color": "#A78BFA",
    },
    "loops": {
        "name": "Loops",
        "icon": "🔁",
        "description": "Automate repetitive tasks using loops.",
        "color": "#FBBF24",
    },
    "loops_and_conditionals": {
        "name": "Loops & Conditionals",
        "icon": "🎯",
        "description": "Combine decisions and repetition.",
        "color": "#F472B6",
    },
    "recursion": {
        "name": "Recursion",
        "icon": "🧩",
        "description": "Solve problems using recursive functions.",
        "color": "#34D399",
    },
}


# --------------------------------------------------
# WORLD MAP PAGE
# --------------------------------------------------

def show_world_map():

    initialize_session()

    missions = get_all_missions()
    completed = st.session_state.completed_missions

    total_missions = len(missions)
    completed_count = len(completed)

    progress = (
        completed_count / total_missions
        if total_missions
        else 0
    )

    total_xp = st.session_state.total_xp
    level = calculate_level(total_xp)

    # --------------------------------------------------
    # HERO
    # --------------------------------------------------

    st.markdown(
        """
        <div class="cq-map-hero">
            <div>
                <div class="cq-map-eyebrow">
                    YOUR LEARNING JOURNEY
                </div>
                <h1>🗺️ Explore the CodeQuest World</h1>
                <p>
                    Every mission takes you one step closer
                    to becoming a Python master.
                </p>
            </div>
            <div class="cq-map-robot">🤖</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")

    # --------------------------------------------------
    # PLAYER STATISTICS
    # --------------------------------------------------

    col1, col2, col3 = st.columns(3)

    col1.metric("⭐ Player Level", level)
    col2.metric("⚡ Total XP", total_xp)
    col3.metric(
        "🏆 Missions Completed",
        f"{completed_count}/{total_missions}",
    )

    st.write("")

    # --------------------------------------------------
    # OVERALL PROGRESS
    # --------------------------------------------------

    st.markdown(
        f"""
        <div class="cq-map-progress">
            <div class="cq-map-progress-heading">
                <span>🚀 Your Adventure Progress</span>
                <strong>{progress * 100:.0f}%</strong>
            </div>
            <div class="cq-map-progress-track">
                <div class="cq-map-progress-fill"
                     style="width: {progress * 100:.1f}%;">
                </div>
            </div>
            <p>
                {completed_count} out of {total_missions}
                missions completed.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    st.divider()

    # --------------------------------------------------
    # LEARNING ZONES
    # --------------------------------------------------

    st.markdown("## 🌍 Your Learning World")

    st.caption(
        "Explore each zone, complete its missions, "
        "and unlock the next steps in your journey."
    )

    topic_order = [
        "basic_operations",
        "conditionals",
        "loops",
        "loops_and_conditionals",
        "recursion",
    ]

    previous_mission_completed = True

    for topic in topic_order:

        topic_missions = [
            mission
            for mission in missions
            if mission.topic == topic
        ]

        if not topic_missions:
            continue

        info = TOPIC_INFO[topic]

        topic_completed = sum(
            mission.id in completed
            for mission in topic_missions
        )

        topic_total = len(topic_missions)

        zone_progress = (
            topic_completed / topic_total
            if topic_total
            else 0
        )

        # Zone heading
        st.markdown(
            f"""
            <div class="cq-zone-heading"
                 style="border-left: 5px solid {info['color']};">
                <div class="cq-zone-icon">
                    {info['icon']}
                </div>
                <div class="cq-zone-information">
                    <h3>{info['name']}</h3>
                    <p>{info['description']}</p>
                </div>
                <div class="cq-zone-count">
                    {topic_completed}/{topic_total}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Mission cards
        for mission in topic_missions:

            is_completed = mission.id in completed

            is_unlocked = (
                is_completed or previous_mission_completed
            )

            if is_completed:
                status = "✅ COMPLETED"
                status_class = "completed"

            elif is_unlocked:
                status = "🔓 AVAILABLE"
                status_class = "unlocked"

            else:
                status = "🔒 LOCKED"
                status_class = "locked"

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:

                    st.markdown(
                        f"**Mission {mission.id}: "
                        f"{mission.title}**"
                    )

                    st.write(mission.description)

                    st.caption(
                        f"📚 {mission.category}  ·  "
                        f"⭐ {mission.difficulty}  ·  "
                        f"⚡ {mission.xp} XP"
                    )

                with col2:

                    st.markdown(
                        f"""
                        <div class="cq-mission-status {status_class}">
                            {status}
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    mission_label = (
                        f"Mission {mission.id}: {mission.title}"
                    )

                    if is_unlocked:

                        button_label = (
                            "✓ Completed"
                            if is_completed
                            else "▶ Play Mission"
                        )

                        st.button(
                            button_label,
                            key=f"world_mission_{mission.id}",
                            use_container_width=True,
                            on_click=open_mission,
                            args=(
                                mission.id,
                                mission_label,
                            ),
                        )

                    else:

                        st.button(
                            "🔒 Locked",
                            key=f"world_locked_{mission.id}",
                            disabled=True,
                            use_container_width=True,
                        )

            # Only unlock the next mission after
            # completing the current mission.
            if not is_completed:
                previous_mission_completed = False

        st.write("")

    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------

    st.divider()

    if completed_count == total_missions:
        st.success(
            "🏆 Incredible! You have conquered the entire "
            "CodeQuest world!"
        )
    else:
        st.info(
            "💡 Complete missions in order to unlock new "
            "challenges. Every completed mission earns you XP!"
        )

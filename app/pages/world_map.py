
import streamlit as st

from game.game_engine import get_all_missions
from utils.session import initialize_session


def open_mission(mission_id, mission_label):
    """Navigate to Gameplay and select the chosen mission."""

    st.session_state["selected_mission"] = mission_id
    st.session_state["navigation"] = "Gameplay"
    st.session_state["gameplay_mission_selector"] = mission_label


def show_world_map():
    initialize_session()

    st.title("🗺️ CodeQuest World Map")
    st.write(
        "Explore your learning world and complete missions to progress."
    )

    missions = get_all_missions()
    completed = st.session_state.completed_missions

    st.caption(
        f"Completed missions: {len(completed)} / {len(missions)}"
    )

    st.divider()

    for index, mission in enumerate(missions):

        is_completed = mission.id in completed

        # Unlock the next mission after completing the previous one.
        is_unlocked = (
            index == 0
            or missions[index - 1].id in completed
        )

        if is_completed:
            status = "✅ Completed"
        elif is_unlocked:
            status = "🔓 Unlocked"
        else:
            status = "🔒 Locked"

        with st.container(border=True):

            col1, col2 = st.columns([3, 1])

            with col1:
                st.subheader(
                    f"📍 Mission {mission.id}: {mission.title}"
                )

                st.write(mission.description)

                st.caption(
                    f"{mission.category} | {mission.difficulty} | "
                    f"Reward: {mission.xp} XP"
                )

            with col2:
                st.markdown(f"### {status}")

                if is_unlocked:
                    mission_label = (
                        f"Mission {mission.id}: {mission.title}"
                    )

                    st.button(
                        "Play Mission",
                        key=f"world_mission_{mission.id}",
                        on_click=open_mission,
                        args=(mission.id, mission_label),
                    )

    st.divider()

    st.info(
        "💡 Complete missions in order to unlock new locations "
        "on your learning journey."
    )

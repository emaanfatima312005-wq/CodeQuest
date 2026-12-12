
import streamlit as st


def initialize_session():
    """Initialize application session data."""

    defaults = {
        "player_name": "Player",
        "total_xp": 0,
        "completed_missions": [],
        "attempts": {},
        "hints_used": {},
        "current_mission": 1,
        "recent_activity": [],
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def load_student_progress():
    """Load persistent progress for the currently logged-in student."""

    student = st.session_state.get("current_student")

    if not student:
        return

    from utils.database import get_student_progress

    progress = get_student_progress(student["id"])

    st.session_state["player_name"] = student["full_name"]
    st.session_state["total_xp"] = progress["total_xp"]
    st.session_state["completed_missions"] = progress["completed_missions"]
    st.session_state["attempts"] = progress["attempts"]
    st.session_state["hints_used"] = progress["hints_used"]


def get_player_progress():
    """Return the current student's progress."""

    return {
        "player_name": st.session_state.player_name,
        "total_xp": st.session_state.total_xp,
        "completed_missions": st.session_state.completed_missions,
        "missions_completed": len(st.session_state.completed_missions),
    }


def record_attempt(mission_id):
    """Increase the attempt count for a mission in the session."""

    attempts = st.session_state.attempts.copy()
    attempts[mission_id] = attempts.get(mission_id, 0) + 1
    st.session_state.attempts = attempts


def record_hint(mission_id):
    """Save hint usage for the logged-in student."""

    student = st.session_state.get("current_student")

    if not student:
        return

    from utils.database import record_student_hint

    record_student_hint(student["id"], mission_id)
    load_student_progress()


def complete_mission(mission):
    """Complete a mission and award XP only once per student."""

    student = st.session_state.get("current_student")

    if not student:
        return False

    from utils.database import complete_student_mission

    newly_completed = complete_student_mission(
        student["id"],
        mission.id,
        mission.xp,
    )

    if not newly_completed:
        load_student_progress()
        return False

    load_student_progress()

    st.session_state.recent_activity.append({
        "mission_id": mission.id,
        "mission_title": mission.title,
        "xp_earned": mission.xp,
    })

    return True

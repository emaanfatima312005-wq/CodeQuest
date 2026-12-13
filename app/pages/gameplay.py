
import streamlit as st

from game.game_engine import (
    get_all_missions,
    get_mission_by_id,
)
from game.code_validator import validate_code
from utils.session import (
    initialize_session,
    load_student_progress,
    record_hint,
    complete_mission,
)
from utils.database import (
    record_attempt as save_attempt,
    get_attempt_history,
)
from game.rewards import calculate_level
from src.adaptive_engine import evaluate_mission


# --------------------------------------------------
# NAVIGATION CALLBACK
# --------------------------------------------------

def go_to_next_mission(next_mission_id, next_mission_label):
    """
    Select the next mission before Streamlit
    recreates the mission selection widget.
    """
    st.session_state["selected_mission"] = next_mission_id
    st.session_state["gameplay_mission_selector"] = (
        next_mission_label
    )


# --------------------------------------------------
# GAMEPLAY PAGE
# --------------------------------------------------

def show_gameplay():

    initialize_session()

    student = st.session_state.get("current_student")

    if not student:
        st.error("Please log in to access your missions.")
        return

    student_id = student["id"]

    # Always load the latest progress from the database.
    load_student_progress()

    st.title("⚔️ CodeQuest Missions")

    st.write(
        f"Welcome, {student['full_name']}! "
        "Complete Python challenges to help your robot explore the world."
    )

    missions = get_all_missions()
    completed = st.session_state.completed_missions

    # Show only unlocked missions.
    available_missions = [
        mission
        for index, mission in enumerate(missions)
        if index == 0 or missions[index - 1].id in completed
    ]

    st.subheader("Choose Your Mission")

    mission_options = {
        f"Mission {mission.id}: {mission.title}": mission.id
        for mission in available_missions
    }

    selected_mission_id = st.session_state.get(
        "selected_mission", 1
    )

    option_labels = list(mission_options.keys())

    default_index = next(
        (
            index
            for index, label in enumerate(option_labels)
            if mission_options[label] == selected_mission_id
        ),
        0,
    )

    selected_label = st.selectbox(
        "Available missions",
        option_labels,
        index=default_index,
        key="gameplay_mission_selector",
    )

    mission_id = mission_options[selected_label]
    mission = get_mission_by_id(mission_id)

    st.session_state.current_mission = mission_id
    st.session_state.selected_mission = mission_id

    # --------------------------------------------------
    # AI LEARNING ASSISTANT
    # --------------------------------------------------

    st.divider()
    st.subheader("🤖 Your AI Learning Assistant")

    try:
        adaptive_result = evaluate_mission(
            student_id,
            mission,
        )

        probability = adaptive_result["success_probability"]
        strategy = adaptive_result["strategy"]

        st.metric(
            "Predicted Success Probability",
            f"{probability:.2%}",
        )

        if strategy == "REVIEW":
            st.warning(adaptive_result["message"])

        elif strategy == "GUIDED_PRACTICE":
            st.info(adaptive_result["message"])

        else:
            st.success(adaptive_result["message"])

    except Exception as error:
        st.warning(
            f"AI recommendation is temporarily unavailable: {error}"
        )

    # --------------------------------------------------
    # STUDENT STATISTICS
    # --------------------------------------------------

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "⭐ Total XP",
            st.session_state.total_xp,
        )

    with col2:
        st.metric(
            "🏆 Level",
            calculate_level(st.session_state.total_xp),
        )

    with col3:
        st.metric(
            "✅ Completed",
            len(st.session_state.completed_missions),
        )

    st.divider()

    # --------------------------------------------------
    # MISSION INFORMATION
    # --------------------------------------------------

    st.subheader(f"🤖 {mission.title}")

    st.write(mission.description)
    st.info(mission.instructions)

    st.caption(
        f"Category: {mission.category} | "
        f"Difficulty: {mission.difficulty} | "
        f"Reward: {mission.xp} XP"
    )

    # --------------------------------------------------
    # CODE EDITOR
    # --------------------------------------------------

    st.subheader("💻 Your Python Code")

    code = st.text_area(
        "Write your solution below:",
        value=mission.starter_code,
        height=250,
        key=f"mission_code_{mission.id}",
    )

    # --------------------------------------------------
    # HINT BUTTON
    # --------------------------------------------------

    if st.button(
        "💡 Show Hint",
        key=f"hint_{mission.id}",
    ):
        record_hint(mission.id)
        st.warning(f"Hint: {mission.hint}")

    # --------------------------------------------------
    # SUBMIT SOLUTION
    # --------------------------------------------------

    if st.button(
        "🚀 Submit Solution",
        type="primary",
        key=f"submit_{mission.id}",
    ):

        result = validate_code(mission.id, code)

        # Get previous attempts.
        student_attempts = get_attempt_history(student_id)

        previous_attempts = [
            attempt
            for attempt in student_attempts
            if attempt["mission_id"] == mission.id
        ]

        attempt_number = len(previous_attempts) + 1

        hints_used = st.session_state.hints_used.get(
            mission.id, 0
        )

        # Save attempt to database.
        save_attempt(
            student_id=student_id,
            mission_id=mission.id,
            attempt_number=attempt_number,
            success=result["success"],
            hints_used=hints_used,
            mission_difficulty=mission.difficulty,
        )

        if result["success"]:

            first_completion = complete_mission(mission)

            st.success(result["message"])

            if first_completion:
                st.balloons()

                st.success(
                    f"🎉 Mission completed! "
                    f"You earned {mission.xp} XP!"
                )

            else:
                st.info(
                    "You have already earned XP for this mission."
                )

            st.write("### 📘 What You Learned")
            st.write(mission.explanation)

        else:
            st.error(result["message"])

    # --------------------------------------------------
    # COMPLETION STATUS AND NEXT MISSION
    # --------------------------------------------------

    if mission.id in st.session_state.completed_missions:

        st.success("✅ This mission is already completed!")

        mission_index = next(
            (
                index
                for index, item in enumerate(missions)
                if item.id == mission.id
            ),
            -1,
        )

        if mission_index != -1:

            if mission_index < len(missions) - 1:

                next_mission = missions[mission_index + 1]

                st.success(
                    f"🎉 Ready for your next challenge: "
                    f"{next_mission.title}"
                )

                next_mission_label = (
                    f"Mission {next_mission.id}: "
                    f"{next_mission.title}"
                )

                st.button(
                    "➡️ Next Mission",
                    type="primary",
                    use_container_width=True,
                    key=f"next_mission_{mission.id}",
                    on_click=go_to_next_mission,
                    args=(
                        next_mission.id,
                        next_mission_label,
                    ),
                )

            else:
                st.balloons()

                st.success(
                    "🏆 Congratulations! You have completed "
                    "all 15 CodeQuest missions!"
                )

    st.divider()

    # --------------------------------------------------
    # PERSISTENT ATTEMPT INFORMATION
    # --------------------------------------------------

    student_attempts = get_attempt_history(student_id)

    mission_attempts = [
        attempt
        for attempt in student_attempts
        if attempt["mission_id"] == mission.id
    ]

    attempts_count = len(mission_attempts)

    hints = st.session_state.hints_used.get(
        mission.id, 0
    )

    col1, col2 = st.columns(2)

    col1.metric("📝 Attempts", attempts_count)
    col2.metric("💡 Hints Used", hints)

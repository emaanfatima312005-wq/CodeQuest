
import streamlit as st
from utils.session import initialize_session


def go_to_world_map():
    st.session_state["navigation"] = "World Map"


def show_results():
    initialize_session()

    st.title("🏆 Assessment Results")
    st.write("Here is a summary of your Python knowledge assessment.")

    if not st.session_state.get("assessment_completed", False):
        st.warning("You haven't completed the assessment yet.")
        return

    score = st.session_state.get("assessment_score", 0)
    level = st.session_state.get("assessment_level", "Beginner")
    answers = st.session_state.get("assessment_answers_saved", {})

    total_questions = 8
    percentage = (score / total_questions) * 100

    st.success("Assessment completed successfully!")

    col1, col2, col3 = st.columns(3)

    col1.metric("Your Score", f"{score}/{total_questions}")
    col2.metric("Percentage", f"{percentage:.1f}%")
    col3.metric("Skill Level", level)

    st.progress(percentage / 100)

    st.divider()

    st.subheader("📊 Performance by Topic")

    topics = ["Python Basics", "Conditionals", "Loops", "Debugging"]

    for topic in topics:
        topic_questions = [
            (index, question)
            for index, question in enumerate(
                __import__(
                    "app.pages.assessment",
                    fromlist=["QUESTIONS"]
                ).QUESTIONS
            )
            if question["topic"] == topic
        ]

        correct = sum(
            1
            for index, question in topic_questions
            if answers.get(str(index)) == question["answer"]
        )

        total = len(topic_questions)

        st.write(f"**{topic}: {correct}/{total} correct**")
        st.progress(correct / total if total else 0)

    st.divider()

    st.subheader("🎯 Your Learning Path")

    if level == "Beginner":
        st.info("Start with the basics and practice simple Python decisions.")
    elif level == "Intermediate":
        st.info("You have a good foundation. Practice conditionals and loops.")
    else:
        st.info("Great work! You're ready for more challenging Python missions.")

    st.button(
        "🗺️ Explore the World Map",
        type="primary",
        use_container_width=True,
        on_click=go_to_world_map,
    )

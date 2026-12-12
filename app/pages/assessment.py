
import streamlit as st
from utils.session import initialize_session


QUESTIONS = [
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/* */", "<!-- -->"],
        "answer": "#",
        "topic": "Python Basics",
    },
    {
        "question": "What will print(5 + 3) display?",
        "options": ["53", "8", "5 + 3", "Error"],
        "answer": "8",
        "topic": "Python Basics",
    },
    {
        "question": "Which keyword is used to make a decision in Python?",
        "options": ["for", "while", "if", "def"],
        "answer": "if",
        "topic": "Conditionals",
    },
    {
        "question": "What will this code print?\n\nx = 10\nif x > 5:\n    print('Yes')",
        "options": ["No", "Yes", "10", "Error"],
        "answer": "Yes",
        "topic": "Conditionals",
    },
    {
        "question": "Which loop is commonly used to iterate over a sequence?",
        "options": ["if", "for", "def", "return"],
        "answer": "for",
        "topic": "Loops",
    },
    {
        "question": "What does range(1, 4) generate?",
        "options": [
            "1, 2, 3, 4",
            "0, 1, 2, 3",
            "1, 2, 3",
            "2, 3, 4",
        ],
        "answer": "1, 2, 3",
        "topic": "Loops",
    },
    {
        "question": "What is debugging?",
        "options": [
            "Writing comments",
            "Finding and fixing errors",
            "Deleting a program",
            "Installing Python",
        ],
        "answer": "Finding and fixing errors",
        "topic": "Debugging",
    },
    {
        "question": "Which of these is a syntax error?",
        "options": [
            "print('Hello')",
            "x = 10",
            "if x > 5 print(x)",
            "for i in range(3):",
        ],
        "answer": "if x > 5 print(x)",
        "topic": "Debugging",
    },
]


def calculate_skill_level(score):
    if score <= 2:
        return "Beginner"
    elif score <= 5:
        return "Intermediate"
    return "Advanced"


def process_assessment():
    """Process answers before the app creates its navigation widget."""

    answers = {
        str(index): st.session_state.get(
            f"assessment_question_{index}"
        )
        for index in range(len(QUESTIONS))
    }

    if any(answer is None for answer in answers.values()):
        st.session_state["assessment_error"] = (
            "Please answer all questions before submitting."
        )
        return

    score = sum(
        1
        for index, question in enumerate(QUESTIONS)
        if answers[str(index)] == question["answer"]
    )

    st.session_state["assessment_score"] = score
    st.session_state["assessment_level"] = calculate_skill_level(score)
    st.session_state["assessment_completed"] = True
    st.session_state["assessment_answers_saved"] = answers
    st.session_state.pop("assessment_error", None)

    # This callback runs before the navigation widget is created.
    st.session_state["navigation"] = "Assessment Results"


def show_assessment():
    initialize_session()

    st.title("🧠 Python Knowledge Assessment")

    st.write(
        "Answer these questions to help us understand your current "
        "Python knowledge. Don't worry about mistakes — this is "
        "just your starting point!"
    )

    st.caption(f"Player: {st.session_state.player_name}")

    if st.session_state.get("assessment_completed", False):
        st.success("Your assessment has been completed!")
        st.info("Visit Assessment Results to see your score.")
        return

    with st.form("assessment_form"):

        for index, question in enumerate(QUESTIONS):

            st.subheader(
                f"Question {index + 1} of {len(QUESTIONS)}"
            )

            st.write(question["question"])

            st.radio(
                "Select your answer:",
                question["options"],
                key=f"assessment_question_{index}",
                index=None,
            )

            st.divider()

        st.form_submit_button(
            "Submit Assessment",
            type="primary",
            use_container_width=True,
            on_click=process_assessment,
        )

    if st.session_state.get("assessment_error"):
        st.error(st.session_state["assessment_error"])

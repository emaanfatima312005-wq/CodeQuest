
import streamlit as st

from utils.session import initialize_session
from utils.database import initialize_database


from pathlib import Path

def load_custom_css():
    css_path = Path(__file__).parent / "assets" / "styles" / "main.css"

    if css_path.exists():
        with open(css_path, encoding="utf-8") as css_file:
            st.markdown(
                f"<style>{css_file.read()}</style>",
                unsafe_allow_html=True,
            )
# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CodeQuest | Learn Python",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --------------------------------------------------
# INITIALIZE APPLICATION
# --------------------------------------------------

initialize_session()
initialize_database()
load_custom_css()

# Only show the student portal to logged-in students.
if not st.session_state.get("authenticated", False):

    from app.pages import auth

    auth.show_auth()
    st.stop()


# --------------------------------------------------
# GET LOGGED-IN STUDENT
# --------------------------------------------------

student = st.session_state.get("current_student")

if not student:
    st.session_state["authenticated"] = False
    st.rerun()

from utils.session import load_student_progress


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

def logout():
    """Log out the current student."""

    st.session_state["authenticated"] = False
    st.session_state.pop("current_student", None)
    st.session_state["navigation"] = "Home"


st.sidebar.title("🤖 CodeQuest")
st.sidebar.caption("Your Python learning adventure")

st.sidebar.divider()

st.sidebar.markdown(
    f"### 👋 {student['full_name']}"
)

st.sidebar.caption(
    f"@{student['username']}"
)

st.sidebar.divider()


# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------

pages = [
    "Home",
    "World Map",
    "Gameplay",
    "Dashboard",
    "Assessment",
    "Assessment Results",
]

# Prevent an old navigation value from selecting a
# page that is no longer available.
if st.session_state.get("navigation") not in pages:
    st.session_state["navigation"] = "Home"


page = st.sidebar.radio(
    "Navigation",
    pages,
    key="navigation",
)


st.sidebar.divider()

st.sidebar.button(
    "🚪 Logout",
    use_container_width=True,
    on_click=logout,
)


# --------------------------------------------------
# PAGE ROUTING
# --------------------------------------------------

if page == "Home":

    from app.pages import home
    home.show_home()


elif page == "World Map":

    from app.pages import world_map
    world_map.show_world_map()


elif page == "Gameplay":

    from app.pages import gameplay
    gameplay.show_gameplay()


elif page == "Assessment":

    from app.pages import assessment
    assessment.show_assessment()


elif page == "Assessment Results":

    from app.pages import results
    results.show_results()


elif page == "Dashboard":

    from app.pages import dashboard
    dashboard.show_dashboard()

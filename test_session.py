import streamlit as st

from game.game_engine import get_mission_by_id
from utils.session import initialize_session, complete_mission

initialize_session()

mission = get_mission_by_id(1)

first_attempt = complete_mission(mission)
second_attempt = complete_mission(mission)

print("First completion:", first_attempt)
print("Second completion:", second_attempt)
print("Total XP:", st.session_state.total_xp)
print("Completed missions:", st.session_state.completed_missions)
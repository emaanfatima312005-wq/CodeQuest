def calculate_xp_reward(mission):
    """Return the XP reward for a mission."""
    return mission.xp


def calculate_level(total_xp):
    """Calculate the player's level from total XP."""
    return (total_xp // 100) + 1


def calculate_level_progress(total_xp):
    """Return XP earned toward the next level."""
    return total_xp % 100


def award_mission_xp(total_xp, mission):
    """Add mission XP to the player's total."""
    return total_xp + calculate_xp_reward(mission)
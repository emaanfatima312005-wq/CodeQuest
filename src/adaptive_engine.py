
"""CodeQuest adaptive learning engine."""

from src.student_profiler import build_student_features
from src.performance_predictor import predict_challenge_success


def evaluate_mission(student_id, mission):
    """
    Predict a student's probability of success
    and recommend an appropriate learning strategy.
    """

    # Build the student's 22 model features.
    features = build_student_features(student_id, mission)

    # Get the AI prediction.
    prediction = predict_challenge_success(features)

    probability = prediction["success_probability"]

    # Select a learning strategy.
    if probability < 0.40:
        strategy = "REVIEW"
        message = (
            "This challenge may be difficult right now. "
            "Review the concept and try using a hint."
        )

    elif probability < 0.70:
        strategy = "GUIDED_PRACTICE"
        message = (
            "You're getting there! Try this challenge "
            "with some guidance if needed."
        )

    else:
        strategy = "CHALLENGE"
        message = (
            "You're ready to give this challenge a try! "
            "See if you can solve it independently."
        )

    return {
        "mission_id": mission.id,
        "mission_title": mission.title,
        "success_probability": probability,
        "prediction": prediction["label"],
        "cluster_id": prediction["cluster_id"],
        "strategy": strategy,
        "message": message,
    }


def get_adaptive_recommendations(student_id, missions):
    """Evaluate multiple missions and recommend a suitable one."""

    results = [
        evaluate_mission(student_id, mission)
        for mission in missions
    ]

    # Recommend the mission with the highest predicted
    # success probability as the starting point.
    recommended = max(
        results,
        key=lambda result: result["success_probability"]
    )

    return {
        "evaluations": results,
        "recommended_mission": recommended,
    }

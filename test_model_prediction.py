
from game.game_engine import get_all_missions
from src.student_profiler import build_student_features
from src.performance_predictor import predict_challenge_success

test_student_id = -999

print("TESTING CODEQUEST AI PREDICTION PIPELINE")
print("=" * 50)

for mission in get_all_missions():

    features = build_student_features(test_student_id, mission)

    result = predict_challenge_success(features)

    print(f"\nMission: {mission.title}")
    print("Topic:", features["topic"])
    print("K-Means Cluster:", result["cluster_id"])
    print("Prediction:", result["label"])
    print(
        "Success Probability:",
        f"{result['success_probability'] * 100:.2f}%"
    )

print("\nAI prediction pipeline tested successfully!")

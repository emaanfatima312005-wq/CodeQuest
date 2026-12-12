
from game.game_engine import get_all_missions
from src.adaptive_engine import get_adaptive_recommendations

test_student_id = -999

print("TESTING CODEQUEST ADAPTIVE ENGINE")
print("=" * 50)

missions = get_all_missions()

result = get_adaptive_recommendations(
    test_student_id,
    missions
)

for evaluation in result["evaluations"]:
    print("\nMission:", evaluation["mission_title"])
    print("Probability:", f'{evaluation["success_probability"]:.2%}')
    print("Strategy:", evaluation["strategy"])
    print("Recommendation:", evaluation["message"])

print("\nRECOMMENDED MISSION:")
print(result["recommended_mission"]["mission_title"])

print("\nAdaptive engine test completed!")

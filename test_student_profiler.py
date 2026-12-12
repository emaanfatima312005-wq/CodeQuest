
from game.game_engine import get_all_missions
from src.student_profiler import build_student_features

# Use a temporary test student ID.
# No existing student records are modified.
test_student_id = -999

print("TESTING CODEQUEST STUDENT PROFILER")
print("=" * 45)

for mission in get_all_missions():
    features = build_student_features(
        test_student_id,
        mission
    )

    print(f"\nMission: {mission.title}")
    print("Topic:", features["topic"])
    print("Total features:", len(features))
    print("Has history:", features["has_history"])
    print("Reference AST nodes:", features["reference_ast_nodes"])

    assert len(features) == 22

print("\nAll three missions generated 22 features successfully!")

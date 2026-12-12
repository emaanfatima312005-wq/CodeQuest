
"""Build model-compatible student features from CodeQuest gameplay history."""

import ast
import textwrap

from utils.database import get_attempt_history


# Reference solutions are used to calculate challenge complexity.
# These are separate from the code students submit.
REFERENCE_SOLUTIONS = {
    1: '''temperature = 35

if temperature > 30:
    print("Hot")
else:
    print("Cool")
''',
    2: '''for number in range(1, 6):
    print(number)
''',
    3: '''for number in range(1, 4):
    print(number * 10)
''',
}


def extract_challenge_features(reference_code):
    """Extract the same AST-based complexity features used in training."""

    code = textwrap.dedent(reference_code).strip()

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return {
            "reference_code_length": len(code),
            "reference_line_count": len([
                line for line in code.splitlines() if line.strip()
            ]),
            "reference_ast_nodes": 0,
            "reference_branch_count": 0,
            "reference_loop_count": 0,
            "uses_conditionals": 0,
            "uses_loops": 0,
            "uses_recursion": 0,
            "topic": "unknown",
        }

    nodes = list(ast.walk(tree))

    branch_count = sum(
        isinstance(node, (ast.If, ast.IfExp))
        for node in nodes
    )

    loop_types = (
        ast.For,
        ast.While,
        ast.ListComp,
        ast.SetComp,
        ast.DictComp,
        ast.GeneratorExp,
    )

    loop_count = sum(
        isinstance(node, loop_types)
        for node in nodes
    )

    function_names = {
        node.name
        for node in nodes
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }

    uses_recursion = int(any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id in function_names
        for node in nodes
    ))

    uses_conditionals = int(branch_count > 0)
    uses_loops = int(loop_count > 0)

    if uses_recursion:
        topic = "recursion"
    elif uses_loops and uses_conditionals:
        topic = "loops_and_conditionals"
    elif uses_loops:
        topic = "loops"
    elif uses_conditionals:
        topic = "conditionals"
    else:
        topic = "basic_operations"

    return {
        "reference_code_length": len(code),
        "reference_line_count": len([
            line for line in code.splitlines() if line.strip()
        ]),
        "reference_ast_nodes": len(nodes),
        "reference_branch_count": branch_count,
        "reference_loop_count": loop_count,
        "uses_conditionals": uses_conditionals,
        "uses_loops": uses_loops,
        "uses_recursion": uses_recursion,
        "topic": topic,
    }


def _success_value(attempt):
    """Convert a database success value to 0 or 1."""
    return int(bool(attempt.get("success", 0)))


def _attempt_sort_key(attempt):
    """Sort attempts chronologically, using attempt number for ties."""
    return (
        str(attempt.get("created_at") or ""),
        int(attempt.get("attempt_number") or 0),
    )


def build_student_features(student_id, mission):
    """
    Build the 22 non-cluster features required by the trained model.

    The selected mission is excluded from historical features because
    the trained model predicts first-attempt challenge success.
    """

    all_attempts = get_attempt_history(student_id)

    # Only other missions count as previous challenge history.
    history = [
        attempt for attempt in all_attempts
        if int(attempt["mission_id"]) != int(mission.id)
    ]

    history.sort(key=_attempt_sort_key)

    previous_attempts = len(history)
    previous_correct = sum(_success_value(a) for a in history)
    previous_incorrect = previous_attempts - previous_correct

    previous_challenges = len({
        int(a["mission_id"]) for a in history
    })

    completed_missions = {
        int(a["mission_id"])
        for a in history
        if _success_value(a) == 1
    }

    completed_challenges = len(completed_missions)

    previous_accuracy = (
        previous_correct / previous_attempts
        if previous_attempts else 0.5
    )

    average_attempts = (
        previous_attempts / previous_challenges
        if previous_challenges else 0.0
    )

    # Accuracy across the five most recent distinct timestamps.
    timestamp_results = {}

    for attempt in history:
        timestamp = str(attempt.get("created_at") or "")
        timestamp_results.setdefault(
            timestamp, _success_value(attempt)
        )

    recent_results = list(timestamp_results.values())[-5:]

    recent_accuracy = (
        sum(recent_results) / len(recent_results)
        if recent_results else 0.5
    )

    # First-attempt success for each previously attempted mission.
    first_attempt_results = {}

    for attempt in history:
        mission_id = int(attempt["mission_id"])
        first_attempt_results.setdefault(
            mission_id, _success_value(attempt)
        )

    previous_first_attempt_accuracy = (
        sum(first_attempt_results.values())
        / len(first_attempt_results)
        if first_attempt_results else 0.5
    )

    has_history = int(previous_attempts > 0)

    # Extract the selected challenge's reference-code features.
    reference_code = REFERENCE_SOLUTIONS.get(mission.id)

    if reference_code is None:
        raise ValueError(
            f"No reference solution configured for mission {mission.id}."
        )

    challenge_features = extract_challenge_features(reference_code)
    topic = challenge_features.pop("topic")

    # Topic-specific historical performance.
    topic_history = []

    for attempt in history:
        previous_mission_id = int(attempt["mission_id"])
        previous_reference = REFERENCE_SOLUTIONS.get(
            previous_mission_id
        )

        if previous_reference is None:
            continue

        previous_topic = extract_challenge_features(
            previous_reference
        )["topic"]

        if previous_topic == topic:
            topic_history.append(attempt)

    previous_topic_attempts = len(topic_history)
    previous_topic_correct = sum(
        _success_value(a) for a in topic_history
    )

    previous_topic_accuracy = (
        previous_topic_correct / previous_topic_attempts
        if previous_topic_attempts else 0.5
    )

    has_topic_history = int(previous_topic_attempts > 0)

    features = {
        "previous_attempts": previous_attempts,
        "previous_correct": previous_correct,
        "previous_incorrect": previous_incorrect,
        "previous_accuracy": previous_accuracy,
        "previous_challenges": previous_challenges,
        "completed_challenges": completed_challenges,
        "average_attempts": average_attempts,
        "recent_accuracy": recent_accuracy,
        "previous_first_attempt_accuracy":
            previous_first_attempt_accuracy,
        "has_history": has_history,
        **challenge_features,
        "previous_topic_attempts": previous_topic_attempts,
        "previous_topic_accuracy": previous_topic_accuracy,
        "has_topic_history": has_topic_history,
        "topic": topic,
    }

    return features


import ast

from game.game_engine import get_mission_by_id


def validate_code(mission_id, submitted_code):
    """Validate a submission using mission-specific AST requirements."""

    if not submitted_code.strip():
        return {
            "success": False,
            "message": "Please write some code first."
        }

    try:
        tree = ast.parse(submitted_code)
    except SyntaxError as error:
        return {
            "success": False,
            "message": f"Syntax error: {error.msg}"
        }

    mission = get_mission_by_id(mission_id)

    if mission is None:
        return {
            "success": False,
            "message": "Mission not found."
        }

    nodes = list(ast.walk(tree))

    has_if = any(isinstance(node, ast.If) for node in nodes)
    has_comparison = any(
        isinstance(node, ast.Compare) for node in nodes
    )
    has_loop = any(
        isinstance(node, (ast.For, ast.While)) for node in nodes
    )
    has_for_loop = any(
        isinstance(node, ast.For) for node in nodes
    )
    has_assignment = any(
        isinstance(node, ast.Assign) for node in nodes
    )
    has_arithmetic = any(
        isinstance(node, ast.BinOp) for node in nodes
    )
    has_print = any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "print"
        for node in nodes
    )

    if mission.topic == "basic_operations":
        success = has_assignment and has_arithmetic
        message = (
            "Excellent! You used variables and arithmetic."
            if success else
            "Use variables, an arithmetic operation, and the result."
        )

    elif mission.topic == "conditionals":
        success = has_if and has_comparison
        message = (
            "Excellent! You used a conditional statement."
            if success else
            "Use an if statement with a comparison."
        )

    elif mission.topic == "loops":
        if mission.id == 3:
            success = has_for_loop and has_print
            message = (
                "Well done! You fixed the loop structure."
                if success else
                "Your solution needs a for loop and print statement."
            )
        else:
            success = has_loop
            message = (
                "Great job! Your loop is present."
                if success else
                "Use a for or while loop to complete this mission."
            )

    elif mission.topic == "loops_and_conditionals":
        success = has_loop and has_if and has_comparison
        message = (
            "Great work! You combined loops and conditions."
            if success else
            "Use a loop containing an if statement and comparison."
        )

    elif mission.topic == "recursion":
        function_names = {
            node.name for node in nodes
            if isinstance(node, ast.FunctionDef)
        }

        has_recursive_call = any(
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in function_names
            for node in nodes
        )

        has_return = any(
            isinstance(node, ast.Return) for node in nodes
        )

        success = (
            bool(function_names)
            and has_recursive_call
            and has_return
            and has_if
        )

        message = (
            "Amazing! Your recursive function has the required structure."
            if success else
            "Create a recursive function with a base case and return statements."
        )

    else:
        success = False
        message = "This mission's topic is not supported."

    return {
        "success": success,
        "message": message
    }


import ast


def validate_code(mission_id, submitted_code):
    """
    Validate student submissions using safe, mission-specific
    AST checks. Student code is parsed, never executed.
    """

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

    if mission_id == 1:
        return validate_conditionals(tree)

    if mission_id == 2:
        return validate_loops(tree)

    if mission_id == 3:
        return validate_debugging(tree)

    return {
        "success": False,
        "message": "Mission not found."
    }


def validate_conditionals(tree):
    has_if = any(
        isinstance(node, ast.If)
        for node in ast.walk(tree)
    )

    has_comparison = any(
        isinstance(node, ast.Compare)
        for node in ast.walk(tree)
    )

    if has_if and has_comparison:
        return {
            "success": True,
            "message": "Excellent! You used a conditional statement."
        }

    return {
        "success": False,
        "message": "Use an if-else statement with a comparison."
    }


def validate_loops(tree):
    has_for_loop = any(
        isinstance(node, ast.For)
        for node in ast.walk(tree)
    )

    if has_for_loop:
        return {
            "success": True,
            "message": "Great job! Your for loop is present."
        }

    return {
        "success": False,
        "message": "Use a for loop to complete this mission."
    }


def validate_debugging(tree):
    has_for_loop = any(
        isinstance(node, ast.For)
        for node in ast.walk(tree)
    )

    has_print = any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "print"
        for node in ast.walk(tree)
    )

    if has_for_loop and has_print:
        return {
            "success": True,
            "message": "Well done! You fixed the program structure."
        }

    return {
        "success": False,
        "message": "Your code needs a for loop and print statement."
    }
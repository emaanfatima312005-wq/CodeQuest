
from dataclasses import dataclass


@dataclass
class Mission:
    id: int
    title: str
    category: str
    description: str
    instructions: str
    starter_code: str
    expected_output: str
    hint: str
    explanation: str
    xp: int
    difficulty: str


MISSIONS = [
    Mission(
        id=1,
        title="Robot's First Decision",
        category="Conditionals",
        description="Help the robot decide whether it can enter the city.",
        instructions=(
            "Create an if-else statement. "
            "If temperature is greater than 30, print 'Hot'. "
            "Otherwise, print 'Cool'."
        ),
        starter_code="temperature = 35\n\n# Write your code below",
        expected_output="Hot",
        hint="Use if temperature > 30:",
        explanation="An if-else statement allows a program to choose "
                    "between two paths.",
        xp=50,
        difficulty="Easy",
    ),
    Mission(
        id=2,
        title="The Counting Robot",
        category="Loops",
        description="Help the robot count its steps.",
        instructions=(
            "Use a for loop to print numbers from 1 to 5."
        ),
        starter_code="# Write your loop below",
        expected_output="1\n2\n3\n4\n5",
        hint="Try range(1, 6).",
        explanation="A for loop repeats instructions for each item "
                    "in a sequence.",
        xp=75,
        difficulty="Easy",
    ),
    Mission(
        id=3,
        title="Fix the Broken Robot",
        category="Debugging",
        description="The robot's counting program contains a bug.",
        instructions=(
            "Fix the code so it prints 10, 20, and 30 on separate lines."
        ),
        starter_code=(
            "for number in range(1, 4):\n"
            "    print(number * 10"
        ),
        expected_output="10\n20\n30",
        hint="Check the missing closing parenthesis.",
        explanation="Debugging means identifying and correcting "
                    "errors in a program.",
        xp=100,
        difficulty="Medium",
    ),
]


def get_all_missions():
    return MISSIONS


def get_mission_by_id(mission_id):
    for mission in MISSIONS:
        if mission.id == mission_id:
            return mission
    return None


def get_missions_by_category(category):
    return [
        mission for mission in MISSIONS
        if mission.category.lower() == category.lower()
    ]


def get_total_missions():
    return len(MISSIONS)


def calculate_level(total_xp):
    return (total_xp // 100) + 1
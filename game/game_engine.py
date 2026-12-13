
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
    topic: str
    reference_solution: str


MISSIONS = [
    # 1. CONDITIONALS — existing mission preserved
    Mission(
        id=1,
        title="Robot's First Decision",
        category="Conditionals",
        description="Help the robot decide whether it can enter the city.",
        instructions="If temperature is greater than 30, print 'Hot'. Otherwise, print 'Cool'.",
        starter_code="temperature = 35\n\n# Write your code below",
        expected_output="Hot",
        hint="Use if temperature > 30:",
        explanation="An if-else statement lets a program choose between two paths.",
        xp=50,
        difficulty="Easy",
        topic="conditionals",
        reference_solution='''temperature = 35
if temperature > 30:
    print("Hot")
else:
    print("Cool")'''
    ),

    # 2. LOOPS — existing mission preserved
    Mission(
        id=2,
        title="The Counting Robot",
        category="Loops",
        description="Help the robot count its steps.",
        instructions="Use a for loop to print numbers from 1 to 5.",
        starter_code="# Write your loop below",
        expected_output="1\n2\n3\n4\n5",
        hint="Try range(1, 6).",
        explanation="A for loop repeats instructions for each item in a sequence.",
        xp=75,
        difficulty="Easy",
        topic="loops",
        reference_solution='''for number in range(1, 6):
    print(number)'''
    ),

    # 3. LOOPS — existing debugging mission preserved
    Mission(
        id=3,
        title="Fix the Broken Robot",
        category="Loops",
        description="The robot's counting program contains a bug.",
        instructions="Fix the code so it prints 10, 20, and 30 on separate lines.",
        starter_code="for number in range(1, 4):\n    print(number * 10",
        expected_output="10\n20\n30",
        hint="Check the missing closing parenthesis.",
        explanation="Debugging means identifying and correcting errors in a program.",
        xp=100,
        difficulty="Easy",
        topic="loops",
        reference_solution='''for number in range(1, 4):
    print(number * 10)'''
    ),

    # 4. BASIC OPERATIONS
    Mission(
        id=4,
        title="The Robot's Shopping Trip",
        category="Basic Operations",
        description="Help the robot calculate its shopping bill.",
        instructions="Create variables for two item prices, add them, and print the total.",
        starter_code="apple_price = 50\nbread_price = 100\n\n# Calculate and print the total",
        expected_output="150",
        hint="Add the two price variables and print the result.",
        explanation="Variables store values, and the + operator adds numbers.",
        xp=50,
        difficulty="Easy",
        topic="basic_operations",
        reference_solution='''apple_price = 50
bread_price = 100
total = apple_price + bread_price
print(total)'''
    ),

    Mission(
        id=5,
        title="The Average Score",
        category="Basic Operations",
        description="Calculate the average score of three tests.",
        instructions="Store three scores, calculate their average, and print it.",
        starter_code="score1 = 80\nscore2 = 90\nscore3 = 70\n\n# Calculate the average",
        expected_output="80.0",
        hint="Add all three scores and divide by 3.",
        explanation="Arithmetic operators allow us to perform calculations using variables.",
        xp=75,
        difficulty="Easy",
        topic="basic_operations",
        reference_solution='''score1 = 80
score2 = 90
score3 = 70
average = (score1 + score2 + score3) / 3
print(average)'''
    ),

    Mission(
        id=6,
        title="The Rectangle Builder",
        category="Basic Operations",
        description="Help the robot calculate the area of a rectangle.",
        instructions="Create length and width variables, multiply them, and print the area.",
        starter_code="length = 8\nwidth = 5\n\n# Calculate the area",
        expected_output="40",
        hint="Area = length multiplied by width.",
        explanation="Multiplication can combine variable values to solve real-world problems.",
        xp=100,
        difficulty="Medium",
        topic="basic_operations",
        reference_solution='''length = 8
width = 5
area = length * width
print(area)'''
    ),

    # 7–8. CONDITIONALS
    Mission(
        id=7,
        title="The Number Inspector",
        category="Conditionals",
        description="Help the robot identify positive and negative numbers.",
        instructions="If number is greater than or equal to zero, print 'Positive'. Otherwise print 'Negative'.",
        starter_code="number = -4\n\n# Check the number",
        expected_output="Negative",
        hint="Compare number with zero using if and else.",
        explanation="Comparison operators help programs make decisions.",
        xp=75,
        difficulty="Easy",
        topic="conditionals",
        reference_solution='''number = -4
if number >= 0:
    print("Positive")
else:
    print("Negative")'''
    ),

    Mission(
        id=8,
        title="The Exam Gate",
        category="Conditionals",
        description="Decide whether a student has passed an exam.",
        instructions="Print 'Pass' if marks are at least 50. Otherwise print 'Fail'.",
        starter_code="marks = 72\n\n# Check the result",
        expected_output="Pass",
        hint="Use an if-else statement and compare marks with 50.",
        explanation="Conditional statements let programs respond differently to different values.",
        xp=100,
        difficulty="Medium",
        topic="conditionals",
        reference_solution='''marks = 72
if marks >= 50:
    print("Pass")
else:
    print("Fail")'''
    ),

    # 9. LOOPS AND CONDITIONALS
    Mission(
        id=9,
        title="The Even Number Scanner",
        category="Loops and Conditionals",
        description="Find every even number in a sequence.",
        instructions="Loop through numbers 1 to 10 and print only the even numbers.",
        starter_code="# Find the even numbers",
        expected_output="2\n4\n6\n8\n10",
        hint="Use a for loop and check number % 2 == 0.",
        explanation="Combining loops and conditions allows us to filter values.",
        xp=100,
        difficulty="Medium",
        topic="loops_and_conditionals",
        reference_solution='''for number in range(1, 11):
    if number % 2 == 0:
        print(number)'''
    ),

    # 10–11. LOOPS
    Mission(
        id=10,
        title="The Multiplication Machine",
        category="Loops",
        description="Help the robot generate a multiplication table.",
        instructions="Use a loop to print the multiples of 3 from 3 to 15.",
        starter_code="number = 3\n\n# Generate the multiplication table",
        expected_output="3\n6\n9\n12\n15",
        hint="Loop from 1 to 5 and multiply each value by 3.",
        explanation="Loops can repeat calculations without writing the same code repeatedly.",
        xp=100,
        difficulty="Medium",
        topic="loops",
        reference_solution='''number = 3
for multiplier in range(1, 6):
    print(number * multiplier)'''
    ),

    Mission(
        id=11,
        title="The Sum Collector",
        category="Loops",
        description="Collect numbers and calculate their total.",
        instructions="Use a loop to calculate the sum of numbers from 1 to 5.",
        starter_code="total = 0\n\n# Calculate the sum",
        expected_output="15",
        hint="Add each number to total inside the loop.",
        explanation="An accumulator stores a running total while a loop executes.",
        xp=125,
        difficulty="Medium",
        topic="loops",
        reference_solution='''total = 0
for number in range(1, 6):
    total = total + number
print(total)'''
    ),

    # 12–13. LOOPS AND CONDITIONALS
    Mission(
        id=12,
        title="The Divisibility Detector",
        category="Loops and Conditionals",
        description="Find numbers divisible by three.",
        instructions="Loop through numbers 1 to 15 and print numbers divisible by 3.",
        starter_code="# Find numbers divisible by 3",
        expected_output="3\n6\n9\n12\n15",
        hint="Use number % 3 == 0 inside your loop.",
        explanation="The modulo operator finds remainders and helps test divisibility.",
        xp=125,
        difficulty="Medium",
        topic="loops_and_conditionals",
        reference_solution='''for number in range(1, 16):
    if number % 3 == 0:
        print(number)'''
    ),

    Mission(
        id=13,
        title="The Positive Number Counter",
        category="Loops and Conditionals",
        description="Count how many positive numbers are in a sequence.",
        instructions="Loop through the given numbers and count values greater than zero.",
        starter_code="numbers = [-2, 5, 0, 8, -1, 3]\ncount = 0\n\n# Count positive numbers",
        expected_output="3",
        hint="Use a loop, an if statement, and count = count + 1.",
        explanation="A counter combined with a condition can count values that meet a requirement.",
        xp=150,
        difficulty="Hard",
        topic="loops_and_conditionals",
        reference_solution='''numbers = [-2, 5, 0, 8, -1, 3]
count = 0
for number in numbers:
    if number > 0:
        count = count + 1
print(count)'''
    ),

    # 14–15. RECURSION
    Mission(
        id=14,
        title="The Factorial Robot",
        category="Recursion",
        description="Teach the robot to calculate a factorial recursively.",
        instructions="Write a recursive function that calculates the factorial of 5 and prints the result.",
        starter_code="def factorial(n):\n    # Write the base case and recursive case\n    pass\n\nprint(factorial(5))",
        expected_output="120",
        hint="The base case is n == 0. Otherwise return n * factorial(n - 1).",
        explanation="Recursion happens when a function calls itself to solve a smaller version of a problem.",
        xp=150,
        difficulty="Medium",
        topic="recursion",
        reference_solution='''def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(5))'''
    ),

    Mission(
        id=15,
        title="The Fibonacci Challenge",
        category="Recursion",
        description="Help the robot calculate a Fibonacci number.",
        instructions="Write a recursive function that returns the sixth Fibonacci number, using F(0) = 0 and F(1) = 1.",
        starter_code="def fibonacci(n):\n    # Write the base cases and recursive case\n    pass\n\nprint(fibonacci(6))",
        expected_output="8",
        hint="For other values, return fibonacci(n - 1) + fibonacci(n - 2).",
        explanation="A recursive function can solve a problem by combining results from smaller calls.",
        xp=200,
        difficulty="Hard",
        topic="recursion",
        reference_solution='''def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(6))'''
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

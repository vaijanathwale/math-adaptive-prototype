import random

def generate_puzzle(difficulty):
    if difficulty == "Easy":
        a = random.randint(1, 10)
        b = random.randint(1, 10)
        question = f"{a} + {b}"
        answer = a + b

    elif difficulty == "Medium":
        a = random.randint(10, 50)
        b = random.randint(1, 20)
        question = f"{a} - {b}"
        answer = a - b

    else:  # For Hard
        a = random.randint(2, 12)
        b = random.randint(2, 12)
        question = f"{a} * {b}"
        answer = a * b

    return question, answer

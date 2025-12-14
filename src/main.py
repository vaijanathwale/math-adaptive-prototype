import time
from puzzle_generator import generate_puzzle
from tracker import PerformanceTracker
from adaptive_engine import adjust_difficulty


def main():
    name = input("Enter your name: ").strip()

    choice = input("Choose difficulty (0-Easy / 1-Medium / 2-Hard): ").strip()

    if choice == "0":
        difficulty = "Easy"
    elif choice == "1":
        difficulty = "Medium"
    elif choice == "2":
        difficulty = "Hard"
    else:
        difficulty = choice.capitalize()
        if difficulty not in ["Easy", "Medium", "Hard"]:
            print("Invalid input. Defaulting to Easy level.")
            difficulty = "Easy"

    tracker = PerformanceTracker()
    total_questions = 5

    print("\nWelcome", name)
    print("Let's start the math practice!\n")

    for i in range(total_questions):
        question, correct_answer = generate_puzzle(difficulty)

        start_time = time.time()
        user_answer = input(f"Question {i + 1}: {question} = ").strip()
        end_time = time.time()

        time_taken = end_time - start_time

        if user_answer.isdigit():
            user_answer = int(user_answer)
            correct = user_answer == correct_answer
        else:
            correct = False

        tracker.record(correct, time_taken)

        if correct:
            print("Correct answer!")
        else:
            print(f"Wrong answer. Correct answer is {correct_answer}")

        difficulty = adjust_difficulty(
            difficulty,
            tracker.accuracy(),
            tracker.average_time()
        )

        print(f"Next difficulty level: {difficulty}\n")

    print("Session Summary")
    print("----------------")
    print(f"Total Questions: {total_questions}")
    print(f"Accuracy: {tracker.accuracy():.2f}%")
    print(f"Average Time per Question: {tracker.average_time():.2f} seconds")
    print(f"Recommended Level for Next Session: {difficulty}")


if __name__ == "__main__":
    main()

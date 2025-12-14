def adjust_difficulty(current_difficulty, accuracy, avg_time):
    levels = ["Easy", "Medium", "Hard"]
    index = levels.index(current_difficulty)

    if accuracy >= 80 and avg_time <= 5 and index < 2:
        return levels[index + 1]

    elif accuracy <= 40 and index > 0:
        return levels[index - 1]

    return current_difficulty

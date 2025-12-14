class PerformanceTracker:
    def __init__(self):
        self.total_questions = 0
        self.correct_answers = 0
        self.times = []

    def record(self, correct, time_taken):
        self.total_questions += 1
        if correct:
            self.correct_answers += 1
        self.times.append(time_taken)

    def accuracy(self):
        if self.total_questions == 0:
            return 0
        return (self.correct_answers / self.total_questions) * 100

    def average_time(self):
        if not self.times:
            return 0
        return sum(self.times) / len(self.times)
    
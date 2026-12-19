class Answer:
    def __init__(self, points):
        self.points = points
        if not isinstance(points, int):
            raise ValueError("Очки должны быть целым числом")
        if points <= 0:
            raise ValueError("Очки должны быть положительным числом")

    def score(self):
        return self.points

class FastAnswer(Answer):
    def __init__(self, points, bonus):
        super().__init__(points)
        self.bonus = bonus
        if not isinstance(bonus, int):
            raise ValueError("Бонус должен быть целочисленным")
        if bonus <= 0:
            raise ValueError("Бонус должен быть положительным")

    def score(self):
        return self.points + self.bonus

class HintAnswer(Answer):
    def __init__(self, points, penalty):
        super().__init__(points)
        self.penalty = penalty
        if not isinstance(penalty, int):
            raise ValueError("Штраф должен быть целочисленным")
        if penalty <= 0:
            raise ValueError("Щтраф выражается положительным числом")

    def score(self):
        if self.penalty > self.points:
            return 0
        else:
            return self.points - self.penalty

class Scoreboard:
    def __init__(self):
        self.answers = []

    def add(self, answer):
        self.answers.append(answer)

    def total(self):
        if len(self.answers) == 0:
            return 0
        return sum([answer.score() for answer in self.answers])
board = Scoreboard()
board.add(FastAnswer(5, 2))
board.add(HintAnswer(3, 5))
assert board.total() == 7
    
    
        
class Gain:
    def __init__(self, level):
        self._level = level
        if not isinstance(level, int):
            raise ValueError("Уровень должен быть целочисленным")
        if not (-12 <= self._level <= 12):
            raise ValueError("Уровень не может находиться в данном диапазоне")

    @property
    def level(self):
        return self._level

    @level.setter
    def level(self, value):
        if not isinstance(value, int):
            raise ValueError("Уровень должен быть целочисленным")
        if not (-12 <= value <= 12):
            raise ValueError("Уровень не может находиться в данном диапазоне")
        self._level = value

    def turn(self, steps):
        if not isinstance(steps, int):
            raise ValueError("Шаг должен быть целым числом")
        if not(-12 <= self.level + 2 * steps <= 12):
            raise ValueError ("Мы не можем выйти за диапазон")
        else:
            self.level += 2 * steps
gain = Gain(-8)
gain.turn(3)
assert gain.level == -2
gain.level = 10
gain.turn(1)
assert gain.level == 12



import random

class Player:
    """Класс, представляющий игрока."""
    def __init__(self, name):
        self.name = name
        self.score = 0

    def roll_dice(self):
        """Метод для броска кубика. Генерирует случайное число от 1 до 6."""
        return  random.randint(1,6)


class Computer(Player):
    """Класс, представляющий компьютерного оппонента.
    Наследуется от класса Player, так как обладает теми же функциями."""
    def __init__(self):
        super().__init__("Компьютер")
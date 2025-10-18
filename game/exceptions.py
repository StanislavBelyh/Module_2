class InvalidInputError(Exception):
    """Пользовательское исключение для обработки некорректного ввода."""
    pass

class InvalidRollError(Exception):
    """Пользовательское исключение для обработки некорректного броска кубика."""
    pass
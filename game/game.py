
from .models import Player, Computer
from .settings import GAME_LEVELS, GAME_LEVELS_CONVERT
from .score import save_result
from .exceptions import InvalidInputError, InvalidRollError
from datetime import datetime

def play_game():
    """Основная функция, которая запускает и управляет игровым процессом."""

    # Запрос имени игрока
    player_name = input("Введите ваше имя: ")
    player = Player(player_name)
    computer = Computer()

    # Выбор уровня сложности
    print("\nВыберите уровень сложности игры:")
    for key, value in GAME_LEVELS.items():
        level_name = GAME_LEVELS_CONVERT[value]
        print(f"{key}. {level_name} ({value} раундов)")

    while True:
        try:
            choice = input("Ваш выбор: ")
            if choice not in GAME_LEVELS:
                raise InvalidInputError("Неверный выбор. Пожалуйста, введите 1, 2 или 3.")

            rounds_to_play = GAME_LEVELS[choice]
            level_name = GAME_LEVELS_CONVERT[rounds_to_play]
            break
        except InvalidInputError as e:
            print(e)
    print(f"\nНачинаем игру! Уровень: {level_name}, количество раундов: {rounds_to_play}.")

    start_time = datetime.now()

    for round_num in range(1, rounds_to_play + 1):
        print(f"\n------ Раунд {round_num} ------")

        while True:
            try:
                # Бросок игрока
                user_input = input("Кинуть кубик. Нажмите 'Enter': ")
                if user_input != "":
                    raise InvalidRollError("Бросок не сделан! Нажмите 'Enter' для повторного броска.")

                player_roll = player.roll_dice()
                print(f"Вы бросили кубик: 🎲 {player_roll}")

                # Бросок компьютера
                computer_roll = computer.roll_dice()
                print(f"Компьютер бросил кубик: 🎲 {computer_roll}")

                if player_roll > computer_roll:
                    difference = player_roll - computer_roll
                    player.score += difference
                    print(f"Разница: +{difference} очков.")
                elif computer_roll > player_roll:
                    difference = computer_roll - player_roll
                    player.score -= difference
                    print(f"Разница: -{difference} очков.")
                else:
                    print("Ничья! Бросаем снова.")
                    continue  # Продолжаем цикл, чтобы сделать повторный бросок

                break # Выходим из внутреннего цикла после успешного броска

            except InvalidRollError as e:
                print(e)

    # Вывод итогов
    print("\n------ Игра окончена! ------")
    print(f"Время начала игры: {start_time.strftime('%H:%M:%S, %Y-%m-%d')}")
    print(f"Имя игрока: {player.name}")
    print(f"Уровень игры: {level_name}")
    print(f"Итоговый счет: {player.score}")

    # Сохранение результата
    save_result(player.name, rounds_to_play, player.score)
    print("Результат игры сохранен.")

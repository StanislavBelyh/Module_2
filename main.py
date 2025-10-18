import  sys
from game.game import play_game
from  game.score import get_results
from game.exceptions import InvalidInputError

def main():
    """ Основная функция для управления меню игры "Кости"."""
    while True:
        print("\n------ Меню игры в КОСТИ ------")
        print("1. Играть.")
        print("2. Посмотреть результаты.")
        print("3. Выйти.")

        user_choice = input("Выберите опцию: ")

        try:
            if user_choice == "1":
                play_game()
                print("Игра окончена!!!")
            elif user_choice == "2":
                get_results()
            elif user_choice == "3":
                print("До свидания!")
                break
            else:
                raise InvalidInputError("Неверный ввод. Пожалуйста, выберите опцию из меню (1, 2, или 3).")

        except InvalidInputError as e:
            print(f"Ошибка ввода: {e}")
        except Exception as e:
            print(f"Произошла непредвиденная ошибка: {e}")

if __name__ == "__main__":
    main()
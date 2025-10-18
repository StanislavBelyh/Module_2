import  json
import os
from datetime import datetime

SCORE_FILE = "game_results.json"
def save_result(name, rounds, score):
    """Сохраняет результат в файл game_result.json
    :param name: Имя игрока(строка).
    :param rounds: Количество раундов (целое число).
    :param score: Игровой счет игрока (целое число).
    """

    new_entry = {
        "Дата": datetime.now().strftime("%Y-%m-%d %H-%M-%S"),
        "Игрок": name,
        "Количество раундов": rounds,
        "Итоговый счет": score
    }

    all_results = []
    if os.path.exists(SCORE_FILE):
        try:
            with open(SCORE_FILE, "r", encoding="utf-8") as f:
                content = json.load(f)
            if isinstance(content, list):
                all_results = content
            elif isinstance(content, dict):
                all_results = [content]
        except (IOError, json.JSONDecodeError):
            print(f"Внимание: Файл {SCORE_FILE} не может быть прочитан. Создаю новый файл.")

    all_results.append(new_entry)

    try:
        with open(SCORE_FILE, "w", encoding="utf-8") as f:
            json.dump(all_results, f, ensure_ascii=False, indent=4)
    except IOError as e:
        print(f"Ошибка: Не удалось сохранить результаты в файл {SCORE_FILE}. Причина: {e}")

def get_results():
    """Читает и выводит на экран все сохраненные результаты."""
    if not os.path.exists(SCORE_FILE):
        print("Файл с результатами не найден. Пока нет сиграных игр.")
        return
    try:
        with open(SCORE_FILE, "r", encoding="utf-8") as f:
            results = json.load(f)
            if not results or not isinstance(results, list):
                print("Файл с результатами пуст или имеет неверный формат.")
                return

            print("\n------ Результаты прошлых игр ------")
            for result in results:
                print("=" * 30)
                for key, value in result.items():
                    print(f"{key}: {value}")
            print("=" * 30)

    except (IOError, json.JSONDecodeError):
        print(f"Ошибка: Файл {SCORE_FILE} поврежден, или имеет неверный формат.")

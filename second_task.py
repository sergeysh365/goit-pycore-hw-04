'''
Завдання — розробити функцію, яка читає файл 
та повертає список словників з інформацією 
про кожного кота.
'''
from pathlib import Path

def get_cats_info(path) -> list[dict]: 
    #cat_info = {"id:", "name:", "age:"} # Словник для зберігання даних про кота
    cats_info = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line_list = line.strip().split(",") # розділення даних у рядку по ","
                cat_info = {"id": line_list[0], "name": line_list[1], "age": line_list[2]} # Словник з даними про одного кота
                cats_info.append(cat_info)
            print(cats_info)

    except FileNotFoundError:
            print(f"Помилка: файл '{path}' не знайдено.")
    #         return (0.0, 0.0)
    # except ValueError:
    #         print(f"Некоректне кодування чи формат даних фалу '{path}'.")
    #         return (0.0, 0.0)


    
get_cats_info("cats_file.txt")
# cats_info = get_cats_info("path/to/cats_file.txt")
# print(cats_info)
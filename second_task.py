'''
Завдання — розробити функцію, яка читає файл 
та повертає список словників з інформацією 
про кожного кота.
'''
from pathlib import Path

def get_cats_info(path) -> list[dict]: 
    cats_info = [] # Список для зберігання словників з даними про котів
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                clean_line = line.strip()
                try:
                        cat_id, name, age = clean_line.split(",") # розпаковка елементів рядка
                        cats_info.append({
                            "id": cat_id,
                            "name": name,
                            "age": age,
                            })
                except ValueError:
                      continue
            return cats_info

    except FileNotFoundError:
            print(f"Помилка: файл '{path}' не знайдено.")
            return []
    except UnicodeDecodeError:
            print(f"Некоректне кодування даних файлу '{path}'.")
            return []
                
    
cats_info = get_cats_info("cats_file.txt")
print(cats_info)
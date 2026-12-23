# завдання — розробити функцію, яка аналізує файл і повертає загальну та середню суму заробітної плати всіх розробників.
from pathlib import Path

def calculate_salary_stats(file_path) -> tuple:
    employee_counter = 0
    total = 0.0
    
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line_list = line.strip().split(",") # розділення даних у рядку по ","
                try:
                     total += float(line_list[1]) # Обрахунок загальної суми заробітної плати
                except (ValueError, IndexError):
                     continue
                employee_counter += 1 # Обрахунок кількості співробітників

            average = total / employee_counter # Обрахунок середньої зарплати
            return (total, average)

    except FileNotFoundError:
            print(f"Помилка: файл '{file_path}' не знайдено.")
            return (0.0, 0.0)
    except ZeroDivisionError:
            print(f"Кількість співробітників не може бути менше одного.")                
            return (0.0, 0.0)
        

total, average = calculate_salary_stats("salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
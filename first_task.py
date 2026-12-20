# завдання — розробити функцію, яка аналізує файл і повертає загальну та середню суму заробітної плати всіх розробників.
from pathlib import Path


def calculate_salary_stats(file_path) -> tuple:
    employee_counter = 0
    total = 0.0
    
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line_list = line.strip().split(",") # розділення даних у рядку по ","
                total += float(line_list[1]) # Обрахунок загальної суми заробітної плати
                employee_counter += 1 # Обрахунок кількості співробітників
                if not line:
                    break # Виходимо з циклу, коли рядки скінчились

            average = total / employee_counter # Обрахунок середньої зарплати

    except FileNotFoundError:
            print(f"Помилка: файл '{file_path}' не знайдено.")
            return (0.0, 0.0)
    except ValueError:
            print(f"Некоректне кодування чи формат даних фалу '{file_path}'.")
            return (0.0, 0.0)
    except ZeroDivisionError:
            print(f"Кількість співробітників не може бути менше одного.")                
            return (0.0, 0.0)
    else:
        total_salary = (total, average)
        return total_salary
        

total, average = calculate_salary_stats("salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
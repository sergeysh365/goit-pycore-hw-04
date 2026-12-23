# Скрипт побудови дерева папок і файлів
import sys
from pathlib import Path
from colorama import Fore, init

init(autoreset=True) # Ініціалізуємо colorama для коректного скидання кольорів у Windows

def get_directory_path() -> Path:
    if len(sys.argv) < 2: # Перевіряємо, чи передано аргумент (довжина списку має бути > 1)
        print("Помилка: вкажіть шлях до директорії як аргумент.")
        sys.exit(1)  # Завершуємо програму з кодом помилки

    # Отримуємо шлях та перетворюємо рядок на об'єкт Path
    dir_path = Path(sys.argv[1]).resolve() # .resolve() перетворює і відносний, і абсолютний шлях на повний канонічний Path
    #return dir_path
        
    if not dir_path.exists(): # Перевіряємо, чи існує шлях
        print(f"Помилка: шлях '{dir_path}' не існує.")
        sys.exit(1)  # Завершуємо програму з кодом помилки

    if not dir_path.is_dir(): # Перевіряємо, чи це дійсно директорія
            print(f"Помилка: за даним шляхом '{dir_path}' розміщена не папка.")
            sys.exit(1)  # Завершуємо програму з кодом помилки

    # print(type(dir_path))
    # print(dir_path)
    return dir_path # Повертаємо шлях до папки

def print_tree(dir_path: Path, prefix=""): 
    items = list(dir_path.iterdir()) # folder.iterdir() - ітератор, який видає новий елемент на кожному проході, кожен елемент поміщаємо в список
    #print(items)
    for item in items:
        is_last = item == items[-1] # Якщо елемент останній в поточній директорії
        print(f"{prefix}{('└──' + Fore.GREEN) if is_last else '├──' + Fore.BLUE}{item.name}")
        if item.is_dir(): # Перебираємо на заданому рівні всі файли і папки
            delimeter = "    " if is_last else "│  "
            print_tree(item, prefix=prefix + delimeter) # рекурсивний виклик функції для папки з додаванням відступів

if __name__ == "__main__":
    get_directory_path()
    target_path = get_directory_path()  # Зберігаємо отриманий об'єкт Path
    
    print_tree(target_path)




# from pathlib import Path

# def print_directory_tree(path: Path, indent: str = ""):
#     # Проходимо по всіх елементах поточної директорії
#     for item in path.iterdir():
#         if item.is_dir():
#             # Якщо це папка — виводимо її та рекурсивно заходимо всередину
#             print(f"{indent}📁 {item.name}/")
#             print_directory_tree(item, indent + "    ")
#         else:
#             # Якщо це файл — просто виводимо його назву
#             print(f"{indent}📄 {item.name}")

# # Приклад використання:
# root_dir = Path("D:/Projects/Task 3")
# if root_dir.exists() and root_dir.is_dir():
#     print_directory_tree(root_dir)
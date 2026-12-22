

def parse_input(user_input): # Функція розбирає введений користувачем рядок на команду та її аргументи.
    cmd, *args = user_input.split()
    cmd = cmd.lower()
    return cmd, *args

def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone # За ім'ям додаємо номер телефону 
    return "Contact added."

def change_contact(args, contacts):
    name, new_phone = args
    if name in contacts: # Перевіряємо, чи є ключ name у словнику
        contacts[name] = new_phone # Присвоєння нового телефону
        return "Contact updated."
    else:
        return "Contact not found"

def show_phone(args, contacts):
    name = args[0]
    if name in contacts: # Перевіряємо, чи є ключ name у словнику
        return contacts[name] # За ім'ям повертаємо номер телефону
    else:
        return "Contact not found"

def show_all(contacts):
    return contacts # Повертаємо всі збережені контакти
   
def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
clients = []

def add_client():
    print("\n Добавление клиента ")
    
    number = input("Номер абонемента: ")
    
    for c in clients:
        if c["number"] == number:
            print("Ошибка: клиент с таким номером абонемента уже существует!")
            return
    
    name = input("ФИО: ")

    try:
        age = int(input("Возраст: "))
        if age <= 0:
            print("Ошибка: возраст должен быть больше 0")
            return
    except ValueError:
        print("Ошибка: введите целое число")
        return
    
    try:
        visits = int(input("Количество оставшихся посещений: "))
        if visits < 0:
            print("Посещения не могут быть отрицательными, установлено 0")
            visits = 0
    except ValueError:
        print("Ошибка: введите целое число, установлено 0")
        visits = 0
    
    status = input("Статус (активен/заблокирован): ").lower()
    while status not in ["активен", "заблокирован"]:
        status = input("Ошибка! Введите статус: активен/заблокирован: ")
    
    clients.append({
        "number": number,
        "name": name,
        "age": age,
        "visits": visits,
        "status": status
    })
    print(f"Клиент {name} добавлен!")

def show_all_clients():
    if not clients:
        print("Нет ни одного клиента")
        return
    
    print("\n Список всех клиентов ")
    for c in clients:
        print(f"№{c['number']} | {c['name']} | {c['age']} лет | Посещений: {c['visits']} | Статус: {c['status']}")

def delete_client():
    print("\n Удаление клиента ")
    number = input("Номер абонемента для удаления: ")
    
    for i, c in enumerate(clients):
        if c["number"] == number:
            deleted = clients.pop(i)
            print(f"Клиент {deleted['name']} (№{deleted['number']}) удален")
            return
    
    print("Клиент не найден")

def find_client():
    print("\n Поиск клиента ")
    number = input("Номер абонемента: ")
    
    for c in clients:
        if c["number"] == number:
            print("\n НАЙДЕН КЛИЕНТ ")
            print(f"Номер абонемента: {c['number']}")
            print(f"ФИО: {c['name']}")
            print(f"Возраст: {c['age']}")
            print(f"Осталось посещений: {c['visits']}")
            print(f"Статус: {c['status']}")
            return
    
    print("Клиент не найден")

def use_visit():
    print("\n Списание посещения ")
    number = input("Номер абонемента: ")
    
    for c in clients:
        if c["number"] == number:
            if c["status"] == "заблокирован":
                print("Ошибка: клиент заблокирован, нельзя списать посещение")
                return

            if c["visits"] <= 0:
                print("Ошибка: у клиента нет оставшихся посещений")
                return

            c["visits"] -= 1
            print(f"Посещение списано. Осталось посещений: {c['visits']}")

            if c["visits"] == 0:
                print("Внимание: у клиента закончились посещения!")
            return
    
    print("Клиент не найден")

def extend_membership():
    print("\n Продление абонемента ")
    number = input("Номер абонемента: ")
    
    for c in clients:
        if c["number"] == number:
            try:
                extra_visits = int(input("Сколько посещений добавить? "))
                if extra_visits <= 0:
                    print("Ошибка: количество должно быть больше 0")
                    return
                
                c["visits"] += extra_visits
                if c["status"] == "заблокирован":
                    c["status"] = "активен"
                    print("Клиент разблокирован автоматически")
                
                print(f"Абонемент продлен! Теперь посещений: {c['visits']}")
            except ValueError:
                print("Ошибка ввода")
            return
    
    print("Клиент не найден")

def block_client():
    print("\n Блокировка клиента ")
    number = input("Номер абонемента: ")
    
    for c in clients:
        if c["number"] == number:
            if c["status"] == "заблокирован":
                print("Клиент уже заблокирован")
                return
            
            c["status"] = "заблокирован"
            print(f"Клиент {c['name']} (№{c['number']}) заблокирован")
            return
    
    print("Клиент не найден")

def show_low_visits():
    print("\n Клиенты с остатком менее 3 посещений ")
    
    low_visits_clients = [c for c in clients if c["visits"] < 3]
    
    if not low_visits_clients:
        print("Нет клиентов с остатком менее 3 посещений")
        return
    
    for c in low_visits_clients:
        warning = "⚠️ КРИТИЧНО МАЛО!" if c["visits"] == 0 else f"Осталось: {c['visits']}"
        print(f"№{c['number']} | {c['name']} | {warning} | Статус: {c['status']}")

while True:
    print("\nУЧЕТ ПОСЕЩЕНИЙ ФИТНЕС-КЛУБА")
    print("1. Добавить клиента")
    print("2. Показать всех клиентов")
    print("3. Найти клиента по номеру")
    print("4. Списать посещение")
    print("5. Продлить абонемент")
    print("6. Заблокировать клиента")
    print("7. Клиенты с остатком < 3 посещений")
    print("8. Удалить клиента")
    print("9. Выйти")
    
    choice = input("Выберите действие (1-9): ")
    
    if choice == "1":
        add_client()
    elif choice == "2":
        show_all_clients()
    elif choice == "3":
        find_client()
    elif choice == "4":
        use_visit()
    elif choice == "5":
        extend_membership()
    elif choice == "6":
        block_client()
    elif choice == "7":
        show_low_visits()
    elif choice == "8":
        delete_client()
    elif choice == "9":
        print("До свидания")
        break
    else:
        print("Ошибка: неверный выбор. Выберите действие от 1 до 9.")
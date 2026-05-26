menu = {
    "пицца": 500,
    "бургер": 300,
    "суп": 250,
    "салат": 200,
    "кофе": 150,
    "чай": 100
}

orders = []

def show_menu():
    print("\nМеню кафе")
    for dish, price in menu.items():
        print(f"{dish} - {price} руб.")

def create_order():
    print("\nСоздание заказа")
    order_number = input("Номер заказа: ")
    
    for o in orders:
        if o["number"] == order_number:
            print("Ошибка: заказ с таким номером уже существует")
            return
    
    customer_name = input("Имя клиента: ")
    
    orders.append({
        "number": order_number,
        "customer": customer_name,
        "items": [],
        "status": "принят",
        "total": 0
    })
    print(f"Заказ {order_number} создан (статус: принят)")

def add_item_to_order():
    print("\nДобавление блюда в заказ")
    order_number = input("Номер заказа: ")
   
    found_order = None
    for o in orders:
        if o["number"] == order_number:
            found_order = o
            break
    
    if not found_order:
        print("Заказ не найден")
        return
    
    show_menu()
    
    dish = input("Введите название блюда: ").lower()
    
    if dish not in menu:
        print("Ошибка: такого блюда нет в меню")
        return
    
    found_order["items"].append(dish)
    
    found_order["total"] = sum(menu[item] for item in found_order["items"])
    
    print(f"Блюдо '{dish}' добавлено. Сумма заказа: {found_order['total']} руб.")

def show_all_orders():
    if not orders:
        print("Нет ни одного заказа")
        return
    
    print("\Все заказы")
    for o in orders:
        print(f"Заказ {o['number']} | {o['customer']} | Статус: {o['status']} | Сумма: {o['total']} руб.")
        if o['items']:
            print(f"  Блюда: {', '.join(o['items'])}")

def find_order_by_number():
    number = input("Введите номер заказа: ")
    for o in orders:
        if o["number"] == number:
            print(f"Заказ {o['number']}")
            print(f"Клиент: {o['customer']}")
            print(f"Блюда: {', '.join(o['items']) if o['items'] else 'нет'}")
            print(f"Статус: {o['status']}")
            print(f"Сумма: {o['total']} руб.")
            return
    print("Заказ не найден")

def change_order_status():
    number = input("Номер заказа: ")
    for o in orders:
        if o["number"] == number:
            print(f"Текущий статус: {o['status']}")
            new_status = input("Новый статус (принят/готовится/готов): ").lower()
            if new_status in ["принят", "готовится", "готов"]:
                o["status"] = new_status
                print(f"Статус заказа {number} изменен на '{new_status}'")
            else:
                print("Ошибка: недопустимый статус")
            return
    print("Заказ не найден")

def calculate_daily_revenue():
    if not orders:
        print("Нет заказов, выручка = 0 руб.")
        return
    
    total_revenue = sum(o["total"] for o in orders)
    print(f"Выручка за день: {total_revenue} руб.")

def show_ready_orders():
    ready_orders = [o for o in orders if o["status"] == "готов"]
    
    if not ready_orders:
        print("Нет заказов со статусом 'готов'")
        return
    
    print("\nГотовые заказы")
    for o in ready_orders:
        print(f"Заказ {o['number']} | {o['customer']} | Сумма: {o['total']} руб.")

while True:
    print("\nСистема учёта заказов кафе")
    print("1. Показать меню")
    print("2. Создать заказ")
    print("3. Добавить блюдо в заказ")
    print("4. Показать все заказы")
    print("5. Найти заказ по номеру")
    print("6. Изменить статус заказа")
    print("7. Посчитать выручку за день")
    print("8. Показать готовые заказы")
    print("9. Выйти")
    
    choice = input("Выберите действие (1-9): ")
    
    if choice == "1":
        show_menu()
    elif choice == "2":
        create_order()
    elif choice == "3":
        add_item_to_order()
    elif choice == "4":
        show_all_orders()
    elif choice == "5":
        find_order_by_number()
    elif choice == "6":
        change_order_status()
    elif choice == "7":
        calculate_daily_revenue()
    elif choice == "8":
        show_ready_orders()
    elif choice == "9":
        print("До свидания")
        break
    else:
        print("Ошибка: неверный выбор. Выберите действие от 1 до 9.")
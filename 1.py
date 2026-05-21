# Учет заявок в сервисном центре

def menu():
    print()
    print("СЕРВИСНЫЙ ЦЕНТР - Учет заявок на ремонт")
    print("1. Добавить заявку")
    print("2. Показать все заявки")
    print("3. Найти заявку по номеру")
    print("4. Изменить статус заявки")
    print("5. Удалить заявку")
    print("6. Показать количество заявок по статусам")
    print("7. Выйти из программы")
    print()

def add_zayavka(spisok):
    print()
    print("Добавление новой заявки")
    
    while True:
        try:
            num = int(input("Введите номер заявки: "))
            if num in spisok:
                print("Ошибка: такой номер уже есть")
                continue
            break
        except:
            print("Ошибка: введите целое число")
    
    fio = input("Введите ФИО клиента: ")
    if fio == "":
        print("Ошибка: пустое поле")
        return
    
    tech = input("Введите тип техники: ")
    if tech == "":
        print("Ошибка: пустое поле")
        return
    
    problem = input("Введите описание проблемы: ")
    if problem == "":
        print("Ошибка: пустое поле")
        return
    
    print()
    print("Статусы: 1 - новая, 2 - в работе, 3 - готово")
    st = input("Выберите статус: ")
    if st == "1":
        status = "новая"
    elif st == "2":
        status = "в работе"
    elif st == "3":
        status = "готово"
    else:
        print("Ошибка: не тот выбор")
        return
    
    while True:
        try:
            price = float(input("Введите стоимость: "))
            if price < 0:
                print("Ошибка: отрицательная цена")
                continue
            break
        except:
            print("Ошибка: введите число")
    
    zayavka = {
        "номер": num,
        "фио": fio,
        "тип": tech,
        "описание": problem,
        "статус": status,
        "цена": price
    }
    
    spisok[num] = zayavka
    print("Заявка #" + str(num) + " добавлена")

def show_all(spisok):
    if not spisok:
        print()
        print("Нет заявок")
        return
    
    print()
    print("Все заявки")
    for num in spisok:
        z = spisok[num]
        print()
        print("Заявка #" + str(num))
        print("  Клиент: " + z['фио'])
        print("  Техника: " + z['тип'])
        print("  Проблема: " + z['описание'])
        print("  Статус: " + z['статус'])
        print("  Цена: " + str(z['цена']) + " руб.")
        print("---")

def find_zayavka(spisok):
    if not spisok:
        print()
        print("Нет заявок")
        return
    
    try:
        num = int(input("Введите номер: "))
        if num in spisok:
            z = spisok[num]
            print()
            print("Найдена заявка #" + str(num))
            print("  Клиент: " + z['фио'])
            print("  Техника: " + z['тип'])
            print("  Проблема: " + z['описание'])
            print("  Статус: " + z['статус'])
            print("  Цена: " + str(z['цена']) + " руб.")
        else:
            print("Заявка #" + str(num) + " не найдена")
    except:
        print("Ошибка: введите число")

def change_status(spisok):
    if not spisok:
        print()
        print("Нет заявок")
        return
    
    try:
        num = int(input("Введите номер: "))
        if num in spisok:
            print("Текущий статус: " + spisok[num]['статус'])
            print("1 - новая")
            print("2 - в работе")
            print("3 - готово")
            new_st = input("Выберите статус: ")
            
            if new_st == "1":
                spisok[num]['статус'] = "новая"
                print("Статус изменен")
            elif new_st == "2":
                spisok[num]['статус'] = "в работе"
                print("Статус изменен")
            elif new_st == "3":
                spisok[num]['статус'] = "готово"
                print("Статус изменен")
            else:
                print("Ошибка")
        else:
            print("Заявка не найдена")
    except:
        print("Ошибка")

def delete_zayavka(spisok):
    if not spisok:
        print()
        print("Нет заявок")
        return
    
    try:
        num = int(input("Введите номер: "))
        if num in spisok:
            confirm = input("Удалить? (да/нет): ")
            if confirm == "да":
                del spisok[num]
                print("Удалено")
            else:
                print("Отмена")
        else:
            print("Не найдено")
    except:
        print("Ошибка")

def show_stat(spisok):
    if not spisok:
        print()
        print("Нет заявок")
        return
    
    nov = 0
    work = 0
    ready = 0
    
    sum_nov = 0
    sum_work = 0
    sum_ready = 0
    
    for z in spisok.values():
        if z['статус'] == "новая":
            nov = nov + 1
            sum_nov = sum_nov + z['цена']
        elif z['статус'] == "в работе":
            work = work + 1
            sum_work = sum_work + z['цена']
        elif z['статус'] == "готово":
            ready = ready + 1
            sum_ready = sum_ready + z['цена']
    
    print()
    print("Статистика")
    print("Новые: " + str(nov) + " шт., сумма: " + str(sum_nov) + " руб.")
    print("В работе: " + str(work) + " шт., сумма: " + str(sum_work) + " руб.")
    print("Готово: " + str(ready) + " шт., сумма: " + str(sum_ready) + " руб.")
    print("Всего заявок: " + str(len(spisok)))

def main():
    requests = {}
    
    while True:
        menu()
        n = input("Выберите действие: ")
        
        if n == "1":
            add_zayavka(requests)
        elif n == "2":
            show_all(requests)
        elif n == "3":
            find_zayavka(requests)
        elif n == "4":
            change_status(requests)
        elif n == "5":
            delete_zayavka(requests)
        elif n == "6":
            show_stat(requests)
        elif n == "7":
            print()
            print("До свидания")
            break
        else:
            print("Ошибка: выберите от 1 до 7")

if __name__ == "__main__":
    main()
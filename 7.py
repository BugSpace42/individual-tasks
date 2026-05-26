import datetime

bank = {}

def new_acc_num():
    if len(bank) == 0:
        return "0001"
    nums = []
    for key in bank.keys():
        nums.append(int(key))
    last = max(nums)
    new = str(last + 1)
    while len(new) < 4:
        new = "0" + new
    return new

def create_acc():
    print("\nСоздание нового счета")
    name = input("Введите ФИО владельца: ")
    if name == "":
        print("Ошибка: ФИО не может быть пустым")
        return
    
    num = new_acc_num()
    bank[num] = {
        "name": name,
        "money": 0.0,
        "log": [str(datetime.datetime.now()) + ". Счет создан. Баланс: 0.00"]
    }
    print("Счет успешно создан. Номер счета: " + num)

def show_balance():
    print("\nПоказать баланс")
    num = input("Введите номер счета: ")
    if num not in bank:
        print("Ошибка: счет не найден!")
        return
    print("Владелец: " + bank[num]['name'])
    print("Баланс: " + str(bank[num]['money']) + " руб.")

def deposit():
    print("\nПополнение счета")
    num = input("Введите номер счета: ")
    if num not in bank:
        print("Ошибка: счет не найден")
        return
    
    try:
        summ = float(input("Введите сумму пополнения: "))
        if summ <= 0:
            print("Ошибка: сумма должна быть больше 0")
            return
    except:
        print("Ошибка: введите корректную сумму")
        return
    
    bank[num]["money"] = bank[num]["money"] + summ
    zapis = str(datetime.datetime.now()) + " | Пополнение: +" + str(summ) + " руб. Баланс: " + str(bank[num]["money"]) + " руб."
    bank[num]["log"].append(zapis)
    print("Счет пополнен на " + str(summ) + " руб. Текущий баланс: " + str(bank[num]["money"]) + " руб.")

def withdraw():
    print("\nСнятие денег")
    num = input("Введите номер счета: ")
    if num not in bank:
        print("Ошибка: счет не найден")
        return
    
    try:
        summ = float(input("Введите сумму снятия: "))
        if summ <= 0:
            print("Ошибка: сумма должна быть больше 0")
            return
        if summ > bank[num]["money"]:
            print("Ошибка: недостаточно средств на счете")
            return
    except:
        print("Ошибка: введите корректную сумму")
        return
    
    bank[num]["money"] = bank[num]["money"] - summ
    zapis = str(datetime.datetime.now()) + " | Снятие: -" + str(summ) + " руб. Баланс: " + str(bank[num]["money"]) + " руб."
    bank[num]["log"].append(zapis)
    print("Снято " + str(summ) + " руб. Текущий баланс: " + str(bank[num]["money"]) + " руб.")

def transfer():
    print("\nПеревод денег")
    from_num = input("Введите номер счета отправителя: ")
    if from_num not in bank:
        print("Ошибка: счет отправителя не найден")
        return
    
    to_num = input("Введите номер счета получателя: ")
    if to_num not in bank:
        print("Ошибка: счет получателя не найден")
        return
    
    if from_num == to_num:
        print("Ошибка: нельзя перевести деньги на тот же счет")
        return
    
    try:
        summ = float(input("Введите сумму перевода: "))
        if summ <= 0:
            print("Ошибка: сумма должна быть больше 0")
            return
        if summ > bank[from_num]["money"]:
            print("Ошибка: недостаточно средств на счете отправителя")
            return
    except:
        print("Ошибка: введите корректную сумму")
        return
    
    bank[from_num]["money"] = bank[from_num]["money"] - summ
    bank[to_num]["money"] = bank[to_num]["money"] + summ
    
    zapis_from = str(datetime.datetime.now()) + " | Перевод: -" + str(summ) + " руб. на счет " + to_num + ". Баланс: " + str(bank[from_num]["money"]) + " руб."
    bank[from_num]["log"].append(zapis_from)
    
    zapis_to = str(datetime.datetime.now()) + " | Поступление: +" + str(summ) + " руб. со счета " + from_num + ". Баланс: " + str(bank[to_num]["money"]) + " руб."
    bank[to_num]["log"].append(zapis_to)
    
    print("Перевод " + str(summ) + " руб. со счета " + from_num + " на счет " + to_num + " выполнен успешно!")

def show_history():
    print("\nИстория операций")
    num = input("Введите номер счета: ")
    if num not in bank:
        print("Ошибка: счет не найден!")
        return
    
    print("\nИстория операций для счета " + num + " (" + bank[num]['name'] + "):")
    if len(bank[num]["log"]) == 0:
        print("История операций пуста.")
    else:
        i = 1
        for zap in bank[num]["log"]:
            print(str(i) + ". " + zap)
            i = i + 1

def main():
    while True:
        print("Банковская система")
        print("1. Создать счет")
        print("2. Показать баланс")
        print("3. Пополнить счет")
        print("4. Снять деньги")
        print("5. Перевести деньги между счетами")
        print("6. Показать историю операций")
        print("7. Выйти")
        
        n = input("Выберите действие (1-7): ")
        
        if n == "1":
            create_acc()
        elif n == "2":
            show_balance()
        elif n == "3":
            deposit()
        elif n == "4":
            withdraw()
        elif n == "5":
            transfer()
        elif n == "6":
            show_history()
        elif n == "7":
            print("До свидания")
            break
        else:
            print("Ошибка: неверный выбор. Выберите действие от 1 до 7.")
        

if __name__ == "__main__":
    main()
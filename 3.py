def menu():
    print("\nЭЛЕКТРОННЫЙ ЖУРНАЛ ГРУППЫ\n")
    print("1. Добавить студента")
    print("2. Добавить оценку студенту")
    print("3. Показать список студентов")
    print("4. Показать оценки конкретного студента")
    print("5. Посчитать средний балл студента")
    print("6. Найти студента с самым высоким средним баллом")
    print("7. Показать студентов, у которых есть оценка 2")
    print("8. Выйти")


def add_student(data):
    print("\nДобавление студента")
    last = input("Фамилия: ").strip().capitalize()
    first = input("Имя: ").strip().capitalize()
    full = last + " " + first
    
    if full in data:
        print("Такой студент уже есть")
        return
    
    data[full] = {'last': last, 'first': first, 'grades': []}
    print("Студент добавлен")


def add_grade(data):
    print("\nДобавление оценки")
    show_list(data)
    
    if not data:
        return
    
    last = input("Фамилия: ").strip().capitalize()
    first = input("Имя: ").strip().capitalize()
    full = last + " " + first

    if full not in data:
        print("Студент не найден")
        return
    
    try:
        g = int(input("Оценка (2-5): ").strip())
        if g < 2 or g > 5:
            print("Оценка должна быть от 2 до 5")
            return
        data[full]['grades'].append(g)
        print("Оценка добавлена")
    except:
        print("Нужно ввести число")


def show_list(data):
    print("\nСписок студентов")
    if not data:
        print("Пусто")
        return
    
    i = 1
    for name, info in data.items():
        print(str(i) + ". " + name + " (оценок: " + str(len(info['grades'])) + ")")
        i += 1


def show_grades(data):
    print("\nОценки студента")
    show_list(data)
    
    if not data:
        return
    
    last = input("Фамилия: ").strip().capitalize()
    first = input("Имя: ").strip().capitalize()
    full = last + " " + first
    
    if full not in data:
        print("Студент не найден")
        return
    
    g = data[full]['grades']
    if not g:
        print("Нет оценок")
    else:
        print("Оценки: ", end="")
        for x in g:
            print(x, end=" ")
        print()


def average(grades):
    if not grades:
        return None
    return sum(grades) / len(grades)


def show_average(data):
    print("\nСредний балл")
    show_list(data)
    
    if not data:
        return
    
    last = input("Фамилия: ").strip().capitalize()
    first = input("Имя: ").strip().capitalize()
    full = last + " " + first
    
    if full not in data:
        print("Студент не найден")
        return
    
    avg = average(data[full]['grades'])
    if avg is None:
        print("Нет оценок для подсчета")
    else:
        print("Средний балл: " + str(round(avg, 2)))


def find_best(data):
    print("\nЛучший студент")
    
    if not data:
        print("Студентов нет")
        return
    
    best_name = None
    best_avg = -1
    
    for name, info in data.items():
        a = average(info['grades'])
        if a is not None and a > best_avg:
            best_avg = a
            best_name = name
    
    if best_name is None:
        print("Нет студентов с оценками")
    else:
        print("Лучший: " + best_name)
        print("Средний балл: " + str(round(best_avg, 2)))


def show_failures(data):
    print("\nСтуденты с двойками")
    
    if not data:
        print("Студентов нет")
        return
    
    bad = []
    for name, info in data.items():
        if 2 in info['grades']:
            bad.append(name)
    
    if not bad:
        print("Двоечников нет")
    else:
        print("Список:")
        for i in range(len(bad)):
            print(str(i+1) + ". " + bad[i])


def main():
    journal = {}
    
    while True:
        menu()
        choice = input("Выберите действие (1-8): ").strip()
        
        if choice == '1':
            add_student(journal)
        elif choice == '2':
            add_grade(journal)
        elif choice == '3':
            show_list(journal)
        elif choice == '4':
            show_grades(journal)
        elif choice == '5':
            show_average(journal)
        elif choice == '6':
            find_best(journal)
        elif choice == '7':
            show_failures(journal)
        elif choice == '8':
            print("До свидания")
            break
        else:
            print("Ошибка: выберите от 1 до 8")


if __name__ == "__main__":
    main()
def create_cinema_hall(rows=5, seats_per_row=6):
    hall = []
    for i in range(rows):
        row = []
        for j in range(seats_per_row):
            row.append(0)
        hall.append(row)
    return hall

def show_hall(hall):
    print("\nСхема кинозала (X - занято, 0 - свободно):")
    
    print("    ", end="")
    for i in range(len(hall[0])):
        print(f"{i+1:2}", end=" ")
    print()
    
    print("   ", end="")
    for i in range(len(hall[0])):
        print("---", end="")
    print()
    
    for i in range(len(hall)):
        print(f"{i+1:2} | ", end="")
        for j in range(len(hall[i])):
            print(hall[i][j], end=" ")
        print()
    print()

def get_seat_number(prompt, max_value):
    while True:
        try:
            num = int(input(prompt))
            if 1 <= num <= max_value:
                return num
            else:
                print(f"Ошибка: Введите число от 1 до {max_value}")
        except ValueError:
            print("Ошибка: Введите целое число")

def book_seat(hall):
    rows = len(hall)
    seats_per_row = len(hall[0])
    
    print("\nБронирование места")
    row = get_seat_number(f"Введите номер ряда (1-{rows}): ", rows)
    seat = get_seat_number(f"Введите номер места (1-{seats_per_row}): ", seats_per_row)
    
    if hall[row-1][seat-1] == 0:
        hall[row-1][seat-1] = 'X'
        print(f"Место {row} ряд, {seat} место успешно забронировано!")
    else:
        print(f"Ошибка: Место {row} ряд, {seat} место уже занято.")

def cancel_booking(hall):
    rows = len(hall)
    seats_per_row = len(hall[0])
    
    print("\nОтмена бронирования")
    row = get_seat_number(f"Введите номер ряда (1-{rows}): ", rows)
    seat = get_seat_number(f"Введите номер места (1-{seats_per_row}): ", seats_per_row)
    
    if hall[row-1][seat-1] == 'X':
        hall[row-1][seat-1] = 0
        print(f"Бронь на место {row} ряд, {seat} место успешно отменена!")
    else:
        print(f"Ошибка: Место {row} ряд, {seat} место и так свободно.")

def count_free_seats(hall):
    count = 0
    for i in range(len(hall)):
        for j in range(len(hall[i])):
            if hall[i][j] == 0:
                count = count + 1
    print(f"\nКоличество свободных мест: {count}")
    return count

def count_booked_seats(hall):
    count = 0
    for i in range(len(hall)):
        for j in range(len(hall[i])):
            if hall[i][j] == 'X':
                count = count + 1
    print(f"\nКоличество занятых мест: {count}")
    return count

def main():
    cinema_hall = create_cinema_hall()
    print("Добро пожаловать в систему бронирования кинозала")
    
    while True:
        print("\nСистема бронирования кинозала:")
        print("1. Показать схему зала")
        print("2. Забронировать место")
        print("3. Отменить бронь")
        print("4. Показать количество свободных мест")
        print("5. Показать количество занятых мест")
        print("6. Выйти")
        
        choice = input("Выберите действие (1-6): ")
        
        if choice == '1':
            show_hall(cinema_hall)
        elif choice == '2':
            book_seat(cinema_hall)
        elif choice == '3':
            cancel_booking(cinema_hall)
        elif choice == '4':
            count_free_seats(cinema_hall)
        elif choice == '5':
            count_booked_seats(cinema_hall)
        elif choice == '6':
            print("\nДо свидания")
            break
        else:
            print("Ошибка: Неверный выбор. Выберите число от 1 до 6.")

if __name__ == "__main__":
    main()
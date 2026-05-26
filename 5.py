def get_sales_for_week():
    days_of_week = ["понедельник", "вторник", "среда", "четверг", "пятница", "суббота", "воскресенье"]
    sales = []
    
    print("Введите сумму продаж за каждый день недели:")
    for day in days_of_week:
        while True:
            try:
                amount = float(input(f"{day}: "))
                if amount < 0:
                    print("Ошибка: сумма продаж не может быть отрицательной")
                    continue
                sales.append(amount)
                break
            except ValueError:
                print("Ошибка: введите число.")
    
    return sales, days_of_week

def total_sales(sales):
    return sum(sales)

def average_sales(sales):
    return sum(sales) / len(sales)

def max_sales_day(sales, days_of_week):
    max_value = max(sales)
    max_index = sales.index(max_value)
    return days_of_week[max_index], max_value

def min_sales_day(sales, days_of_week):
    min_value = min(sales)
    min_index = sales.index(min_value)
    return days_of_week[min_index], min_value

def days_above_average(sales, average):
    count = 0
    for sale in sales:
        if sale > average:
            count += 1
    return count

def check_plan(total):
    if total > 100000:
        return "план выполнен"
    else:
        return "план не выполнен"

def main():
    print("Анализ продаж магазина за неделю\n")
    
    sales, days_of_week = get_sales_for_week()
    total = total_sales(sales)
    average = average_sales(sales)
    max_day, max_amount = max_sales_day(sales, days_of_week)
    min_day, min_amount = min_sales_day(sales, days_of_week)
    above_avg_count = days_above_average(sales, average)
    plan_status = check_plan(total)
    
    print("Результаты анализа\n")
    print(f"Общая сумма продаж за неделю: {total:,.2f} руб.")
    print(f"Средняя сумма продаж за день: {average:,.2f} руб.")
    print(f"День с максимальной продажей: {max_day} ({max_amount:,.2f} руб.)")
    print(f"День с минимальной продажей: {min_day} ({min_amount:,.2f} руб.)")
    print(f"Количество дней с продажами выше среднего: {above_avg_count}")
    print(f"Итог: {plan_status}")
    
    print("\nДетализация по дням:")
    for i, day in enumerate(days_of_week):
        status = "выше среднего" if sales[i] > average else "ниже или равно среднему"
        print(f"{day}: {sales[i]:,.2f} руб. {status}")

if __name__ == "__main__":
    main()
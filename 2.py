import json
import os

class Product:
    def __init__(self, article, name, category, price, quantity):
        self.article = article
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity
    
    def to_dict(self):
        return {
            'article': self.article,
            'name': self.name,
            'category': self.category,
            'price': self.price,
            'quantity': self.quantity
        }
    
    def __str__(self):
        return f"Артикул: {self.article} | Название: {self.name} | Категория: {self.category} | Цена: {self.price} руб. | Количество: {self.quantity} шт."


class StoreDatabase:
    def __init__(self, filename='products.json'):
        self.filename = filename
        self.products = {}
        self.load_data()
    
    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as file:
                    data = json.load(file)
                    for article, product_data in data.items():
                        self.products[article] = Product(
                            product_data['article'],
                            product_data['name'],
                            product_data['category'],
                            product_data['price'],
                            product_data['quantity']
                        )
            except:
                print("Ошибка при загрузке данных. Создана пустая база.")
                self.products = {}
    
    def save_data(self):
        data = {article: product.to_dict() for article, product in self.products.items()}
        with open(self.filename, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
    
    def add_product(self, article, name, category, price, quantity):
        if article in self.products:
            print(f"Ошибка: Товар с артикулом {article} уже существует!")
            return False
        
        if price < 0:
            print("Ошибка: Цена не может быть отрицательной!")
            return False
        
        if quantity < 0:
            print("Ошибка: Количество не может быть отрицательным!")
            return False
        
        self.products[article] = Product(article, name, category, price, quantity)
        self.save_data()
        print(f"Товар '{name}' успешно добавлен!")
        return True
    
    def show_all_products(self):
        if not self.products:
            print("База товаров пуста.")
            return
        
        print("Список всех товаров:")
        for product in self.products.values():
            print(product)
    
    def find_product_by_name(self, name):
        found_products = []
        search_name = name.lower()
        
        for product in self.products.values():
            if search_name in product.name.lower():
                found_products.append(product)
        
        if not found_products:
            print(f"Товары с названием, содержащим '{name}', не найдены.")
            return []
        
        print(f"\nНайдено {len(found_products)} товаров:")
        for product in found_products:
            print(product)
        
        return found_products
    
    def change_price(self, article, new_price):
        if article not in self.products:
            print(f"Ошибка: Товар с артикулом {article} не найден!")
            return False
        
        if new_price < 0:
            print("Ошибка: Цена не может быть отрицательной!")
            return False
        
        old_price = self.products[article].price
        self.products[article].price = new_price
        self.save_data()
        print(f"Цена товара '{self.products[article].name}' изменена с {old_price} руб. на {new_price} руб.")
        return True
    
    def change_quantity(self, article, new_quantity):
        if article not in self.products:
            print(f"Ошибка: Товар с артикулом {article} не найден!")
            return False
        
        if new_quantity < 0:
            print("Ошибка: Количество не может быть отрицательным!")
            return False
        
        old_quantity = self.products[article].quantity
        self.products[article].quantity = new_quantity
        self.save_data()
        print(f"Количество товара '{self.products[article].name}' изменено с {old_quantity} шт. на {new_quantity} шт.")
        return True
    
    def delete_product(self, article):
        if article not in self.products:
            print(f"Ошибка: Товар с артикулом {article} не найден!")
            return False
        
        product_name = self.products[article].name
        del self.products[article]
        self.save_data()
        print(f"Товар '{product_name}' успешно удален!")
        return True
    
    def get_total_value(self):
        if not self.products:
            print("База товаров пуста. Общая стоимость: 0 руб.")
            return 0
        
        total = 0
        for product in self.products.values():
            total += product.price * product.quantity
        
        print(f"\nОбщая стоимость всех товаров на складе: {total:.2f} руб.")
        return total
    
    def show_low_stock_products(self, threshold=5):
        low_stock = []
        for product in self.products.values():
            if product.quantity < threshold:
                low_stock.append(product)
        
        if not low_stock:
            print(f"Нет товаров с количеством меньше {threshold} шт.")
            return []
        
        print(f"Товары с количеством меньше {threshold} шт.:")
        for product in low_stock:
            print(f"{product} - Осталось всего {product.quantity} шт.")
        return low_stock


def menu():
    print("Мини-база товаров магазина")
    print("1. Добавить товар")
    print("2. Показать все товары")
    print("3. Найти товар по названию")
    print("4. Изменить цену товара")
    print("5. Изменить количество товара")
    print("6. Удалить товар")
    print("7. Посчитать общую стоимость всех товаров")
    print("8. Показать товары, которых осталось меньше 5 штук")
    print("9. Выход")

def main():
    db = StoreDatabase()
    
    while True:
        menu()
        choice = input("Выберите действие (1-9): ").strip()
        
        if choice == '1':
            print("\nДобавление товара")
            try:
                article = input("Введите артикул: ").strip()
                if not article:
                    print("Артикул не может быть пустым")
                    continue
                
                name = input("Введите название товара: ").strip()
                if not name:
                    print("Название не может быть пустым")
                    continue
                
                category = input("Введите категорию товара: ").strip()
                if not category:
                    print("Категория не может быть пустой")
                    continue
                
                price = float(input("Введите цену товара: "))
                quantity = int(input("Введите количество товара: "))
                
                db.add_product(article, name, category, price, quantity)
            except ValueError:
                print("Ошибка: Цена должна быть вещественным числом, количество - целым числом")
        
        elif choice == '2':
            db.show_all_products()
        
        elif choice == '3':
            print("\nПоиск товара по названию")
            name = input("Введите название товара (или его часть): ").strip()
            if name:
                db.find_product_by_name(name)
            else:
                print("Название не может быть пустым")
        
        elif choice == '4':
            print("\nnИзменение цены товара")
            article = input("Введите артикул товара: ").strip()
            if article:
                try:
                    new_price = float(input("Введите новую цену: "))
                    db.change_price(article, new_price)
                except ValueError:
                    print("Ошибка: Цена должна быть числом")
            else:
                print("Артикул не может быть пустым")
        
        elif choice == '5':
            print("\nИзменение количества товара")
            article = input("Введите артикул товара: ").strip()
            if article:
                try:
                    new_quantity = int(input("Введите новое количество: "))
                    db.change_quantity(article, new_quantity)
                except ValueError:
                    print("Ошибка: Количество должно быть целым числом")
            else:
                print("Артикул не может быть пустым")
        
        elif choice == '6':
            print("\nУдаление товара")
            article = input("Введите артикул товара для удаления: ").strip()
            if article:
                db.delete_product(article)
            else:
                print("Артикул не может быть пустым")
        
        elif choice == '7':
            db.get_total_value()
        
        elif choice == '8':
            db.show_low_stock_products(5)
        
        elif choice == '9':
            print("До свидания")
            break
        
        else:
            print("Ошибка: Неверный выбор. Выберите число от 1 до 9.")

if __name__ == "__main__":
    main()
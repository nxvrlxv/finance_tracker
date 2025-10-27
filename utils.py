from models import Manager
from models import Transaction
import matplotlib.pyplot as plt
import json

#manager = Manager()
def menu():
    print("=== Добро пожаловать в финансовый помощник! ====\n" \
            "Выберите действие:\n" \
            "1 --- Меню транзакций\n" \
            "2 --- Посмотреть все категории\n" \
            "3 --- Экспорт\n" \
            "4 --- Аналитика" \
            )
    choice = input().strip()
    return choice

def transes(manager):
    print("Выберите функцию:\n" \
    "1 --- Добавить транзакцию\n" \
    "2 --- Посмотреть все транзакции\n" \
    "3 --- Стоимость всех транзакций")
    choice = input().strip()
    
    if choice == "1":
        category = input("Выберите категорию транзакции категорию транзакции: ")
        try:
            amount = int(input("Введите сумму: "))
        except ValueError:
            input("Ошибка: некорректная сумма. Нажмите Enter, чтобы попробовать снова")
            return transes(manager)
            
        transaction = Transaction(amount, category)
        manager.add_transaction(transaction)
        print("трата успешно добавлена.")
        return True
    if choice == '2':
        all_transactions = manager.get_all_transactions()
        if all_transactions == []:
            print("Сначала добавьте траты, чтобы их посмотреть")
        else:
            for t in all_transactions:
                print(f"Категория: {t.category}")
                print(f"Сумма: {t.amount}")
                print(f"Дата добавления: {t.date_of_creation}")
            input("Нажмите Enter, чтобы перейти в меню")
    if choice == "3":
        all_amount = manager.get_all_expences()
        print(f"Всего потрачено: {all_amount}")
        input("Нажмите Enter, чтобы перейти в меню")
def analytics(manager):
    print("===Раздел Аналитики===\n" \
    "1 --- Круговая диаграмма по категориям \n" \
    "2 --- Стобчатая диаграмма по категориям \n" \
    "3 --- soon...")
    choice = input().strip()
    stats = manager.get_statistics()
    categories = list(stats.keys())
    values = list(stats.values())
    if choice == '1':
        plt.figure(figsize=(6,6))
        plt.pie(values, labels=categories, autopct='%1.1f%%', startangle=140)
        plt.title("Структура расходов по категориям")
        plt.show()
    if choice == '2':
        plt.figure(figsize=(8,5))
        plt.bar(categories, values)
        plt.title("Расходы по категориям")
        plt.xlabel("Категории")
        plt.ylabel("Сумма расходов")
        plt.show()

def save_to_json(filename: str, data: dict):
    filename += ".json"
    try:
        with open(filename, 'w', encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
        return True
    except:
        return False


if __name__ == "__main__":
    transes()
    
from models import Transaction, Manager
from utils import menu, save_to_json, transes, analytics
from storage import engine, Base



def main():
    manager = Manager()
    Base.metadata.create_all(bind=engine)
    while True:
        choice = menu()
        if choice == '1':
            transes(manager)
        if choice == "2":
            all_categories = manager.get_all_categories()
            print("Все написанные категории:")
            for category in all_categories:
                print(f"{category}")
            input("Нажмите Enter, чтобы вернуться в меню")
        if choice == "3":
            filename = input("Введите имя файла: ")
            save_to_json(filename, manager.get_statistics())
            if save_to_json(filename, manager.get_statistics()):
                print("Данные успешно сохранены.")
                input("Нажмите Enter, чтобы перейти в меню.")
            else:
                print("Упс( Что то пошло не так.")
                input("Нажмите Enter, чтобы перейти в меню.")
        if choice == '4':
            analytics(manager)
            input("Нажмите Enter, чтобы перейти в меню.")
        
    

if __name__ == "__main__":
   main()
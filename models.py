import matplotlib.pyplot as plt
import datetime
from storage import add_transaction, create_user, watch_all_transactions


class Transaction:
    #id_counter = 1
    def __init__(self, amount, category):
        # self.transact_id = Transaction.id_counter
        #Transaction.id_counter += 1
        self.amount = amount
        self.category = category
        #self.type = type_
        self.date = datetime.datetime.now()
    

class Manager:
    # def __init__(self):
    #     self.transactions = []
    
    def add_transaction(self, transaction: Transaction):
        add_transaction(transaction)
    
    def delete_transaction(self, id: int):
        for trans in self.transactions:
            if trans.transact_id == id:
                self.transactions.remove(trans)
                break
        print("Транзакция успешно удалена")
        input("Чтобы вернуться в меню, нажмите Enter.")
    
    # def change_transaction(self, id: int):
    #     for trans in self.transactions:
    #         if trans.transact_id == id:

    def get_statistics(self):
        transactions = {}
        trans = watch_all_transactions()
        for i in trans:
            transactions[i.category] = transactions.get(i.category, 0) + i.amount
        return transactions

    def get_all_transactions(self):
        transations = watch_all_transactions()
        return transations
    
    def get_all_categories(self):
        result = [] 
        transactions = watch_all_transactions()
        for i in transactions:
            result.append(i.category)
        return result
    def get_all_expences(self):
        transact = watch_all_transactions()
        result = []
        for i in transact:
            result.append(i.amount)
        return sum(result)
    
import matplotlib.pyplot as plt


class Transaction:
    id_counter = 1
    def __init__(self, amount, category):
        self.transact_id = Transaction.id_counter
        Transaction.id_counter += 1
        self.amount = amount
        self.category = category
        #self.type = type_
        #self.date = date
    

class Manager:
    def __init__(self):
        self.transactions = []
    
    def add_transaction(self, transaction: Transaction):
        self.transactions.append(transaction)
    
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
        for i in self.transactions:
            transactions[i.category] = transactions.get(i.category, 0) + i.amount
        return transactions

    def get_all_transactions(self):
        return self.transactions
    
    def get_all_categories(self):
        result = [] 
        for i in self.transactions:
            result.append(i.category)
        return result
    def get_all_expences(self):
        result = []
        for i in self.transactions:
            result.append(i.amount)
        return sum(result)
    
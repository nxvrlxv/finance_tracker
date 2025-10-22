import matplotlib.pyplot as plt


class Transaction:
    id_counter = 1
    def __init__(self, amount, category):
        self.transact_id = id_counter
        id_counter += 1
        self.amount = amount
        self.category = category
        #self.type = type_
        #self.date = date
    

class Manager:
    def __init__(self):
        self.transactions = []
    
    def add_transaction(self, transaction: Transaction):
        self.transactions.append(transaction)
    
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
    
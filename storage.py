from sqlalchemy import create_engine, Column, Integer, String, Boolean, Date, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

engine = create_engine('sqlite:///sqlite3.db')
Base = declarative_base()

default_categories = ['фастфуд', 'транспорт', 'развлечения', 'одежда и обувь', 'супермарткеты', 'переводы']

class User(Base):
    __tablename__ = 'users'

    email = Column(String, primary_key=True)
    username = Column(String)
    password = Column(Integer)

    transactions = relationship("Transactions", back_populates="user")
    category = relationship("Category", back_populates="user")

class Transactions(Base):
    __tablename__ = 'transactions'

    id = Column(Integer, primary_key=True, autoincrement=True)
    category_id = Column(Integer, ForeignKey("categories.id"))
    user_id = Column(String, ForeignKey("users.email"))
    amount = Column(Integer)
    date_of_creation = Column(Date)

    user = relationship("User", back_populates="transactions")
    category = relationship("Category", back_populates="transactions")
    

class Category(Base):
    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    is_default = Column(Boolean, default=False)
    user_id = Column(String, ForeignKey("users.email"), nullable=True)

    user = relationship("User", back_populates="category")
    transactions = relationship("Transactions", back_populates= "category")


#Base.metadata.create_all(bind=engine)

Session = sessionmaker(bind=engine)
session = Session()

def create_user(username, email, password):
    passwd = hash(password)
    user = User(email= email, username= username, password=passwd)
    session.add(user)
    try:
        session.commit()
        print("Пользователь успешно добавлен")
    except:
        session.rollback()
        print("Ошибка: не удалось добавить пользователя")
    # finally:
    #     session.close()

def add_transaction(transaction):
    transact = Transactions(category=transaction.category, amount=transaction.amount, date_of_creation=transaction.date)
    session.add(transact)
    try:
        session.commit()
        print("Транзакция успешно добавлена")
    except:
        session.rollback()
        print("Ошибка: не удалось добавить транзакцию")

def watch_all_transactions():
    transactions = session.query(Transactions).all()
    return transactions


if __name__ == "__main__":
    user = User(email="test@mail.com", username="Alex", password=1234)
    cat = Category(name="Еда", is_default=True, user=user)
    tx = Transactions(amount=500, category=cat, user=user)
    print(tx.category.name)  
    print(user.transactions)  

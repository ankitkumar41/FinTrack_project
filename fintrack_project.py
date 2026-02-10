from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

# ---------------- DATABASE CONNECTION ----------------
engine = create_engine("sqlite:///fintrack.db")
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

# ---------------- TABLES / MODELS ----------------
class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True)
    name = Column(String)

    expenses = relationship("Expense", back_populates="category")

class Expense(Base):
    __tablename__ = "expenses"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    amount = Column(Float)
    date = Column(String)
    category_id = Column(Integer, ForeignKey("categories.id"))

    category = relationship("Category", back_populates="expenses")

class Budget(Base):
    __tablename__ = "budgets"
    id = Column(Integer, primary_key=True)
    month = Column(String)
    limit = Column(Float)

Base.metadata.create_all(engine)

# ---------------- FUNCTIONS ----------------
def add_category():
    name = input("Category name: ")
    session.add(Category(name=name))
    session.commit()
    print("Category added")

def add_expense():
    title = input("Expense title: ")
    amount = float(input("Amount: "))
    date = input("Date (YYYY-MM-DD): ")
    category_id = int(input("Category ID: "))

    session.add(Expense(
        title=title,
        amount=amount,
        date=date,
        category_id=category_id
    ))
    session.commit()
    print("Expense added")

def update_expense():
    eid = int(input("Expense ID: "))
    expense = session.query(Expense).filter(Expense.id == eid).first()

    if expense:
        expense.amount = float(input("New amount: "))
        session.commit()
        print("Expense updated")
    else:
        print("Expense not found")

def delete_expense():
    eid = int(input("Expense ID: "))
    expense = session.query(Expense).filter(Expense.id == eid).first()

    if expense:
        session.delete(expense)
        session.commit()
        print("Expense deleted")
    else:
        print("Expense not found")

def set_budget():
    month = input("Month (YYYY-MM): ")
    limit = float(input("Monthly limit: "))

    session.add(Budget(month=month, limit=limit))
    session.commit()
    print("Budget set")

def check_budget():
    month = input("Month (YYYY-MM): ")
    total = 0

    expenses = session.query(Expense).filter(
        Expense.date.like(f"{month}%")
    ).all()

    for e in expenses:
        total += e.amount

    budget = session.query(Budget).filter(Budget.month == month).first()

    print("Total spent:", total)

    if budget and total > budget.limit:
        print("Budget exceeded")
    else:
        print("Within budget")

# ---------------- MENU ----------------
while True:
    print("""
------ FinTrack Pro ------
1. Add Category
2. Add Expense
3. Update Expense
4. Delete Expense
5. Set Budget
6. Check Budget
0. Exit
""")

    choice = input("Enter choice: ")

    if choice == "1":
        add_category()
    elif choice == "2":
        add_expense()
    elif choice == "3":
        update_expense()
    elif choice == "4":
        delete_expense()
    elif choice == "5":
        set_budget()
    elif choice == "6":
        check_budget()
    elif choice == "0":
        print("Exiting FinTrack Pro")
        break
    else:
        print("Invalid choice")

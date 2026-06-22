import sqlite3

conn = sqlite3.connect("expense.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    amount REAL
)
""")

conn.commit()


def add_expense():
    title = input("Expense Title: ")
    amount = float(input("Amount: "))

    cursor.execute(
        "INSERT INTO expenses(title, amount) VALUES (?, ?)",
        (title, amount)
    )

    conn.commit()
    print("Expense Added Successfully!")


def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    data = cursor.fetchall()

    print("\n--- Expenses ---")
    for row in data:
        print(row)


def total_expense():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]

    if total is None:
        total = 0

    print(f"\nTotal Expense: {total} Tk")


while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expense()

    elif choice == "4":
        print("Good Bye!")
        break

    else:
        print("Invalid Choice")

conn.close()
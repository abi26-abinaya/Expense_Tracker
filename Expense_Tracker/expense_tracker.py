import sqlite3

# Connect to database
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    category TEXT,
    amount REAL,
    description TEXT
)
""")
conn.commit()


# Add Expense
def add_expense():
    date = input("Enter Date (YYYY-MM-DD): ")
    category = input("Enter Category: ")
    amount = float(input("Enter Amount: "))
    description = input("Enter Description: ")

    cursor.execute("""
    INSERT INTO expenses(date, category, amount, description)
    VALUES (?, ?, ?, ?)
    """, (date, category, amount, description))

    conn.commit()
    print("Expense Added Successfully!\n")


# View Expenses
def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    if not rows:
        print("No Expenses Found.\n")
        return

    print("\nExpenses:")
    print("-" * 60)

    for row in rows:
        print(
            f"ID:{row[0]} | Date:{row[1]} | Category:{row[2]} | Amount:{row[3]} | Description:{row[4]}"
        )

    print("-" * 60)


# Update Expense
def update_expense():
    expense_id = int(input("Enter Expense ID to Update: "))

    new_amount = float(input("Enter New Amount: "))
    new_description = input("Enter New Description: ")

    cursor.execute("""
    UPDATE expenses
    SET amount=?, description=?
    WHERE id=?
    """, (new_amount, new_description, expense_id))

    conn.commit()
    print("Expense Updated Successfully!\n")


# Delete Expense
def delete_expense():
    expense_id = int(input("Enter Expense ID to Delete: "))

    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()

    print("Expense Deleted Successfully!\n")


# Category Report
def category_report():
    cursor.execute("""
    SELECT category, SUM(amount)
    FROM expenses
    GROUP BY category
    """)

    rows = cursor.fetchall()

    print("\nCategory Wise Report")
    print("-" * 30)

    for row in rows:
        print(f"{row[0]} : ₹{row[1]}")

    print("-" * 30)


# Monthly Report
def monthly_report():
    month = input("Enter Month (YYYY-MM): ")

    cursor.execute("""
    SELECT SUM(amount)
    FROM expenses
    WHERE date LIKE ?
    """, (month + "%",))

    total = cursor.fetchone()[0]

    if total is None:
        total = 0

    print(f"\nTotal Expense for {month}: ₹{total}\n")


# Search Expenses
def search_expense():
    category = input("Enter Category to Search: ")

    cursor.execute("""
    SELECT * FROM expenses
    WHERE category=?
    """, (category,))

    rows = cursor.fetchall()

    if not rows:
        print("No Records Found.\n")
        return

    print("\nSearch Results")
    print("-" * 50)

    for row in rows:
        print(row)

    print("-" * 50)


# Main Menu
while True:
    print("""
======== Smart Expense Tracker ========

1. Add Expense
2. View Expenses
3. Update Expense
4. Delete Expense
5. Category Report
6. Monthly Report
7. Search Expense
8. Exit

======================================
""")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        update_expense()

    elif choice == "4":
        delete_expense()

    elif choice == "5":
        category_report()

    elif choice == "6":
        monthly_report()

    elif choice == "7":
        search_expense()

    elif choice == "8":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")

conn.close()
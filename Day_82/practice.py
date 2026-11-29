import sqlite3


# Connect to database
connection = sqlite3.connect("bank.db")
cursor = connection.cursor()


# Challenge 1 & 2: Create accounts table
cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    balance REAL NOT NULL
)
""")

connection.commit()


# Challenge 3: Insert two accounts
cursor.execute("SELECT COUNT(*) FROM accounts")
account_count = cursor.fetchone()[0]

if account_count == 0:
    cursor.executemany(
        "INSERT INTO accounts (name, balance) VALUES (?, ?)",
        [
            ("Lalitendra", 5000),
            ("Rahul", 3000)
        ]
    )

    connection.commit()
    print("Two accounts created successfully!")


# Challenge 4, 5 & 6: Transfer money using transactions
def transfer_money(sender_id, receiver_id, amount):

    try:
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        # Check sender balance
        cursor.execute(
            "SELECT balance FROM accounts WHERE id = ?",
            (sender_id,)
        )

        sender = cursor.fetchone()

        if sender is None:
            raise ValueError("Sender account not found.")

        if sender[0] < amount:
            raise ValueError("Insufficient balance.")

        # Check receiver account
        cursor.execute(
            "SELECT id FROM accounts WHERE id = ?",
            (receiver_id,)
        )

        receiver = cursor.fetchone()

        if receiver is None:
            raise ValueError("Receiver account not found.")

        # Deduct money
        cursor.execute(
            "UPDATE accounts SET balance = balance - ? WHERE id = ?",
            (amount, sender_id)
        )

        # Add money
        cursor.execute(
            "UPDATE accounts SET balance = balance + ? WHERE id = ?",
            (amount, receiver_id)
        )

        connection.commit()

        print(f"Transfer of Rs.{amount} successful!")

    except (sqlite3.Error, ValueError) as error:
        connection.rollback()
        print("Transaction failed:", error)


# Challenge 7: Display all account balances
def display_accounts():

    cursor.execute("SELECT * FROM accounts")

    records = cursor.fetchall()

    print("\nBank Account Details")

    for record in records:
        print(record)


# Challenge 8: Demonstrate try-except-finally
def database_test():

    try:
        cursor.execute("SELECT COUNT(*) FROM accounts")
        print("\nTotal accounts:", cursor.fetchone()[0])

    except sqlite3.Error as error:
        print("Database error:", error)

    finally:
        print("Database operation completed.")


# Challenge 9: Context manager example
def context_manager_example():

    with sqlite3.connect("bank.db") as db:

        db_cursor = db.cursor()

        db_cursor.execute(
            "SELECT name, balance FROM accounts"
        )

        print("\nAccounts using context manager:")

        for account in db_cursor.fetchall():
            print(account)


# Challenge 10: Mini Bank Account Management System
def bank_management_system():

    while True:

        print("\nBank Management System")
        print("1. View Accounts")
        print("2. Transfer Money")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_accounts()

        elif choice == "2":

            try:
                sender_id = int(input("Enter sender ID: "))
                receiver_id = int(input("Enter receiver ID: "))
                amount = float(input("Enter transfer amount: "))

                transfer_money(
                    sender_id,
                    receiver_id,
                    amount
                )

            except ValueError:
                print("Please enter valid numeric values.")

        elif choice == "3":
            print("Thank you for using our bank system!")
            break

        else:
            print("Invalid choice. Try again.")


# Run all demonstrations
display_accounts()

transfer_money(1, 2, 500)

display_accounts()

database_test()

context_manager_example()

bank_management_system()


# Close database connection
cursor.close()
connection.close()

print("\nDatabase connection closed.")

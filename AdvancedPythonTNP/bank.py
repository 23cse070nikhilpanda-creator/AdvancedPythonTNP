def create_password():
    return input("Create your password: ")


def login(set_password):
    print("\n--- Login Required ---")
    login_password = input("Enter your password to continue: ")
    if login_password != set_password:
        print("Incorrect password. Access denied.")
        return False
    print("Login successful!")
    return True


def deposit(balance, transactions):
    amount = int(input("Enter deposit amount: "))
    if amount > 0:
        balance += amount
        transactions.append(amount)
        print(amount, "deposited successfully.")
    else:
        print("Invalid amount. Please enter a positive number.")
    return balance


def withdraw(balance, transactions):
    amount = int(input("Enter withdrawal amount: "))
    if 0 < amount <= balance:
        balance -= amount
        transactions.append(-amount)
        print(amount, "withdrawn successfully.")
    else:
        print("Invalid amount.")
    return balance


def check_balance(balance):
    print("Current balance:", balance)


def view_transactions(transactions):
    if transactions:
        print("Transaction History:")
        for transaction in transactions:
            print(transaction)
    else:
        print("No transactions yet.")


def menu():
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. View Transactions")
    print("5. Exit")
    return input("Choose an option (1-5): ")


def main():
    set_password = create_password()

    if not login(set_password):
        return

    balance = 0
    transactions = []

    while True:
        choice = menu()

        if choice == '1':
            balance = deposit(balance, transactions)

        elif choice == '2':
            balance = withdraw(balance, transactions)

        elif choice == '3':
            check_balance(balance)

        elif choice == '4':
            view_transactions(transactions)

        elif choice == '5':
            print("Exiting the system.")
            break

        else:
            print("Invalid choice. Please select a valid option.")


main()

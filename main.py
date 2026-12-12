import mysql.connector

from services.bank import Bank


def _prompt_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def _prompt_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def main():
    print("================================")
    print("       SMART BANKING SYSTEM")
    print("================================")

    try:
        bank = Bank("SmartBank")
    except (mysql.connector.Error, ValueError) as exc:
        print(f"Database connection failed: {exc}")
        print("Check your MySQL server and .env settings (DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME).")
        return

    while True:
        print(f"\n====== {bank.bank_name.upper()} ======")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Account Details")
        print("6. Transaction History")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            acc_no = _prompt_int("Enter your account number: ")
            name = input("Enter your name: ").strip()
            balance = _prompt_float("Enter your starting balance: ")
            email = input("Enter your email: ").strip()
            phone = input("Enter your phone: ").strip()
            address = input("Enter your address: ").strip()
            bank.create_account(acc_no, name, email, phone, address, balance)

        elif choice == "2":
            acc_no = _prompt_int("Account Number: ")
            amount = _prompt_float("Deposit Amount: ")
            bank.deposit(acc_no, amount)

        elif choice == "3":
            acc_no = _prompt_int("Account Number: ")
            amount = _prompt_float("Withdrawal Amount: ")
            bank.withdraw(acc_no, amount)

        elif choice == "4":
            acc_no = _prompt_int("Account Number: ")
            bank.check_balance(acc_no)

        elif choice == "5":
            acc_no = _prompt_int("Account Number: ")
            bank.account_details(acc_no)

        elif choice == "6":
            acc_no = _prompt_int("Account Number: ")
            bank.transaction_history(acc_no)

        elif choice == "7":
            print(f"Thank you for using {bank.bank_name}!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
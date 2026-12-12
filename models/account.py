class Account:
    """Represents a bank account linked to a Customer."""

    def __init__(self, acc_no, customer, balance=0.0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.__acc_no = acc_no
        self.__customer = customer
        self.__balance = float(balance)

    def get_account_number(self):
        return self.__acc_no

    def get_customer(self):
        return self.__customer

    def deposit(self, amount):
        if amount <= 0:
            print("Enter a valid deposit amount.")
            return False
        self.__balance += amount
        print(f"Amount deposited: {amount:.2f}")
        print(f"Available balance: {self.__balance:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid withdrawal amount.")
            return False
        if self.__balance < amount:
            print("Insufficient balance.")
            return False
        self.__balance -= amount
        print(f"Amount withdrawn: {amount:.2f}")
        print(f"Available balance: {self.__balance:.2f}")
        return True

    def check_balance(self):
        return self.__balance

    def account_details(self):
        print(f"Account Number: {self.__acc_no}")
        print(f"Account Holder: {self.__customer.get_name()}")
        print(f"Balance: {self.__balance:.2f}")
        self.__customer.customer_details()
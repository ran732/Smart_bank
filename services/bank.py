from database.db import Database
from models.account import Account
from models.customer import Customer
from models.transaction import Transaction


class Bank:
    """Manages customer accounts and coordinates MySQL-backed operations."""

    def __init__(self, bank_name, db=None):
        self.bank_name = bank_name
        self.db = db or Database()
        self.db.init_db()
        self.transactions = Transaction(self.db)

    def _fetch_account(self, cursor, acc_no, for_update=False):
        query = (
            "SELECT a.acc_no, a.balance, c.customer_id, c.name, c.email, c.phone, c.address "
            "FROM accounts a "
            "JOIN customers c ON a.customer_id = c.customer_id "
            "WHERE a.acc_no = %s"
        )
        if for_update:
            query += " FOR UPDATE"
        cursor.execute(query, (acc_no,))
        row = cursor.fetchone()
        if row is None:
            print("Account not found.")
            return None

        acc_num, balance, customer_id, name, email, phone, address = row
        customer = Customer(customer_id, name, email, phone, address)
        return Account(acc_num, customer, balance)

    def _get_account(self, acc_no):
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            account = self._fetch_account(cursor, acc_no)
            cursor.close()
            return account

    def create_account(self, acc_no, name, email, phone, address, initial_balance=0.0):
        if initial_balance < 0:
            print("Initial balance cannot be negative.")
            return False

        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute("SELECT 1 FROM accounts WHERE acc_no = %s", (acc_no,))
                if cursor.fetchone() is not None:
                    print("Account already exists.")
                    return False

                cursor.execute(
                    "INSERT INTO customers (name, email, phone, address) VALUES (%s, %s, %s, %s)",
                    (name, email, phone, address),
                )
                customer_id = cursor.lastrowid

                cursor.execute(
                    "INSERT INTO accounts (acc_no, customer_id, balance) VALUES (%s, %s, %s)",
                    (acc_no, customer_id, float(initial_balance)),
                )

                if initial_balance > 0:
                    self.transactions.add_transaction(
                        acc_no, "Initial Deposit", initial_balance, cursor=cursor
                    )

                conn.commit()
                print("Account registered successfully.")
                return True
            except Exception:
                conn.rollback()
                raise
            finally:
                cursor.close()

    def _apply_balance_change(self, acc_no, amount, tx_type):
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            try:
                account = self._fetch_account(cursor, acc_no, for_update=True)
                if account is None:
                    return

                succeeded = (
                    account.deposit(amount)
                    if tx_type == "Deposit"
                    else account.withdraw(amount)
                )
                if not succeeded:
                    return

                cursor.execute(
                    "UPDATE accounts SET balance = %s WHERE acc_no = %s",
                    (account.check_balance(), acc_no),
                )
                self.transactions.add_transaction(acc_no, tx_type, amount, cursor=cursor)
                conn.commit()
            except Exception:
                conn.rollback()
                raise
            finally:
                cursor.close()

    def deposit(self, acc_no, amount):
        self._apply_balance_change(acc_no, amount, "Deposit")

    def withdraw(self, acc_no, amount):
        self._apply_balance_change(acc_no, amount, "Withdrawal")

    def check_balance(self, acc_no):
        account = self._get_account(acc_no)
        if account:
            print(f"Available Balance: {account.check_balance():.2f}")

    def account_details(self, acc_no):
        account = self._get_account(acc_no)
        if account:
            account.account_details()

    def transaction_history(self, acc_no):
        if self._get_account(acc_no):
            self.transactions.show_history(acc_no)

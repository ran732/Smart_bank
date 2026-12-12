class Transaction:
    """Stores and displays MySQL-backed transaction records across accounts."""

    def __init__(self, db):
        self.db = db

    def add_transaction(self, acc_no, transaction_type, amount, cursor=None):
        query = (
            "INSERT INTO transactions (acc_no, transaction_type, amount) "
            "VALUES (%s, %s, %s)"
        )
        params = (acc_no, transaction_type, float(amount))

        if cursor is not None:
            cursor.execute(query, params)
            return

        with self.db.get_connection() as conn:
            local_cursor = conn.cursor()
            local_cursor.execute(query, params)
            conn.commit()
            local_cursor.close()

    def show_history(self, acc_no):
        query = (
            "SELECT transaction_type, amount, created_at "
            "FROM transactions "
            "WHERE acc_no = %s "
            "ORDER BY created_at ASC, transaction_id ASC"
        )
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, (acc_no,))
            records = cursor.fetchall()
            cursor.close()

        if not records:
            print("No transactions found for this account.")
            return

        for tx_type, amount, created_at in records:
            print("----------------------")
            print(f"Transaction: {tx_type}")
            print(f"Amount: {float(amount):.2f}")
            print(f"Date: {created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            print("----------------------")


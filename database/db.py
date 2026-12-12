from contextlib import contextmanager

import mysql.connector
from decouple import config


class Database:
    """Manages MySQL connections and schema initialization for SmartBank."""

    def __init__(self):
        self.host = config("DB_HOST", default="localhost")
        self.port = config("DB_PORT", default=3306, cast=int)
        self.user = config("DB_USER", default="root")
        self.password = config("DB_PASSWORD", default="")
        self.database = config("DB_NAME", default="smartbank")

    def init_db(self):
        """Create the target database and required tables if they do not exist."""
        safe_db = self.database.replace("`", "``")
        with mysql.connector.connect(
            host=self.host,
            port=self.port,
            user=self.user,
            password=self.password,
        ) as server_conn:
            cursor = server_conn.cursor()
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{safe_db}`")
            cursor.close()

        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS customers (
                    customer_id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    email VARCHAR(150) NOT NULL,
                    phone VARCHAR(30) NOT NULL,
                    address VARCHAR(255) NOT NULL
                )
                """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS accounts (
                    acc_no INT PRIMARY KEY,
                    customer_id INT NOT NULL,
                    balance DECIMAL(15, 2) NOT NULL DEFAULT 0.00,
                    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
                        ON DELETE CASCADE
                )
                """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS transactions (
                    transaction_id INT AUTO_INCREMENT PRIMARY KEY,
                    acc_no INT NOT NULL,
                    transaction_type VARCHAR(50) NOT NULL,
                    amount DECIMAL(15, 2) NOT NULL,
                    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (acc_no) REFERENCES accounts(acc_no)
                        ON DELETE CASCADE
                )
                """
            )
            conn.commit()
            cursor.close()

    @contextmanager
    def get_connection(self):
        """Yield a MySQL connection and ensure it is closed afterward."""
        conn = mysql.connector.connect(
            host=self.host,
            port=self.port,
            user=self.user,
            password=self.password,
            database=self.database,
        )
        try:
            yield conn
        finally:
            conn.close()

# SmartBank

A Python command-line banking system with MySQL persistence.

## Features

- **Create Account**: Register a customer and open an account with an optional starting balance (automatically logged as an initial deposit).
- **Deposit & Withdraw**: Validate amounts, prevent overdrafts, update account balances atomically, and record transactions.
- **Check Balance**: View the current balance for an account.
- **Account Details**: Display account information alongside linked customer contact details.
- **Transaction History**: View chronological deposit and withdrawal records for any account.

## Project Structure

```text
SmartBank/
├── main.py                  # CLI entry point and menu loop
├── database/
│   └── db.py                # MySQL connection management and schema initialization
├── models/
│   ├── account.py           # Account model (deposit, withdraw, balance, details)
│   ├── customer.py          # Customer model (contact info and details)
│   └── transaction.py       # MySQL-backed transaction logging and history
├── services/
│   └── bank.py              # Bank service coordinating accounts and DB transactions
├── .env.example             # Sample MySQL environment configuration
├── requirements.txt         # Python dependencies
└── plan.txt                 # Architecture overview
```

## Prerequisites

- Python 3.10+
- MySQL Server (running locally or accessible over the network)

## Setup

1. **Install dependencies**

   ```powershell
   pip install -r requirements.txt
   ```

2. **Configure MySQL credentials**

   Copy `.env.example` to `.env` (or edit `.env` directly) and update your MySQL settings:

   ```env
   DB_HOST=localhost
   DB_PORT=3306
   DB_USER=root
   DB_PASSWORD=your_mysql_password
   DB_NAME=smartbank
   ```

## Usage

Run the application from the `SmartBank` directory:

```powershell
python main.py
```

On startup, `Database.init_db()` automatically creates the database (if it does not exist) and initializes three tables:

- `customers` (`customer_id`, `name`, `email`, `phone`, `address`)
- `accounts` (`acc_no`, `customer_id`, `balance`)
- `transactions` (`transaction_id`, `acc_no`, `transaction_type`, `amount`, `created_at`)

Then choose from the interactive menu (`1`–`7`):

1. Create Account
2. Deposit
3. Withdraw
4. Check Balance
5. Account Details
6. Transaction History
7. Exit

# Database Setup Guide

Follow these steps to set up MySQL before running the ATM Simulator.

## Step 1 — Install MySQL

Download and install MySQL Community Server from:
https://dev.mysql.com/downloads/mysql/

During installation, set a root password and remember it — you will need it in Step 3.

## Step 2 — Start MySQL Server

Make sure MySQL is running. On Windows you can check this in:
**Task Manager → Services → MySQL**

Or start it manually:
```bash
net start mysql
```

## Step 3 — Create the database

Open MySQL Command Line Client or MySQL Workbench and run:

```sql
CREATE DATABASE IF NOT EXISTS atm;
```

That's all — the two tables (`Transaction` and `Transactions`) are created **automatically** when you run the app for the first time.

## Step 4 — Fix authentication plugin (if needed)

If you see this error when running the app:
```
Authentication plugin 'caching_sha2_password' is not supported
```

Run this in MySQL:
```sql
ALTER USER 'root'@'localhost' IDENTIFIED WITH mysql_native_password BY 'your_password';
FLUSH PRIVILEGES;
```

And add `auth_plugin='mysql_native_password'` to the connection line in the code:
```python
connection = m.connect(
    host='localhost',
    user='root',
    password='your_password',
    autocommit=True,
    database='atm',
    charset='utf8',
    auth_plugin='mysql_native_password'
)
```

## Step 5 — Update password in code

Open `COMPLETED_CS_PROGRAM.py` and replace the password on the connection line:

```python
connection = m.connect(host='localhost', user='root', password='YOUR_PASSWORD_HERE', ...)
```

## Verifying the setup

After running the app and registering a user + doing a transaction, you can verify data is saved by running in MySQL:

```sql
USE atm;
SELECT * FROM Transaction;
SELECT * FROM Transactions;
```

## Troubleshooting

| Error | Fix |
|-------|-----|
| `Can't connect to MySQL server` | Make sure MySQL service is running |
| `Access denied for user 'root'` | Check your password in the connection line |
| `Unknown database 'atm'` | Run `CREATE DATABASE atm;` in MySQL |
| `caching_sha2_password not supported` | Follow Step 4 above |
| `Unread result found` | Make sure `cursor = connection.cursor(buffered=True)` is set |

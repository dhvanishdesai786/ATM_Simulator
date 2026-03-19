# ATM Simulator and Safety Protocols

A desktop ATM simulation application built with Python, Tkinter, and MySQL. Developed as a Class XII Computer Science project at D.A.V. Public School Nerul (2023-24).

## Features

- User registration and login with username, password, and CVV verification
- Cash withdrawal and deposit with live balance updates
- Mini statement — view all past transactions in a table
- Full transaction logging to MySQL database with timestamps
- ATM safety guidelines and help documentation built into the app

## Tech Stack

| Layer | Technology |
|-------|-----------|
| GUI | Python Tkinter + ttk |
| Database | MySQL |
| Image handling | Pillow (PIL) |
| Language | Python 3.x |

## Project Structure

```
ATM-Simulator/
│
├── COMPLETED_CS_PROGRAM.py   # Main application file
├── credential.txt            # User credentials file (see format below)
├── atm.png                   # ATM background image
├── requirements.txt          # Python dependencies
├── SETUP.md                  # Database setup guide
└── README.md                 # This file
```

## Prerequisites

- Python 3.7 or above
- MySQL Server installed and running
- pip or pip3

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/ATM-Simulator.git
cd ATM-Simulator
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up MySQL database

Follow the steps in [SETUP.md](SETUP.md) to create the database and tables.

### 5. Update file paths in the code

Open `COMPLETED_CS_PROGRAM.py` and update these lines to match your system:

```python
# Line 8 — MySQL password
connection = m.connect(..., password='YOUR_MYSQL_PASSWORD', ...)

# Line 21 — ATM background image path
load = Image.open(r"YOUR_PATH\atm.png")

# Line 54 — Credential file path
with open(r"YOUR_PATH\credential.txt", "r") as f:
```

### 6. Run the application

```bash
python "COMPLETED_CS_PROGRAM.py"
```

## credential.txt Format

Each line in `credential.txt` stores one user's credentials in this format:

```
username,password,cvv
```

Example:
```
john,mypassword,123
jane,securepass,456
```

> **Note:** Do not share your real `credential.txt` file publicly. The sample file in this repo uses dummy data.

## Database

The app uses a MySQL database called `atm` with two tables:

**Table 1 — Transaction** (login logs)
| Column | Type |
|--------|------|
| Username | char(100) |
| Password | char(100) |
| CVV | char(100) |
| Date_Time | varchar(100) |

**Table 2 — Transactions** (transaction records)
| Column | Type |
|--------|------|
| Username | char(100) |
| Password | char(100) |
| CVV | char(100) |
| Withdraw | char(100) |
| Deposit | char(100) |
| Balance | char(100) |
| TransactionDetail | char(100) |
| Date_Time | varchar(100) |

Both tables are created automatically when the app runs for the first time.

## Screenshots

| Page | Description |
|------|-------------|
| FirstPage | Login and Register |
| SecondPage | Main menu (Withdraw, Deposit, Mini Statement, Exit) |
| FourthPage | Withdraw |
| FifthPage | Deposit |
| SixthPage | Mini Statement (password protected) |
| NinthPage | ATM Safety Guidelines |
| TenthPage | Help |

## Safety Guidelines

The app includes a dedicated Safety Guidelines page covering:
- How to safely locate and use an ATM
- PIN protection best practices
- Card insertion and usage tips

## Project Guide

Mrs. Sangita Arora — TGT (CS), D.A.V. Public School Nerul, Thane District, Maharashtra

## References

- Computer Science with Python — Class XI & XII by Sumita Arora
- Python Official Documentation — python.org
- MySQL Official Documentation — dev.mysql.com

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

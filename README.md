 🏦 Bank Management System

A command-line Bank Management System built with Python using object-oriented programming (OOP) and JSON-based file storage. This project simulates basic banking operations and demonstrates how to manage, update, and persist account records without an external database.

## ✨ Features

- Create a bank account with a randomly generated account number.
- Deposit money into an existing account.
- Withdraw money, subject to the available balance.
- View account information and balance.
- Update the account holder's name, email, or PIN.
- Close an account after a confirmation prompt.
- Save account data locally in a JSON file.
- Reload existing account records when the program starts.

## 🛠️ Technologies Used

| Technology | Purpose |
| --- | --- |
| Python 3 | Core programming language |
| `json` | Reading and writing account records |
| `random` and `string` | Generating account numbers |
| `pathlib` | Checking whether the data file exists |

The project uses Python's standard library. No third-party packages are required.

## 🚀 Getting Started

1. Install Python 3 if it is not already installed.
2. Download or clone this repository.
3. Open the project folder in VS Code or a terminal.
4. Run the program:

   ```bash
   python Bank.py
   ```

   On systems using `python3`, use `python3 Bank.py` instead.

## 📋 Menu Options

| Option | Operation |
| :---: | --- |
| 1 | Create an account |
| 2 | Deposit money |
| 3 | Withdraw money |
| 4 | View account details |
| 5 | Update account details |
| 6 | Close an account |

### Example Workflow

1. Select option 1 and create a fictional account (age 18 or above, four-digit PIN).
2. Note the generated account number.
3. Run the program again and select option 2 to deposit ₹500.
4. Run option 3 to withdraw ₹200.
5. View the account through option 4. The expected remaining balance is ₹300.

The account number and PIN are used to identify the account. Each operation runs separately, so restart the program for a new menu selection.

## 📁 Project Structure

```text
Bank-Management-System/
├── Bank.py       # Main Python program
├── README.md     # Project documentation
└── data.json     # Generated locally when accounts are saved
```

## 🧠 Python Concepts Practised

- Classes and objects
- Instance, static and class methods
- Encapsulation and name mangling
- Lists, dictionaries and list comprehensions
- Conditional statements and loops
- File handling and JSON serialization
- Exception handling and persistent data storage

## 🔍 Current Limitations

This is an educational project and is not intended for real banking.

- Account creation currently stores the PIN as an integer in plain text.
- The update, account-detail and deletion operations need additional validation for a missing account or an incorrect PIN.
- Withdrawal amounts should be validated to reject zero and negative numbers.
- Updated PINs should be validated and converted to the same type as the original PIN.
- Account-number uniqueness is not explicitly checked.
- The application performs one operation per execution.

**Privacy:** Use dummy data only. Do not commit `data.json` containing names, email addresses or PINs to GitHub. Consider adding `data.json` to your `.gitignore` file.

## 🔮 Future Improvements

- Improve input validation and error handling.
- Add secure PIN hashing and unique account numbers.
- Introduce a continuous menu and transaction history.
- Add unit tests for the banking operations.
- Build a graphical user interface (GUI).
- Migrate JSON storage to SQLite.

## 👨‍💻 Author

**Gaurav Singh**

B.Tech CSE (AI & ML) student | Python and software development enthusiast.

---

Made as a hands-on Python learning project.

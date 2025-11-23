
---

## 📄 Project_Statement.md

```markdown
# Project Statement – Daily Expense Tracker

## 1. Project Title

**Daily Expense Tracker (Python CLI Application)**

---

## 2. Problem Definition

Managing daily expenses manually can be time-consuming and error-prone.  
Many students and working professionals struggle to keep track of where their money is going every day.  
There is a need for a simple, lightweight, and easy-to-use tool that can quickly record expenses and provide a basic analysis of spending patterns.

This project aims to develop a command-line based Daily Expense Tracker in Python that allows users to add expenses with details like amount, category, and date, and then view summaries and insights based on the stored data. :contentReference[oaicite:9]{index=9}  

---

## 3. Objectives

The main objectives of this project are:

1. To design and implement a simple, menu-driven expense tracking system using Python.
2. To provide options to:
   - Add a new expense entry.
   - View all recorded expenses.
   - View total spending.
   - View category-wise spending summary.
   - View highest and lowest expense.   
3. To practice modular programming by separating business logic and user interaction into different Python files.
4. To enhance understanding of lists, dictionaries, and basic data analysis operations in Python.

---

## 4. Scope of the Project

**In-Scope:**

- Command-line based interface.
- In-memory storage of expenses using Python data structures.
- Features to:
  - Record expenses (amount, category, date).
  - Display all expenses.
  - Calculate total expenses.
  - Show category-wise summary.
  - Show highest and lowest expense. :contentReference[oaicite:11]{index=11}  

**Out-of-Scope (Current Version):**

- Graphical User Interface (GUI) or mobile app.
- Database integration (e.g., MySQL, SQLite).
- Authentication / multi-user support.
- Exporting data to files (CSV, Excel, etc.).

These can be considered as future enhancements.

---

## 5. System Requirements

### 5.1 Hardware Requirements

- Any standard computer system capable of running Python:
  - Minimum 2 GB RAM
  - Basic processor (Intel/AMD)
  - ~50 MB free disk space

### 5.2 Software Requirements

- Operating System: Windows / Linux / macOS
- Python Version: Python 3.x
- Text Editor / IDE: VS Code / PyCharm / IDLE / any preferred editor
- No external libraries required (only Python standard functionality is used).

---

## 6. Methodology / Implementation Details

1. **Planning the Data Structure**  
   - All expenses are stored in a Python list called `expenses`.  
   - Each expense is a dictionary with keys:
     - `amount`
     - `category`
     - `date` :contentReference[oaicite:12]{index=12}  

2. **Module: `expense_manager.py`** :contentReference[oaicite:13]{index=13}  
   - Contains all core functions:
     - `add_expense(expenses)` – Adds a new expense after taking user input.
     - `view_expenses(expenses)` – Prints each expense in a formatted way.
     - `total_expenses(expenses)` – Returns the sum of all amounts.
     - `category_summary(expenses)` – Groups expenses by category and prints totals.
     - `highest_expense(expenses)` – Finds and prints the expense with the highest amount.
     - `lowest_expense(expenses)` – Finds and prints the expense with the lowest amount.

3. **Module: `main.py`** :contentReference[oaicite:14]{index=14}  
   - Maintains the `expenses` list.
   - Imports all functions from `expense_manager.py`.
   - Defines a `menu()` function to display options to the user.
   - Uses a `while True` loop to:
     - Show the menu.
     - Take user choice as input.
     - Call the corresponding function based on input.
     - Exit when the user selects the exit option.

4. **User Interaction Flow**
   - User runs `main.py`.
   - Menu is displayed with options 1–6.
   - Based on the choice, appropriate functions are called.
   - Messages are printed for invalid input or empty expense list cases. :contentReference[oaicite:15]{index=15}  

---

## 7. Testing

The application can be tested using the following scenarios:

1. **Adding Multiple Expenses**
   - Add expenses with different categories and dates.
2. **Viewing All Expenses**
   - Check whether all added expenses are displayed correctly.
3. **Total Spending**
   - Manually calculate the sum and verify it matches the program output.
4. **Category Summary**
   - Add multiple expenses under the same category and verify category totals.
5. **Highest & Lowest Expense**
   - Add expenses with clearly highest and lowest amounts and verify the results.
6. **Empty List Cases**
   - Try viewing expenses, highest/lowest expense, or category summary when no expenses are added to ensure proper handling.   

---

## 8. Conclusion

The Daily Expense Tracker successfully implements a basic but functional expense management system using Python.  
It demonstrates fundamental programming concepts such as modularity, list and dictionary operations, user input handling, and simple data analysis.

This project can be further extended with features like persistent storage, graphical interfaces, and advanced analytics, making it a good foundation for more complex financial tracking applications.

---

## 9. Key Learnings

Through this project, the following concepts are reinforced:

- Designing and structuring a Python project with multiple files (modules).
- Working with collections (`list`, `dict`) to manage structured data.
- Implementing menu-driven logic using loops and conditional statements.
- Performing aggregate operations like sum, max, and min on numeric data.
- Writing reusable functions for cleaner and more maintainable code.

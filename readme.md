# Daily Expense Tracker (Python CLI)

## 📌 Project Overview

Daily Expense Tracker is a simple command-line based Python application that helps users record and analyze their daily spending.  
You can add expenses with amount, category, and date, then view totals and summaries directly in the terminal. :contentReference[oaicite:0]{index=0}

---

## ✨ Features

- **Add Expense**
  - Input: amount, category (food, travel, shopping, etc.), and date (DD-MM-YYYY)
  - Each expense is stored in a list as a dictionary with `amount`, `category`, and `date`. :contentReference[oaicite:1]{index=1}  

- **View All Expenses**
  - Displays all recorded expenses in a simple format:  
    `date - category - Rs.amount` :contentReference[oaicite:2]{index=2}  

- **Total Spending**
  - Calculates and prints the total amount spent across all recorded expenses. :contentReference[oaicite:3]{index=3}  

- **Category-wise Summary**
  - Groups expenses by category and shows the total spent in each category. :contentReference[oaicite:4]{index=4}  

- **Highest & Lowest Expense**
  - Finds and displays the highest and lowest single expense entries. :contentReference[oaicite:5]{index=5}  

- **Interactive Menu**
  - A loop-based menu that lets the user:
    1. Add Expense  
    2. View All Expenses  
    3. View Total Spending  
    4. View Category Summary  
    5. View Highest & Lowest Expense  
    6. Exit the program :contentReference[oaicite:6]{index=6}  

---

## 🧩 Project Structure

```text
.
├── main.py             # Entry point, handles menu and user interaction
└── expense_manager.py  # Core logic for adding, viewing, and analyzing expenses

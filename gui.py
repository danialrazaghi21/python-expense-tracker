import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

DATA_FILE = "data.json"


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)

    return {"incomes": [], "expenses": []}


def save_data():
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


def update_balance():
    total_income = sum(item["amount"] for item in data["incomes"])
    total_expense = sum(item["amount"] for item in data["expenses"])
    balance = total_income - total_expense

    balance_label.config(text=f"Balance: {balance:,.0f}")


def refresh_table():
    for item in table.get_children():
        table.delete(item)

    for expense in data["expenses"]:
        table.insert(
            "",
            "end",
            values=("Expense", expense["category"], expense["amount"])
        )

    for income in data["incomes"]:
        table.insert(
            "",
            "end",
            values=("Income", income["source"], income["amount"])
        )

    update_balance()


def add_expense():
    try:
        amount = float(amount_entry.get())

        if amount <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror("Error", "Enter a valid positive amount.")
        return

    category = category_box.get()

    data["expenses"].append({
        "amount": amount,
        "category": category
    })

    save_data()
    refresh_table()
    amount_entry.delete(0, tk.END)

    messagebox.showinfo("Success", "Expense added successfully!")


def add_income():
    try:
        amount = float(amount_entry.get())

        if amount <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror("Error", "Enter a valid positive amount.")
        return

    source = category_box.get()

    data["incomes"].append({
        "amount": amount,
        "source": source
    })

    save_data()
    refresh_table()
    amount_entry.delete(0, tk.END)

    messagebox.showinfo("Success", "Income added successfully!")


data = load_data()

root = tk.Tk()
root.title("Expense Tracker")
root.geometry("650x500")
root.configure(bg="#1e1e2f")

title_label = tk.Label(
    root,
    text="EXPENSE TRACKER",
    font=("Arial", 20, "bold"),
    bg="#1e1e2f",
    fg="white"
)
title_label.pack(pady=15)

balance_label = tk.Label(
    root,
    text="Balance: 0",
    font=("Arial", 16, "bold"),
    bg="#1e1e2f",
    fg="#00ff99"
)
balance_label.pack(pady=10)

input_frame = tk.Frame(root, bg="#1e1e2f")
input_frame.pack(pady=10)

amount_entry = tk.Entry(input_frame, font=("Arial", 12), width=15)
amount_entry.grid(row=0, column=0, padx=5)

category_box = ttk.Combobox(
    input_frame,
    values=["Food", "Transport", "Shopping", "Education", "Salary", "Other"],
    width=15
)
category_box.grid(row=0, column=1, padx=5)
category_box.set("Food")

expense_button = tk.Button(
    input_frame,
    text="Add Expense",
    command=add_expense,
    bg="#ff4d4d",
    fg="white"
)
expense_button.grid(row=1, column=0, pady=10)

income_button = tk.Button(
    input_frame,
    text="Add Income",
    command=add_income,
    bg="#00b386",
    fg="white"
)
income_button.grid(row=1, column=1, pady=10)

table = ttk.Treeview(
    root,
    columns=("Type", "Category", "Amount"),
    show="headings"
)

table.heading("Type", text="Type")
table.heading("Category", text="Category")
table.heading("Amount", text="Amount")

table.pack(fill="both", expand=True, padx=20, pady=15)

refresh_table()

root.mainloop()
import tkinter as tk
from tkinter import ttk, messagebox

menu = {
    "Starters": {
        "Pasta with Fish": 180,
        "SPAGHETTI": 190,
        "VEGETARIANSOUP": 200,
        "NOODLES": 210,
        "CHICKEN": 300,
        "VEGETARIAN FRIED": 200,
        "SALMON PASTA": 350,
        "VEGITABLES BURGER": 80,
    },
    "Main Course": {
        "CHICKEN CURRY": 450,
        "SIGNATURE DAAL MAKHNI": 240,
        "CHANA MASALA": 210,
        "STEAM RICE": 150,
        "MIX VEGITABLES": 260,
        "PANEER KADAI": 200,
        "SHAHI PANEER": 350,
        "VEGITABLES BURGER": 200,
    },
    "Desserts": {
        "ICE CREAM": 100,
        "CHOCOLATE LAVA CAKE": 250,
        "MANGO PEEL LAVA CAKE": 350,
    },
    "Drinks": {
        "TEA": 50,
        "COFFEE": 100,
        "MILK": 100,
        "WATER": 50,
        "COKE": 100,
    }
}

# ---------- GUI ----------
root = tk.Tk()
root.title("Online Restaurant Ordering System")
root.geometry("750x600")
root.config(bg="#fff8f0")

title_label = tk.Label(root, text="🍴 Welcome to Online Restaurant 🍴", font=("Arial", 20, "bold"), bg="#fff8f0", fg="#333")
title_label.pack(pady=10)

# Category Dropdown
category_label = tk.Label(root, text="Select Category:", font=("Arial", 14), bg="#fff8f0")
category_label.pack()
category_var = tk.StringVar()
category_dropdown = ttk.Combobox(root, textvariable=category_var, values=list(menu.keys()), font=("Arial", 12))
category_dropdown.pack(pady=5)

# Frame for menu items
items_frame = tk.Frame(root, bg="#f9f9f9", relief="solid", bd=1)
items_frame.pack(pady=10, fill="both", expand=True)

items_label = tk.Label(items_frame, text="Items will appear here", font=("Arial", 12), bg="#f9f9f9")
items_label.pack(pady=10)

# Order List
order_list = []
order_total = tk.IntVar(value=0)

# Function to show menu items
def show_items(event=None):
    for widget in items_frame.winfo_children():
        widget.destroy()

    selected_category = category_var.get()
    if not selected_category:
        return

    tk.Label(items_frame, text=f"{selected_category} Menu", font=("Arial", 14, "bold"), bg="#f9f9f9").pack(pady=5)

    for item, price in menu[selected_category].items():
        item_frame = tk.Frame(items_frame, bg="#f9f9f9")
        item_frame.pack(fill="x", padx=20, pady=3)

        tk.Label(item_frame, text=f"{item}", font=("Arial", 12), bg="#f9f9f9").pack(side="left")
        tk.Label(item_frame, text=f"₹{price}", font=("Arial", 12, "bold"), bg="#f9f9f9").pack(side="left", padx=10)

        qty_var = tk.IntVar(value=0)
        qty_spin = tk.Spinbox(item_frame, from_=0, to=10, textvariable=qty_var, width=5)
        qty_spin.pack(side="left", padx=10)

        def add_to_order(i=item, p=price, q=qty_var):
            if q.get() > 0:
                cost = p * q.get()
                order_list.append((i, q.get(), cost))
                order_total.set(order_total.get() + cost)
                messagebox.showinfo("Added", f"{i} × {q.get()} added to order (₹{cost})")
            else:
                messagebox.showwarning("Invalid", "Quantity must be greater than 0!")

        tk.Button(item_frame, text="Add", command=add_to_order, bg="#ffb347", font=("Arial", 10, "bold")).pack(side="right", padx=5)

# Bind category selection
category_dropdown.bind("<<ComboboxSelected>>", show_items)

# Checkout / Bill Button
def show_bill():
    if not order_list:
        messagebox.showwarning("Empty", "No items ordered yet!")
        return

    bill_win = tk.Toplevel(root)
    bill_win.title("Your Bill")
    bill_win.geometry("400x400")
    bill_win.config(bg="#fffaf0")

    tk.Label(bill_win, text="🧾 BILL RECEIPT 🧾", font=("Arial", 16, "bold"), bg="#fffaf0").pack(pady=10)
    for item, qty, cost in order_list:
        tk.Label(bill_win, text=f"{item:25} x{qty} = ₹{cost}", font=("Courier", 12), bg="#fffaf0").pack(anchor="w", padx=20)

    tk.Label(bill_win, text="------------------------------", bg="#fffaf0").pack()
    tk.Label(bill_win, text=f"Total Amount: ₹{order_total.get()}", font=("Arial", 14, "bold"), bg="#fffaf0", fg="green").pack(pady=10)
    tk.Label(bill_win, text="Thank you for ordering! Enjoy your meal 😋", font=("Arial", 10), bg="#fffaf0").pack(pady=10)

# Checkout Button
checkout_btn = tk.Button(root, text="🧾 Generate Bill", command=show_bill, bg="#4caf50", fg="white", font=("Arial", 14, "bold"))
checkout_btn.pack(pady=15)

root.mainloop()

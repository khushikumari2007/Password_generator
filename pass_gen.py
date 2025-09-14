import random
import string
import tkinter as tk
from tkinter import ttk

def generate_password(length):
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation
    all_chars = lower + upper + digits + symbols

    if length < 4:
        return None

    password = [
        random.choice(lower),
        random.choice(upper),
        random.choice(digits),
        random.choice(symbols),
    ]
    password += random.choices(all_chars, k=length - 4)
    random.shuffle(password)

    return "".join(password)

def show_popup(pwd):
    popup = tk.Toplevel(root)
    popup.title("Your Password")
    popup.geometry("400x200")  
    popup.configure(bg="#1e1e2f")

    label = tk.Label(
        popup,
        text="Generated Password:",
        font=("Arial", 14, "bold"),
        bg="#1e1e2f",
        fg="white"
    )
    label.pack(pady=10)

    pwd_label = tk.Label(
        popup,
        text=pwd,
        font=("Courier", 20, "bold"),  
        bg="#282a36",
        fg="#50fa7b",
        padx=20,
        pady=10
    )
    pwd_label.pack(pady=10)

    close_btn = ttk.Button(popup, text="Close", command=popup.destroy)
    close_btn.pack(pady=10)

def on_generate():
    try:
        n = int(entry.get())
        pwd = generate_password(n)
        if pwd:
            show_popup(pwd)
        else:
            tk.messagebox.showerror("Error", "Length must be at least 4")
    except ValueError:
        tk.messagebox.showerror("Error", "Please enter a valid number")


root = tk.Tk()
root.title("Random Password Generator")
root.geometry("300x150")

label = tk.Label(root, text="Enter password length:")
label.pack(pady=5)

entry = tk.Entry(root)
entry.pack(pady=5)

button = tk.Button(root, text="Generate", command=on_generate, bg="#4caf50", fg="white")
button.pack(pady=10)

root.mainloop()
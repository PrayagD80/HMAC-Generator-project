import tkinter as tk
from tkinter import messagebox, filedialog
import hmac
import hashlib
import os

# Function to select a file
def select_file():
    file_path = filedialog.askopenfilename(title="Select a File")
    if file_path:
        file_entry.delete(0, tk.END)
        file_entry.insert(0, file_path)

# Function to generate HMAC for file
def generate_hmac():
    key = key_entry.get()
    file_path = file_entry.get()

    if not key or not file_path:
        messagebox.showwarning("Input Error", "Please enter a key and select a file!")
        return

    if not os.path.exists(file_path):
        messagebox.showerror("File Error", "Selected file does not exist!")
        return

    try:
        # Read file in binary mode
        with open(file_path, "rb") as f:
            file_data = f.read()

        key_bytes = key.encode()
        hmac_result = hmac.new(key_bytes, file_data, hashlib.sha256).hexdigest()

        # Display and copy result
        result_label.config(text=f"HMAC (SHA256) of '{os.path.basename(file_path)}':\n{hmac_result}", fg="#00FF99")
        root.clipboard_clear()
        root.clipboard_append(hmac_result)
        root.update()

    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")

# Function to clear all fields
def clear_fields():
    key_entry.delete(0, tk.END)
    file_entry.delete(0, tk.END)
    result_label.config(text="", fg="white")

# GUI setup
root = tk.Tk()
root.title("File HMAC Generator (SHA-256)")
root.geometry("550x450")
root.config(bg="#121212")

title_label = tk.Label(root, text="📁 File HMAC Generator", font=("Arial", 20, "bold"), bg="#121212", fg="#00FF99")
title_label.pack(pady=15)

# Secret Key Input
tk.Label(root, text="Enter Secret Key:", font=("Arial", 12), bg="#121212", fg="white").pack(pady=5)
key_entry = tk.Entry(root, width=50, font=("Arial", 11))
key_entry.pack(pady=5)

# File Selection
tk.Label(root, text="Select File:", font=("Arial", 12), bg="#121212", fg="white").pack(pady=5)
file_frame = tk.Frame(root, bg="#121212")
file_frame.pack(pady=5)

file_entry = tk.Entry(file_frame, width=38, font=("Arial", 11))
file_entry.grid(row=0, column=0, padx=5)

browse_button = tk.Button(file_frame, text="Browse", font=("Arial", 10, "bold"), bg="#00FF99", fg="black", command=select_file)
browse_button.grid(row=0, column=1, padx=5)

# Buttons Frame
button_frame = tk.Frame(root, bg="#121212")
button_frame.pack(pady=20)

generate_button = tk.Button(button_frame, text="Generate HMAC", font=("Arial", 12, "bold"), bg="#00FF99", fg="black", command=generate_hmac)
generate_button.grid(row=0, column=0, padx=10)

clear_button = tk.Button(button_frame, text="Clear", font=("Arial", 12, "bold"), bg="#FF6666", fg="white", command=clear_fields)
clear_button.grid(row=0, column=1, padx=10)

# Result Label
result_label = tk.Label(root, text="", font=("Consolas", 10), bg="#121212", fg="white", wraplength=500, justify="left")
result_label.pack(pady=15)

footer_label = tk.Label(root, text="Result auto-copied to clipboard ✅", font=("Arial", 9), bg="#121212", fg="#888888")
footer_label.pack(pady=5)

root.mainloop()

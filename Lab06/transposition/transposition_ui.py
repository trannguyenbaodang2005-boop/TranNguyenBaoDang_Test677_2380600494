import math
import tkinter as tk
from tkinter import messagebox

# ===== ENCRYPT =====
def encrypt_message(key, message):
    cipher = [''] * key
    for col in range(key):
        pointer = col
        while pointer < len(message):
            cipher[col] += message[pointer]
            pointer += key
    return ''.join(cipher)

# ===== DECRYPT =====
def decrypt_message(key, message):
    num_cols = math.ceil(len(message) / key)
    num_rows = key
    num_shaded_boxes = (num_cols * num_rows) - len(message)

    plain = [''] * num_cols
    col = 0
    row = 0

    for symbol in message:
        plain[col] += symbol
        col += 1

        if (col == num_cols) or (col == num_cols - 1 and row >= num_rows - num_shaded_boxes):
            col = 0
            row += 1

    return ''.join(plain)

# ===== BUTTON =====
def do_encrypt():
    try:
        key = int(entry_key.get())
        text = input_text.get("1.0", tk.END).strip()
        result = encrypt_message(key, text)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, result)
    except:
        messagebox.showerror("Error", "Key phải là số!")

def do_decrypt():
    try:
        key = int(entry_key.get())
        text = input_text.get("1.0", tk.END).strip()
        result = decrypt_message(key, text)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, result)
    except:
        messagebox.showerror("Error", "Key phải là số!")

# ===== UI =====
root = tk.Tk()
root.title("Transposition Cipher")
root.geometry("500x400")

tk.Label(root, text="Key").pack()
entry_key = tk.Entry(root)
entry_key.pack()

tk.Label(root, text="Input").pack()
input_text = tk.Text(root, height=5)
input_text.pack()

tk.Button(root, text="Encrypt", command=do_encrypt).pack(pady=5)
tk.Button(root, text="Decrypt", command=do_decrypt).pack(pady=5)

tk.Label(root, text="Output").pack()
output_text = tk.Text(root, height=5)
output_text.pack()

root.mainloop()
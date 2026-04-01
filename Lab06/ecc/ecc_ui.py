import tkinter as tk
from tkinter import messagebox
from cryptography.fernet import Fernet

# ===== KEY =====
key = Fernet.generate_key()
cipher = Fernet(key)

# ===== ENCRYPT =====
def encrypt_message():
    try:
        text = input_text.get("1.0", tk.END).strip()
        encrypted = cipher.encrypt(text.encode())

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, encrypted.decode())
    except:
        messagebox.showerror("Error", "Lỗi mã hoá!")

# ===== DECRYPT =====
def decrypt_message():
    try:
        text = input_text.get("1.0", tk.END).strip()
        decrypted = cipher.decrypt(text.encode())

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, decrypted.decode())
    except:
        messagebox.showerror("Error", "Giải mã thất bại!")

# ===== UI =====
root = tk.Tk()
root.title("ECC Cipher Demo")
root.geometry("500x400")

tk.Label(root, text="Input").pack()
input_text = tk.Text(root, height=5)
input_text.pack()

tk.Button(root, text="Encrypt", command=encrypt_message).pack(pady=5)
tk.Button(root, text="Decrypt", command=decrypt_message).pack(pady=5)

tk.Label(root, text="Output").pack()
output_text = tk.Text(root, height=5)
output_text.pack()

root.mainloop()
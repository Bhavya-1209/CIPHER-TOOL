import tkinter as tk
from tkinter import messagebox
from caesar_cipher import encrypt_caesar, decrypt_caesar

# Functions
def encrypt_message():
    plaintext = input_text.get("1.0", tk.END).strip()
    if not plaintext:
        messagebox.showerror("Error", "Please enter text to encrypt!")
        return
    try:
        key = int(key_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Key must be a number!")
        return
    encrypted = encrypt_caesar(plaintext, key)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, encrypted)

def decrypt_message():
    ciphertext = input_text.get("1.0", tk.END).strip()
    if not ciphertext:
        messagebox.showerror("Error", "Please enter text to decrypt!")
        return
    try:
        key = int(key_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Key must be a number!")
        return
    decrypted = decrypt_caesar(ciphertext, key)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, decrypted)

# GUI Setup
root = tk.Tk()
root.title("Caesar Cipher Tool")
root.geometry("700x550")
root.configure(bg="#f0f0f0")

# Header
header = tk.Label(root, text="🔐 Caesar Cipher Encryption & Decryption", 
                  font=("Helvetica", 18, "bold"), bg="#4a90e2", fg="white", pady=10)
header.pack(fill=tk.X)

# Frame for Input
input_frame = tk.Frame(root, bg="#f0f0f0", pady=10)
input_frame.pack(fill=tk.BOTH, padx=20)

tk.Label(input_frame, text="Enter Text:", font=("Helvetica", 12), bg="#f0f0f0").pack(anchor="w")
input_text = tk.Text(input_frame, height=8, font=("Helvetica", 12))
input_text.pack(fill=tk.BOTH, pady=5)

# Frame for Key
key_frame = tk.Frame(root, bg="#f0f0f0", pady=5)
key_frame.pack(fill=tk.X, padx=20)

tk.Label(key_frame, text="Key (Shift Number):", font=("Helvetica", 12), bg="#f0f0f0").pack(anchor="w")
key_entry = tk.Entry(key_frame, font=("Helvetica", 12))
key_entry.pack(pady=5, anchor="w", fill=tk.X)

# Frame for Buttons
button_frame = tk.Frame(root, bg="#f0f0f0", pady=10)
button_frame.pack()

encrypt_btn = tk.Button(button_frame, text="Encrypt", command=encrypt_message, 
                        font=("Helvetica", 12), bg="#28a745", fg="white", width=12)
encrypt_btn.grid(row=0, column=0, padx=10, pady=5)

decrypt_btn = tk.Button(button_frame, text="Decrypt", command=decrypt_message, 
                        font=("Helvetica", 12), bg="#007bff", fg="white", width=12)
decrypt_btn.grid(row=0, column=1, padx=10, pady=5)

# Frame for Output
output_frame = tk.Frame(root, bg="#f0f0f0", pady=10)
output_frame.pack(fill=tk.BOTH, padx=20, expand=True)

tk.Label(output_frame, text="Output:", font=("Helvetica", 12), bg="#f0f0f0").pack(anchor="w")
output_text = tk.Text(output_frame, height=8, font=("Helvetica", 12), bg="#e8e8e8")
output_text.pack(fill=tk.BOTH, pady=5, expand=True)

# Footer
footer = tk.Label(root, text="University Project - Caesar Cipher Tool", font=("Helvetica", 10),
                  bg="#f0f0f0", fg="#555555", pady=5)
footer.pack(side=tk.BOTTOM, fill=tk.X)

root.mainloop()

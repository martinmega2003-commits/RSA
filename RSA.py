import tkinter as tk
from tkinter import messagebox
import random
import math

def jePrvocislo(n, x, y):
    while True:
        if n < 2:
            n = random.randint(x, y)
            continue
        if all(n % i != 0 for i in range(2, int(math.sqrt(n)) + 1)):
            return n
        n = random.randint(x, y)

def cisloselector(en):
    while True:
        i = random.randint(2, en - 1)
        if math.gcd(i, en) == 1:
            return i

def mod_inverse(a, m):
    m0, x0, x1 = m, 0, 1
    while a > 1:
        q = a // m
        a, m = m, a % m
        x0, x1 = x1 - q * x0, x0
    return x1 + m0 if x1 < 0 else x1

def zakoduj_list(cisla, e, n):
    return [pow(m, e, n) for m in cisla]

def decrypt_list(ciphertext_list, d, n):
    return [pow(c, d, n) for c in ciphertext_list]

def generate_keys(x, y):
    p = jePrvocislo(random.randint(x, y), x, y)
    q = jePrvocislo(random.randint(x, y), x, y)
    n = p * q
    en = (p - 1) * (q - 1)
    e = cisloselector(en)
    d = mod_inverse(e, en)
    return (n, e, d)







def encrypt_text():
    try:
        n = int(public_n_entry.get())
        e = int(public_e_entry.get())
        plaintext = text_input.get("1.0", "end-1c")
        ascii_values = [ord(char) for char in plaintext]
        encrypted = zakoduj_list(ascii_values, e, n)
        binary_output = [bin(num)[2:] for num in encrypted]

        result_output.delete("1.0", tk.END)
        result_output.insert(tk.END, str(encrypted))

        binary_result_output.delete("1.0", tk.END)
        binary_result_output.insert(tk.END, '\\n'.join(binary_output))
    except Exception as ex:
        messagebox.showerror("Error", f"Encryption failed: {ex}")

def decrypt_text():
    try:
        n = int(private_n_entry.get())
        d = int(private_d_entry.get())
        ciphertext = eval(result_output.get("1.0", "end-1c"))
        decrypted = decrypt_list(ciphertext, d, n)
        decrypted_text = ''.join(chr(num) for num in decrypted)
        binary_output = [bin(num)[2:] for num in decrypted]

        result_output.delete("1.0", tk.END)
        result_output.insert(tk.END, decrypted_text)

        binary_result_output.delete("1.0", tk.END)
        binary_result_output.insert(tk.END, '\\n'.join(binary_output))
    except Exception as ex:
        messagebox.showerror("Error", f"Decryption failed: {ex}")

def generate_random_keys():
    try:
        x, y = int(1e11)+1, int(1e12)
        n, e, d = generate_keys(x, y)
        public_n_entry.delete(0, tk.END)
        public_e_entry.delete(0, tk.END)
        private_n_entry.delete(0, tk.END)
        private_d_entry.delete(0, tk.END)

        public_n_entry.insert(0, str(n))
        public_e_entry.insert(0, str(e))
        private_n_entry.insert(0, str(n))
        private_d_entry.insert(0, str(d))
    except Exception as ex:
        messagebox.showerror("Error", f"Key generation failed: {ex}")

root = tk.Tk()
root.title("RSA Encrypt/Decrypt with Binary Output")

tk.Label(root, text="Public Key (n, e):").grid(row=0, column=0, sticky=tk.W)
public_n_entry = tk.Entry(root, width=50)
public_n_entry.grid(row=0, column=1)
public_e_entry = tk.Entry(root, width=50)
public_e_entry.grid(row=1, column=1)

tk.Label(root, text="Private Key (n, d):").grid(row=2, column=0, sticky=tk.W)
private_n_entry = tk.Entry(root, width=50)
private_n_entry.grid(row=2, column=1)
private_d_entry = tk.Entry(root, width=50)
private_d_entry.grid(row=3, column=1)

text_input = tk.Text(root, height=5, width=50)
text_input.grid(row=4, column=1)
tk.Label(root, text="Input Text:").grid(row=4, column=0, sticky=tk.N)

tk.Button(root, text="Encrypt", command=encrypt_text).grid(row=5, column=0)
tk.Button(root, text="Decrypt", command=decrypt_text).grid(row=5, column=1)
tk.Button(root, text="Generate Keys", command=generate_random_keys).grid(row=6, column=0, columnspan=2)

result_output = tk.Text(root, height=5, width=50)
result_output.grid(row=7, column=1)
tk.Label(root, text="Result:").grid(row=7, column=0, sticky=tk.N)

binary_result_output = tk.Text(root, height=5, width=50)
binary_result_output.grid(row=8, column=1)
tk.Label(root, text="Binary Output:").grid(row=8, column=0, sticky=tk.N)

root.mainloop()






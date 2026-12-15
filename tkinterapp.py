import tkinter as tk
import secrets

root = tk.Tk()
root.title("Password Generator!")
root.configure(bg="lightblue")
label = tk.Label(root, text="Password Generator! Made by Avetis Dakessian(avetis358@gmail.com)", font=("Courier New", 12, "bold"), bg="lightblue")
label.pack(pady=10)

length_slider = tk.Scale(root, from_=8, to=32, orient=tk.HORIZONTAL, label="Password Length")
length_slider.set(18)
length_slider.pack(pady=10)

password_entry = tk.Entry(root, width=50)
password_entry.pack(pady=10)


def generate_password():
    length = length_slider.get()
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ01234567890!@#$%&"
    password = ''.join(secrets.choice(characters) for _ in range(length))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

button = tk.Button(root, text="click to generate password", command=generate_password)
button.pack(pady=10)

def copy_to_clipboard():
    password = password_entry.get()
    root.clipboard_clear()
    root.clipboard_append(password)
    root.update()

button = tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard)
button.pack(pady=10)

safety_label = tk.Label(root, text="Make sure to store this password somewhere safe so you don't forget it!", font=("Courier New", 8, "bold"), bg="lightblue", fg="black", wraplength=400, justify="center")
safety_label.pack(pady=10)

root.mainloop()

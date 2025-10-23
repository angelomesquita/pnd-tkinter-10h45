import tkinter as tk
import re


def validate_email():
    email = entry_email.get()
    if re.match(r"[^@]+@[^@]+\.[^@]", email):
        label_result.config(text="Email válido")
    else:
        label_result.config(text="Email inválido")


root = tk.Tk()
root.title("Validação de Email")

label_email = tk.Label(root, text="Digite seu email:")
label_email.pack()

entry_email = tk.Entry(root)
entry_email.pack()

button_validate = tk.Button(root, text="Validar", command=validate_email)
button_validate.pack()

label_result = tk.Label(root, text="")
label_result.pack()

root.mainloop()

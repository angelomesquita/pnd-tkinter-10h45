"""
Saiba Aplicar
Implementa código de formulários com paradigma orientado a eventos em Python
"""

# Passo 1: importação da(s) biblioteca(s)
import tkinter as tk
from tkinter import messagebox

# Passo 2: criação da janela principal
root = tk.Tk()
root.title("Formulário de Inscrição")
root.geometry("300x200")

# Passo 3: adição dos "widgets" do formulário

# Nome
tk.Label(root, text="Nome:").pack(pady=5)
name_entry = tk.Entry(root)
name_entry.pack(pady=5)

# Idade
tk.Label(root, text="Idade:").pack(pady=5)
age_entry = tk.Entry(root)
age_entry.pack(pady=5)

# Botão de envio
def submit_form():
    name = name_entry.get()
    age = age_entry.get()
    if not age.isdigit() or int(age) < 0:
        messagebox.showerror("Erro", "Idade deve ser um número positivo.")
        return
    messagebox.showinfo("Sucesso", f"Nome: {name}\nIdade: {age}")


submit_button = tk.Button(root, text="Enviar", command=submit_form)
submit_button.pack(pady=20)

# Passo 4: execução do loop principal da interface do usuário
root.mainloop()

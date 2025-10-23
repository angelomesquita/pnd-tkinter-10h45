import tkinter as tk
from tkinter import ttk, messagebox


class RegistrationForm(tk.Tk):
    """Formulário de Inscrição utilizando Tkinter e boas práticas de design."""

    def __init__(self):
        super().__init__()
        self.title("Formulário de Inscrição")
        self.geometry("380x220")
        self.resizable(False, False)

        self._configure_style()

        self.name_var = tk.StringVar()
        self.age_var = tk.StringVar()

        self._create_widgets()

        self.name_entry.focus_set()
        self.bind_all("<Return>", self._handler_enter)

    def _configure_style(self):
        """Configura o estilo visual do formulário"""
        style = ttk.Style(self)
        style.theme_use("clam")  # clam, alt, default, classic

        style.configure("TLabel", font=("Segoe UI", 10))
        style.configure("TEntry", padding=4)
        style.configure("TButton", font=("Segoe UI", 10, "bold"), foreground="#ffffff", background="#0078D7")

        style.map("TButton", background=[("active", "#005A9E"), ("pressed", "#004578")])

    def _create_widgets(self):
        """Cria e posiciona os elementos da interface do usuário"""
        form_frame = ttk.Frame(self, padding="20 15 20 15")
        form_frame.grid(row=0, column=0, sticky="nsew")

        ttk.Label(form_frame, text="Nome:").grid(row=0, column=0, sticky="e", pady=5)
        self.name_entry = ttk.Entry(form_frame, textvariable=self.name_var, width=30, takefocus=True)
        self.name_entry.grid(row=0, column=1, pady=5, sticky="w")

        ttk.Label(form_frame, text="Idade:").grid(row=1, column=0, sticky="e", pady=5)
        self.age_entry = ttk.Entry(form_frame, textvariable=self.age_var, width=10, takefocus=True)
        self.age_entry.grid(row=1, column=1, pady=5, sticky="w")

        button_frame = ttk.Frame(form_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=15)

        self.submit_button = ttk.Button(button_frame, text="Enviar", command=self.submit_form, takefocus=True)
        self.submit_button.grid(row=0, column=0, pady=5)
        self.clear_button = ttk.Button(button_frame, text="Limpar", command=self.clear_form, takefocus=True)
        self.clear_button.grid(row=0, column=1, pady=5)

        self._set_tab_order()

    def _handler_enter(self, event):
        """Permite acionar botões ou enviar o formulário ao pressionar Enter"""
        widget = self.focus_set()
        if isinstance(widget, ttk.Button):
            widget.invoke()
            return "break"

        if isinstance(widget, ttk.Entry):
            self.submit_button.invoke()
            return "break"


    def submit_form(self):
        """valida e exibe os dados do formulário"""
        name = self.name_var.get().strip()
        age = self.age_var.get().strip()

        if not name:
            messagebox.showwarning("Aviso", "Por favor, insira o nome.")
            self.after(100, lambda: self.name_entry.focus_set())
            return

        if not age.isdigit() or int(age) < 0:
            messagebox.showerror("Erro", "A idade deve ser um número inteiro positivo.")
            self.after(100, lambda: self.age_entry.focus_set())
            return

        messagebox.showinfo("Sucesso", f"Nome: {name}\nIdade: {age}")
        self.clear_form()
        self.after(100, lambda: self.name_entry.focus_set())


    def clear_form(self):
        """Limpa os campos do formulário"""
        self.name_var.set("")
        self.age_var.set("")

    def _focus_next(self, event, next_widget):
        """Move o foco para o próximo widget na sequência."""
        next_widget.focus_set()
        return "break"

    def _set_tab_order(self):
        """Define ordem explícita de tabulação"""
        widgets_in_order = [
            self.name_entry,
            self.age_entry,
            self.submit_button,
            self.clear_button
        ]
        for i, widget in enumerate(widgets_in_order[:-1]):
            widget.bind("<Tab>", lambda e, next=widgets_in_order[i+1]: self._focus_next(e, next))


if __name__ == "__main__":
    app = RegistrationForm()
    app.mainloop()

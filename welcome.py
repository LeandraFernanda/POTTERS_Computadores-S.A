import tkinter as tk
import main

TEXT = "Bem-vindo à POTTERS Assistência Técnica de Informática"


def abrir_welcome(root):
    agendamento = None
    finalizado = False
    janela = tk.Toplevel(root)
    janela.title("Welcome - POTTERS")
    janela.geometry("500x600")
    janela.configure(bg="black")

    janela.lift()
    janela.focus_force()

    label = tk.Label(
        janela,
        text="",
        fg="lime",
        bg="black",
        font=("Courier", 20, "bold"),
        wraplength=450,
        justify="center"
    )

    label.pack(expand=True)

    def type_text(i=0):
        nonlocal agendamento
        if i < len(TEXT):
            label.config(text=TEXT[:i + 1])
            agendamento = janela.after(100, type_text, i + 1)
        else:
            # Aguarda 1 segundo e abre a tela principal
            agendamento = janela.after(1000, finalizar)

    def finalizar():
        nonlocal finalizado
        if finalizado:
            return
        finalizado = True
        if agendamento is not None:
            janela.after_cancel(agendamento)
        janela.destroy()
        # Reutiliza a janela raiz, removendo os controles do login.
        for widget in root.winfo_children():
            widget.destroy()
        root.resizable(True, True)
        main.SistemaSGAT(root)
        root.deiconify()

    janela.protocol("WM_DELETE_WINDOW", finalizar)

    type_text()

    return janela

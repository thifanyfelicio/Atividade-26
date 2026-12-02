import tkinter as tk

def atualizar():
    cor = cor_var.get()
    tamanho = tamanho_var.get()

    janela.config(bg=cor)

    for widget in janela.winfo_children():
        if isinstance(widget, (tk.Label, tk.Radiobutton, tk.Checkbutton)):
            widget.config(bg=cor)

        if isinstance(widget, (tk.Radiobutton, tk.Checkbutton)):
            widget.config(selectcolor=cor)

    texto.config(
        bg=cor,
        font=("Arial", tamanho, "bold" if negrito.get() else "normal")
    )

    informacao.config(
        text=f"Cor: {cor} | Letra: {tamanho}",
        bg=cor
    )

def restaurar():
    cor_var.set("lightgreen")
    tamanho_var.set(16)
    negrito.set(False)
    atualizar()

janela = tk.Tk()
janela.title("Mudando o Visual")
janela.geometry("400x450")
janela.resizable(False, False)
janela.configure(bg="lightgreen")

cor_var = tk.StringVar(value="lightgreen")
tamanho_var = tk.IntVar(value=16)
negrito = tk.BooleanVar(value=False)

titulo = tk.Label(
    janela,
    text="MUDANDO O VISUAL",
    font=("Sitka Display Semibold", 20, "bold"),
    bg="lightgreen"
)
titulo.pack(pady=10)

texto = tk.Label(
    janela,
    text="Este é o meu texto",
    font=("Arial", 16),
    bg="lightgreen"
)
texto.pack(pady=15)

label_cor = tk.Label(
    janela,
    text="Escolha a cor de fundo:",
    bg="lightgreen"
)
label_cor.pack()

for cor in ["lightblue", "lightgreen", "lightyellow", "pink"]:
    tk.Radiobutton(
        janela,
        text=cor.capitalize(),
        variable=cor_var,
        value=cor,
        command=atualizar,
        bg="lightgreen",
        selectcolor="lightgreen"
    ).pack()

label_tamanho = tk.Label(
    janela,
    text="Escolha o tamanho da letra:",
    bg="lightgreen"
)
label_tamanho.pack(pady=5)

for tamanho in [12, 16, 22]:
    tk.Radiobutton(
        janela,
        text=str(tamanho),
        variable=tamanho_var,
        value=tamanho,
        command=atualizar,
        bg="lightgreen",
        selectcolor="lightgreen"
    ).pack()

tk.Checkbutton(
    janela,
    text="Negrito",
    variable=negrito,
    command=atualizar,
    bg="lightgreen",
    selectcolor="lightgreen"
).pack()

informacao = tk.Label(
    janela,
    text="Cor: lightgreen | Letra: 16",
    bg="lightgreen"
)
informacao.pack(pady=10)

tk.Button(
    janela,
    text="Restaurar",
    command=restaurar
).pack(pady=5)

janela.mainloop()
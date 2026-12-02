import tkinter as tk

janela=tk.Tk()
janela.title("Cartão de visita")
janela.geometry("360x200")
janela.configure(bg="#531F0B")
janela.resizable(False, False)

nome= tk.Label (
    janela,
    text="Thifany Felicio de Carvalho",
    font=("Sitka Display Semibold", 22, "bold"),
    fg="#EEDAAF",
    bg="#531F0B"
    )
nome.place(x=10, y=50)

escola= tk.Label (
    janela,
    text="Escola: Etec Alberto Santos Dummont",
    font=("Arial", 12, "bold"),
    fg="#EEDAAF",
    bg="#531F0B"
)
escola.place(x=30, y=100)

curso=tk.Label (
    janela,
    text="Curso: Informatica",
    font=("Arial", 12, "bold"),
    fg="#EEDAAF",
    bg="#531F0B"
    )
curso.place(x=100, y=120)

botao= tk.Button(
    janela,
    text="Fechar",
    command=janela.destroy,
    bg="#E6E7AE",
    fg="#531F0B"
)
botao.place(x=150, y=155)

janela.mainloop()

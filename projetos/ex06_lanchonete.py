
import tkinter as tk
from tkinter import messagebox

def calcular():
    total = 0
    marcou = False

    if hamburguer.get():
        total += 18.00
        marcou = True

    if batata.get():
        total += 10.00
        marcou = True

    if refrigerante.get():
        total += 6.00
        marcou = True

    if suco.get():
        total += 7.00
        marcou = True

    if not marcou:
        messagebox.showwarning(
            "Atenção",
            "Marque pelo menos um item!"
        )
        return

    if gorjeta.get():
        total += total * 0.10

    valor.config(
        text=f"Total: R$ {total:.2f}".replace(".", ",")
    )

def novo_pedido():
    hamburguer.set(False)
    batata.set(False)
    refrigerante.set(False)
    suco.set(False)
    gorjeta.set(False)

    valor.config(text="Total: R$ 0,00")

janela = tk.Tk()
janela.title("Pedido de Lanchonete")
janela.geometry("350x380")
janela.configure(bg="#531F0B")
janela.resizable(False, False)

titulo = tk.Label(
    janela,
    text="LANCHONETE DA THIFANY",
    font=("Sitka Display Semibold", 18, "bold"),
    fg="#EEDAAF",
    bg="#531F0B"
)
titulo.pack(pady=15)

hamburguer = tk.BooleanVar()
batata = tk.BooleanVar()
refrigerante = tk.BooleanVar()
suco = tk.BooleanVar()
gorjeta = tk.BooleanVar()

item1 = tk.Checkbutton(
    janela,
    text="Hambúrguer - R$ 18,00",
    variable=hamburguer,
    fg="#EEDAAF",
    bg="#531F0B",
    selectcolor="#531F0B",
    font=("Arial", 11)
)
item1.pack(anchor="w", padx=35, pady=5)

item2 = tk.Checkbutton(
    janela,
    text="Batata frita - R$ 10,00",
    variable=batata,
    fg="#EEDAAF",
    bg="#531F0B",
    selectcolor="#531F0B",
    font=("Arial", 11)
)
item2.pack(anchor="w", padx=35, pady=5)

item3 = tk.Checkbutton(
    janela,
    text="Refrigerante - R$ 6,00",
    variable=refrigerante,
    fg="#EEDAAF",
    bg="#531F0B",
    selectcolor="#531F0B",
    font=("Arial", 11)
)
item3.pack(anchor="w", padx=35, pady=5)

item4 = tk.Checkbutton(
    janela,
    text="Suco - R$ 7,00",
    variable=suco,
    fg="#EEDAAF",
    bg="#531F0B",
    selectcolor="#531F0B",
    font=("Arial", 11)
)
item4.pack(anchor="w", padx=35, pady=5)

item5 = tk.Checkbutton(
    janela,
    text="Adicionar gorjeta de 10%",
    variable=gorjeta,
    fg="#EEDAAF",
    bg="#531F0B",
    selectcolor="#531F0B",
    font=("Arial", 11)
)
item5.pack(anchor="w", padx=35, pady=8)

botao_calcular = tk.Button(
    janela,
    text="Calcular total",
    command=calcular,
    fg="#531F0B",
    bg="#EEDAAF",
    width=18
)
botao_calcular.pack(pady=8)

valor = tk.Label(
    janela,
    text="Total: R$ 0,00",
    font=("Arial", 15, "bold"),
    fg="#EEDAAF",
    bg="#531F0B"
)
valor.pack(pady=8)

botao_novo = tk.Button(
    janela,
    text="Novo pedido",
    command=novo_pedido,
    fg="#531F0B",
    bg="#EEDAAF",
    width=18
)
botao_novo.pack(pady=5)

janela.mainloop()

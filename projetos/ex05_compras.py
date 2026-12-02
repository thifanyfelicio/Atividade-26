
import tkinter as tk
from tkinter import messagebox

def atualizar_total():
    total.config(text=f"Itens: {lista.size()}")

def adicionar():
    item = entrada.get().strip()

    if item == "":
        messagebox.showwarning("Atenção", "Digite um item!")
    
    elif item in lista.get(0, tk.END):
        messagebox.showwarning("Atenção", "Esse item já está na lista!")

    else:
        lista.insert(tk.END, item)
        entrada.delete(0, tk.END)

    atualizar_total()

def remover():
    selecionado = lista.curselection()

    if not selecionado:
        messagebox.showinfo(
            "Atenção",
            "Selecione um item para remover!"
        )
    else:
        lista.delete(selecionado[0])

    atualizar_total()

def limpar_lista():
    resposta = messagebox.askyesno(
        "Confirmar",
        "Deseja apagar todos os itens?"
    )

    if resposta:
        lista.delete(0, tk.END)

    atualizar_total()

janela = tk.Tk()
janela.title("Lista de Compras")
janela.geometry("380x420")
janela.configure(bg="#531F0B")
janela.resizable(False, False)

titulo = tk.Label(
    janela,
    text="LISTA DE COMPRAS",
    font=("Sitka Display Semibold", 22, "bold"),
    fg="#EEDAAF",
    bg="#531F0B"
)
titulo.pack(pady=15)

entrada = tk.Entry(
    janela,
    font=("Arial", 12),
    width=25
)
entrada.pack(pady=10)

botao_adicionar = tk.Button(
    janela,
    text="Adicionar",
    command=adicionar,
    fg="#531F0B",
    bg="#EEDAAF",
    width=15
)
botao_adicionar.pack(pady=5)

lista = tk.Listbox(
    janela,
    font=("Arial", 12),
    width=30,
    height=10
)
lista.pack(pady=10)

botao_remover = tk.Button(
    janela,
    text="Remover selecionado",
    command=remover,
    fg="#531F0B",
    bg="#EEDAAF",
    width=20
)
botao_remover.pack(pady=5)

botao_limpar = tk.Button(
    janela,
    text="Limpar lista",
    command=limpar_lista,
    fg="#531F0B",
    bg="#EEDAAF",
    width=15
)
botao_limpar.pack(pady=5)

total = tk.Label(
    janela,
    text="Itens: 0",
    font=("Arial", 12, "bold"),
    fg="#EEDAAF",
    bg="#531F0B"
)
total.pack(pady=10)

janela.mainloop()

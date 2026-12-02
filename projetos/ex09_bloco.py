import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()
janela.title("Bloco de Notas")
janela.geometry("500x450")
janela.configure(bg="#531F0B")

def contar_palavras():
    texto = caixa_texto.get("1.0", "end-1c")

    if not texto.strip():
        messagebox.showwarning("Aviso", "Não há texto para contar!")
        return

    palavras = len(texto.split())
    caracteres = len(texto)

    messagebox.showinfo(
        "Contagem",
        f"Quantidade de palavras: {palavras}\n"
        f"Quantidade de caracteres: {caracteres}"
    )

    label_caracteres.config(
        text=f"Caracteres: {caracteres}"
    )

def maiusculas():
    texto = caixa_texto.get("1.0", "end-1c")

    if not texto.strip():
        messagebox.showwarning("Aviso", "Não há texto para modificar!")
        return

    caixa_texto.delete("1.0", "end")
    caixa_texto.insert("1.0", texto.upper())

def limpar():
    resposta = messagebox.askyesno(
        "Limpar",
        "Deseja apagar todo o texto?"
    )

    if resposta:
        caixa_texto.delete("1.0", "end")
        label_caracteres.config(text="Caracteres: 0")

def sair():
    resposta = messagebox.askyesno(
        "Sair",
        "Deseja fechar o programa?"
    )

    if resposta:
        janela.destroy()

titulo = tk.Label(
    janela,
    text="Bloco de Notas",
    font=("Sitka Display Semibold", 25, "bold"),
    bg="#531F0B",
    fg="#EEDAAF"
)
titulo.pack(pady=10)

caixa_texto = tk.Text(
    janela,
    width=50,
    height=12,
    font=("Arial", 11),
    bg="#EEDAAF",
    fg="#531F0B"
)
caixa_texto.pack(padx=10, pady=10)

frame_botoes = tk.Frame(janela, bg="#531F0B")
frame_botoes.pack(pady=10)

botao_contar = tk.Button(
    frame_botoes,
    text="Contar palavras",
    command=contar_palavras,
    bg="#EEDAAF",
    fg="#531F0B"
)
botao_contar.grid(row=0, column=0, padx=5)

botao_maiusculas = tk.Button(
    frame_botoes,
    text="Maiúsculas",
    command=maiusculas,
    bg="#EEDAAF",
    fg="#531F0B"
)
botao_maiusculas.grid(row=0, column=1, padx=5)

botao_limpar = tk.Button(
    frame_botoes,
    text="Limpar",
    command=limpar,
    bg="#EEDAAF",
    fg="#531F0B"
)
botao_limpar.grid(row=0, column=2, padx=5)

botao_sair = tk.Button(
    frame_botoes,
    text="Sair",
    command=sair,
    bg="#EEDAAF",
    fg="#531F0B"
)
botao_sair.grid(row=0, column=3, padx=5)

label_caracteres = tk.Label(
    janela,
    text="Caracteres: 0",
    font=("Arial", 10),
    bg="#531F0B",
    fg="#EEDAAF"
)
label_caracteres.pack(pady=5)

janela.mainloop()
import tkinter as tk
from tkinter import messagebox

contador= 0

def aumentar():
    global contador
    contador += 1
    numero.config(text=str(contador))

    if contador >= 10:
        numero.config(fg="red")

    if contador == 10:
        messagebox.showinfo("Atenção", "Você chegou a 10!")

def diminuir():
    global contador
    if contador > 0:
        contador -= 1

    numero.config(text=str(contador))

    if contador < 10:
        numero.config(fg="black")

def zerar():
    global contador
    contador = 0
    numero.config(text=str(contador), fg="black")

janela=tk.Tk()
janela.title("Contador")
janela.geometry("360x200")
janela.configure(bg="#531F0B")
janela.resizable(False, False)

numero = tk.Label(
    janela,
    text="0",
    font=("Arial", 45, "bold"),
    fg="#EEDAAF",
    bg="#531F0B"
)
numero.pack(pady=20)  

botao_mais = tk.Button(
    janela,
    text="+1",
    font=("Arial", 12),
    command=aumentar,
    fg="#EEDAAF",
    bg="#531F0B"
)
botao_mais.place(x=50, y=100)

botao_menos = tk.Button(
    janela,
    text="-1",
    font=("Arial", 12),
    command=diminuir,
    fg="#EEDAAF",
    bg="#531F0B"
)
botao_menos.place(x=280, y=100)

botao_zerar = tk.Button(
    janela,
    text="Zerar",
    font=("Arial", 12),
    fg="#EEDAAF",
    bg="#531F0B",
    command=zerar
)
botao_zerar.place(x=155, y=150)


janela.mainloop()
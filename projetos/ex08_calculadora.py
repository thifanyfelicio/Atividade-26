import tkinter as tk
from tkinter import messagebox

def ler_numeros():
    try:
        n1 = float(entrada1.get().replace(",", "."))
        n2 = float(entrada2.get().replace(",", "."))
        return n1, n2

    except ValueError:
        messagebox.showerror("Erro", "Digite dois números válidos!")
        return None

def mostrar_resultado(n1, operacao, n2, resultado):
    valor.config(text=f"Resultado: {resultado:g}")
    ultima.config(
        text=f"Última conta: {n1:g} {operacao} {n2:g} = {resultado:g}"
    )

def somar():
    numeros = ler_numeros()
    if numeros is not None:
        n1, n2 = numeros
        mostrar_resultado(n1, "+", n2, n1 + n2)

def subtrair():
    numeros = ler_numeros()
    if numeros is not None:
        n1, n2 = numeros
        mostrar_resultado(n1, "-", n2, n1 - n2)

def multiplicar():
    numeros = ler_numeros()
    if numeros is not None:
        n1, n2 = numeros
        mostrar_resultado(n1, "×", n2, n1 * n2)

def dividir():
    numeros = ler_numeros()
    if numeros is not None:
        n1, n2 = numeros

        if n2 == 0:
            messagebox.showwarning("Atenção", "Não é possível dividir por zero!")
        else:
            mostrar_resultado(n1, "÷", n2, n1 / n2)

def potencia():
    numeros = ler_numeros()
    if numeros is not None:
        n1, n2 = numeros
        mostrar_resultado(n1, "**", n2, n1 ** n2)

def limpar():
    entrada1.delete(0, tk.END)
    entrada2.delete(0, tk.END)
    valor.config(text="Resultado: ")
    ultima.config(text="Última conta: ")

janela = tk.Tk()
janela.title("Calculadora Da Thifany")
janela.geometry("400x430")
janela.configure(bg="#531F0B")
janela.resizable(False, False)

titulo = tk.Label(
    janela,
    text="Calculadora!",
    font=("Sitka Display Semibold", 25, "bold"),
    fg="#EEDAAF",
    bg="#531F0B"
)
titulo.pack(pady=15)

frame_numeros = tk.Frame(janela, bg="#531F0B")
frame_numeros.pack()

tk.Label(
    frame_numeros,
    text="Número 1:",
    fg="#EEDAAF",
    bg="#531F0B"
).grid(row=0, column=0, padx=10, pady=8)

entrada1 = tk.Entry(
    frame_numeros,
    font=("Arial", 12),
    bg="#EEDAAF",
    fg="#531F0B"
)
entrada1.grid(row=0, column=1, padx=10, pady=8)

tk.Label(
    frame_numeros,
    text="Número 2:",
    fg="#EEDAAF",
    bg="#531F0B"
).grid(row=1, column=0, padx=10, pady=8)

entrada2 = tk.Entry(
    frame_numeros,
    font=("Arial", 12),
    bg="#EEDAAF",
    fg="#531F0B"
)
entrada2.grid(row=1, column=1, padx=10, pady=8)

frame_botoes = tk.Frame(janela, bg="#531F0B")
frame_botoes.pack(pady=20)

botoes = [
    ("+", somar),
    ("-", subtrair),
    ("×", multiplicar),
    ("÷", dividir)
]

for coluna, (texto, comando) in enumerate(botoes):
    tk.Button(
        frame_botoes,
        text=texto,
        command=comando,
        width=6,
        bg="#EEDAAF",
        fg="#531F0B"
    ).grid(row=0, column=coluna, padx=5, pady=5)

tk.Button(
    frame_botoes,
    text="Potência **",
    command=potencia,
    width=18,
    bg="#EEDAAF",
    fg="#531F0B"
).grid(row=1, column=0, columnspan=4, pady=8)

frame_resultado = tk.Frame(janela, bg="#531F0B")
frame_resultado.pack(pady=5)

valor = tk.Label(
    frame_resultado,
    text="Resultado: ",
    font=("Arial", 14, "bold"),
    fg="#EEDAAF",
    bg="#531F0B"
)
valor.pack(pady=8)

ultima = tk.Label(
    frame_resultado,
    text="Última conta: ",
    font=("Arial", 10),
    fg="#EEDAAF",
    bg="#531F0B"
)
ultima.pack(pady=5)

tk.Button(
    frame_resultado,
    text="Limpar",
    command=limpar,
    width=12,
    bg="#EEDAAF",
    fg="#531F0B"
).pack(pady=10)

janela.mainloop()
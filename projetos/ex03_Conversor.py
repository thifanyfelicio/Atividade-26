import tkinter as tk
from tkinter import messagebox


def converter_celsius():
    try:
        celsius = float(entrada.get().replace(",", "."))
        fahrenheit = celsius * 9 / 5 + 32
        resultado.config(text=f"{celsius:.1f} °C = {fahrenheit:.1f} °F")

    except ValueError:
        messagebox.showerror("Erro", "Digite um número válido!")


def converter_fahrenheit():
    try:
        fahrenheit = float(entrada.get().replace(",", "."))
        celsius = (fahrenheit - 32) * 5 / 9
        resultado.config(text=f"{fahrenheit:.1f} °F = {celsius:.1f} °C")

    except ValueError:
        messagebox.showerror("Erro", "Digite um número válido!")


def limpar():
    entrada.delete(0, tk.END)
    resultado.config(text="")


janela = tk.Tk()
janela.title("Conversor de Temperatura")
janela.geometry("360x200")
janela.configure(bg="#531F0B")
janela.resizable(False, False)


label = tk.Label(
    janela,
    text="Celsius:",
    font=("Arial", 18, "bold"),
    fg="#EEDAAF",
    bg="#531F0B"
)
label.grid(row=0, column=0, padx=10, pady=15)


entrada = tk.Entry(
    janela,
    font=("Arial", 12),
    width=15
)
entrada.grid(row=0, column=1, padx=10, pady=15)


botao_converter = tk.Button(
    janela,
    text="Converter",
    command=converter_celsius,
    fg="#EEDAAF",
    bg="#531F0B"
)
botao_converter.grid(row=1, column=0, padx=10, pady=10)


botao_fahrenheit = tk.Button(
    janela,
    text="Fahrenheit → Celsius",
    command=converter_fahrenheit,
    fg="#EEDAAF",
    bg="#531F0B"
)
botao_fahrenheit.grid(row=1, column=1, padx=5, pady=10)

botao_limpar = tk.Button(
    janela,
    text="Limpar",
    command=limpar,
    fg="#EEDAAF",
    bg="#531F0B"
)
botao_limpar.grid(row=2, column=0, columnspan=2, pady=10)

resultado = tk.Label(
    janela,
    text="",
    font=("Arial", 14, "bold"),
    fg="#EEDAAF",
    bg="#531F0B"
)
resultado.grid(row=3, column=0, columnspan=2, pady=10)


janela.mainloop()

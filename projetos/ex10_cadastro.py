import tkinter as tk
from tkinter import ttk, messagebox

janela = tk.Tk()
janela.title("Ficha de Cadastro de Aluno")
janela.geometry("520x600")
janela.configure(bg="#531F0B")
janela.resizable(False, False)

nome_var = tk.StringVar()
turma_var = tk.StringVar()
periodo_var = tk.StringVar()
programacao_var = tk.BooleanVar()
redes_var = tk.BooleanVar()
design_var = tk.BooleanVar()
regras_var = tk.BooleanVar()

def cadastrar():
    nome = nome_var.get().strip()
    turma = turma_var.get()
    periodo = periodo_var.get()

    if not nome:
        messagebox.showwarning("Atenção", "Digite o nome completo!")
        return

    if not turma:
        messagebox.showwarning("Atenção", "Escolha uma turma!")
        return

    if not periodo:
        messagebox.showwarning("Atenção", "Escolha um período!")
        return

    if not regras_var.get():
        messagebox.showwarning("Atenção", "Aceite as regras!")
        return

    interesses = []

    if programacao_var.get():
        interesses.append("Programação")
    if redes_var.get():
        interesses.append("Redes")
    if design_var.get():
        interesses.append("Design")

    if not interesses:
        interesses_texto = "Nenhum"
    else:
        interesses_texto = ", ".join(interesses)

    mensagem = (
        f"Nome: {nome}\n"
        f"Turma: {turma}\n"
        f"Período: {periodo}\n"
        f"Interesses: {interesses_texto}"
    )

    messagebox.showinfo("Cadastro realizado", mensagem)
    lista_alunos.insert(tk.END, f"{nome} - {turma}")

def limpar():
    nome_var.set("")
    turma_var.set("")
    periodo_var.set("")
    programacao_var.set(False)
    redes_var.set(False)
    design_var.set(False)
    regras_var.set(False)

def remover():
    selecionado = lista_alunos.curselection()

    if not selecionado:
        messagebox.showwarning("Atenção", "Selecione um aluno!")
        return

    lista_alunos.delete(selecionado[0])

def sair():
    if messagebox.askyesno("Sair", "Deseja fechar o programa?"):
        janela.destroy()

tk.Label(
    janela,
    text="FICHA DE CADASTRO DE ALUNO",
    font=("Sitka Display Semibold", 25, "bold"),
    bg="#531F0B",
    fg="#EEDAAF"
).pack(pady=15)

frame = tk.Frame(janela, bg="#531F0B")
frame.pack(anchor="center")

tk.Label(
    frame,
    text="Nome completo:",
    bg="#531F0B",
    fg="#EEDAAF"
).pack(pady=4)

tk.Entry(
    frame,
    textvariable=nome_var,
    width=40,
    bg="#EEDAAF",
    fg="#531F0B",
    justify="center"
).pack()

tk.Label(
    frame,
    text="Turma:",
    bg="#531F0B",
    fg="#EEDAAF"
).pack(pady=6)

ttk.Combobox(
    frame,
    textvariable=turma_var,
    values=["1MI", "1MA", "1ML"],
    state="readonly",
    width=15,
    justify="center"
).pack()

tk.Label(
    frame,
    text="Período:",
    bg="#531F0B",
    fg="#EEDAAF"
).pack(pady=6)

frame_periodo = tk.Frame(frame, bg="#531F0B")
frame_periodo.pack()

for periodo in ["Manhã", "Tarde", "Noite"]:
    tk.Radiobutton(
        frame_periodo,
        text=periodo,
        variable=periodo_var,
        value=periodo,
        bg="#531F0B",
        fg="#EEDAAF",
        selectcolor="#531F0B",
        activebackground="#531F0B",
        activeforeground="#EEDAAF"
    ).pack(side="left", padx=5)

tk.Label(
    frame,
    text="Áreas de interesse:",
    bg="#531F0B",
    fg="#EEDAAF"
).pack(pady=6)

frame_interesses = tk.Frame(frame, bg="#531F0B")
frame_interesses.pack()

for texto, variavel in [
    ("Programação", programacao_var),
    ("Redes", redes_var),
    ("Design", design_var)
]:
    tk.Checkbutton(
        frame_interesses,
        text=texto,
        variable=variavel,
        bg="#531F0B",
        fg="#EEDAAF",
        selectcolor="#531F0B",
        activebackground="#531F0B",
        activeforeground="#EEDAAF"
    ).pack(side="left", padx=5)

tk.Checkbutton(
    frame,
    text="Li e aceito as regras",
    variable=regras_var,
    bg="#531F0B",
    fg="#EEDAAF",
    selectcolor="#531F0B",
    activebackground="#531F0B",
    activeforeground="#EEDAAF"
).pack(pady=10)

frame_botoes = tk.Frame(janela, bg="#531F0B")
frame_botoes.pack(pady=10)

tk.Button(
    frame_botoes,
    text="Cadastrar",
    command=cadastrar,
    bg="#EEDAAF",
    fg="#531F0B",
    width=12
).grid(row=0, column=0, padx=5)

tk.Button(
    frame_botoes,
    text="Limpar",
    command=limpar,
    bg="#EEDAAF",
    fg="#531F0B",
    width=12
).grid(row=0, column=1, padx=5)

tk.Button(
    frame_botoes,
    text="Sair",
    command=sair,
    bg="#EEDAAF",
    fg="#531F0B",
    width=12
).grid(row=0, column=2, padx=5)

tk.Label(
    janela,
    text="Alunos cadastrados:",
    font=("Arial", 12, "bold"),
    bg="#531F0B",
    fg="#EEDAAF"
).pack(pady=5)

lista_alunos = tk.Listbox(
    janela,
    width=45,
    height=6,
    bg="#EEDAAF",
    fg="#531F0B",
    justify="center"
)
lista_alunos.pack()

tk.Button(
    janela,
    text="Remover selecionado",
    command=remover,
    bg="#EEDAAF",
    fg="#531F0B",
    width=20
).pack(pady=10)

janela.mainloop()

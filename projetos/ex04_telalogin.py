
import tkinter as tk
from tkinter import messagebox

usuario_correto = "aluno"
senha_correta = "1234"
tentativas = 0

def entrar():
    global tentativas

    usuario = entrada_usuario.get()
    senha = entrada_senha.get()

    if usuario == "" or senha == "":
        messagebox.showwarning(
            "Atenção",
            "Preencha todos os campos"
        )

    elif usuario == usuario_correto and senha == senha_correta:
        messagebox.showinfo(
            "Login",
            "Bem-vindo(a), aluno!"
        )

    else:
        tentativas += 1

        messagebox.showerror(
            "Erro",
            "Usuário ou senha incorretos"
        )

        if tentativas == 3:
            messagebox.showerror(
                "Bloqueado",
                "Você atingiu 3 tentativas. O programa será fechado."
            )
            janela.destroy()

def limpar():
    entrada_usuario.delete(0, tk.END)
    entrada_senha.delete(0, tk.END)

janela = tk.Tk()
janela.title("Tela de Login")
janela.geometry("360x260")
janela.configure(bg="#531F0B")
janela.resizable(False, False)

titulo = tk.Label(
    janela,
    text="LOGIN",
    font=("Arial", 20, "bold"),
    fg="#EEDAAF",
    bg="#531F0B"
)
titulo.grid(row=0, column=1, columnspan=1, pady=15)

label_usuario = tk.Label(
    janela,
    text="Usuário:",
    fg="#EEDAAF",
    bg="#531F0B",
    font=("Arial", 11)
)
label_usuario.grid(row=1, column=0, padx=10, pady=5)

entrada_usuario = tk.Entry(
    janela,
    font=("Arial", 11)
)
entrada_usuario.grid(row=1, column=1, padx=10, pady=5)

label_senha = tk.Label(
    janela,
    text="Senha:",
    fg="#EEDAAF",
    bg="#531F0B",
    font=("Arial", 11)
)
label_senha.grid(row=2, column=0, padx=10, pady=5)

entrada_senha = tk.Entry(
    janela,
    font=("Arial", 11),
    show="*"
)
entrada_senha.grid(row=2, column=1, padx=10, pady=5)

botao_entrar = tk.Button(
    janela,
    text="Entrar",
    command=entrar,
    fg="#531F0B",
    bg="#EEDAAF",
    width=10
)
botao_entrar.grid(row=3, column=0, pady=20)

botao_limpar = tk.Button(
    janela,
    text="Limpar",
    command=limpar,
    fg="#531F0B",
    bg="#EEDAAF",
    width=10
)
botao_limpar.grid(row=3, column=2, pady=20)

# Executar janela
janela.mainloop()

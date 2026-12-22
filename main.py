import tkinter as tk
from tkinter import ttk, messagebox
import database


# Criar janela principal
janela = tk.Tk()
janela.title("Sistema de Gestão de Equipamentos Informáticos")
janela.geometry("900x600")
janela.resizable(False, False)


# Título
titulo = tk.Label(
    janela,
    text="Sistema de Gestão de Equipamentos Informáticos",
    font=("Arial", 18, "bold")
)
titulo.pack(pady=20)


# Formulário
formulario = tk.LabelFrame(
    janela,
    text="Registar Equipamento",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=15
)
formulario.pack(padx=20, pady=10, fill="x")


tk.Label(formulario, text="Tipo:").grid(row=0, column=0, padx=10, pady=10)
entrada_tipo = tk.Entry(formulario, width=20)
entrada_tipo.grid(row=0, column=1)


tk.Label(formulario, text="Marca:").grid(row=0, column=2, padx=10, pady=10)
entrada_marca = tk.Entry(formulario, width=20)
entrada_marca.grid(row=0, column=3)


tk.Label(formulario, text="Modelo:").grid(row=1, column=0, padx=10, pady=10)
entrada_modelo = tk.Entry(formulario, width=20)
entrada_modelo.grid(row=1, column=1)


tk.Label(formulario, text="Estado:").grid(row=1, column=2, padx=10, pady=10)
entrada_estado = ttk.Combobox(
    formulario,
    values=["Disponível", "Em utilização", "Em manutenção"],
    width=18,
    state="readonly"
)
entrada_estado.grid(row=1, column=3)

# Barra de pesquisa
barra_pesquisa = tk.Frame(janela)
barra_pesquisa.pack(pady=10)

tk.Label(
    barra_pesquisa,
    text="Pesquisar equipamento:",
    font=("Arial", 10)
).pack(side="left", padx=5)

entrada_pesquisa = tk.Entry(barra_pesquisa, width=30)
entrada_pesquisa.pack(side="left", padx=5)


def pesquisar():
    termo = entrada_pesquisa.get()

    for item in tabela.get_children():
        tabela.delete(item)

    resultados = database.pesquisar_equipamentos(termo)

    for equipamento in resultados:
        tabela.insert("", "end", values=equipamento)


def limpar_pesquisa():
    entrada_pesquisa.delete(0, tk.END)
    atualizar_lista()


tk.Button(
    barra_pesquisa,
    text="Pesquisar",
    command=pesquisar
).pack(side="left", padx=5)

tk.Button(
    barra_pesquisa,
    text="Mostrar todos",
    command=limpar_pesquisa
).pack(side="left", padx=5)

# Painel de estatísticas
painel = tk.LabelFrame(
    janela,
    text="Estatísticas dos Equipamentos",
    font=("Arial", 11, "bold"),
    padx=15,
    pady=10
)
painel.pack(padx=20, pady=10, fill="x")


texto_total = tk.Label(
    painel,
    text="Total: 0",
    font=("Arial", 11, "bold")
)
texto_total.pack(side="left", padx=20)


texto_disponiveis = tk.Label(
    painel,
    text="Disponíveis: 0",
    font=("Arial", 11)
)
texto_disponiveis.pack(side="left", padx=20)


texto_utilizacao = tk.Label(
    painel,
    text="Em utilização: 0",
    font=("Arial", 11)
)
texto_utilizacao.pack(side="left", padx=20)


texto_manutencao = tk.Label(
    painel,
    text="Em manutenção: 0",
    font=("Arial", 11)
)
texto_manutencao.pack(side="left", padx=20)

# Lista de equipamentos
tk.Label(
    janela,
    text="Equipamentos Registados",
    font=("Arial", 13, "bold")
).pack(pady=10)


colunas = ("ID", "Tipo", "Marca", "Modelo", "Estado")

tabela = ttk.Treeview(
    janela,
    columns=colunas,
    show="headings",
    height=10
)

for coluna in colunas:
    tabela.heading(coluna, text=coluna)
    tabela.column(coluna, width=150)

tabela.pack(padx=20, fill="x")


# Função para atualizar a tabela
def atualizar_lista():
    for item in tabela.get_children():
        tabela.delete(item)

    for equipamento in database.consultar_equipamentos():
        tabela.insert("", "end", values=equipamento)

    # Atualizar estatísticas
    total, estados = database.contar_equipamentos()

    contagem = {
        "Disponível": 0,
        "Em utilização": 0,
        "Em manutenção": 0
    }

    for estado, quantidade in estados:
        contagem[estado] = quantidade

    texto_total.config(text=f"Total: {total}")
    texto_disponiveis.config(
        text=f"Disponíveis: {contagem['Disponível']}"
    )
    texto_utilizacao.config(
        text=f"Em utilização: {contagem['Em utilização']}"
    )
    texto_manutencao.config(
        text=f"Em manutenção: {contagem['Em manutenção']}"
    )

# Função para adicionar equipamento
def adicionar():
    tipo = entrada_tipo.get()
    marca = entrada_marca.get()
    modelo = entrada_modelo.get()
    estado = entrada_estado.get()

    if not tipo or not marca or not modelo or not estado:
        messagebox.showwarning(
            "Atenção",
            "Preencha todos os campos!"
        )
        return

    database.adicionar_equipamento(tipo, marca, modelo, estado)

    messagebox.showinfo("Sucesso", "Equipamento registado!")

    entrada_tipo.delete(0, tk.END)
    entrada_marca.delete(0, tk.END)
    entrada_modelo.delete(0, tk.END)
    entrada_estado.set("")

    atualizar_lista()

# Função para editar equipamento
def editar():
    selecionado = tabela.selection()

    if not selecionado:
        messagebox.showwarning(
            "Atenção",
            "Selecione um equipamento para editar."
        )
        return

    equipamento = tabela.item(selecionado[0], "values")

    id_equipamento = equipamento[0]

    janela_edicao = tk.Toplevel(janela)
    janela_edicao.title("Editar Equipamento")
    janela_edicao.geometry("350x350")

    tk.Label(janela_edicao, text="Tipo:").pack(pady=5)
    campo_tipo = tk.Entry(janela_edicao)
    campo_tipo.pack()
    campo_tipo.insert(0, equipamento[1])

    tk.Label(janela_edicao, text="Marca:").pack(pady=5)
    campo_marca = tk.Entry(janela_edicao)
    campo_marca.pack()
    campo_marca.insert(0, equipamento[2])

    tk.Label(janela_edicao, text="Modelo:").pack(pady=5)
    campo_modelo = tk.Entry(janela_edicao)
    campo_modelo.pack()
    campo_modelo.insert(0, equipamento[3])

    tk.Label(janela_edicao, text="Estado:").pack(pady=5)

    campo_estado = ttk.Combobox(
        janela_edicao,
        values=["Disponível", "Em utilização", "Em manutenção"],
        state="readonly"
    )
    campo_estado.pack()
    campo_estado.set(equipamento[4])

    def guardar_edicao():
        if not campo_tipo.get() or not campo_marca.get() or not campo_modelo.get() or not campo_estado.get():
            messagebox.showwarning(
                "Atenção",
                "Preencha todos os campos!"
            )
            return

        database.editar_equipamento(
            id_equipamento,
            campo_tipo.get(),
            campo_marca.get(),
            campo_modelo.get(),
            campo_estado.get()
        )

        atualizar_lista()
        janela_edicao.destroy()

        messagebox.showinfo(
            "Sucesso",
            "Equipamento atualizado!"
        )

    tk.Button(
        janela_edicao,
        text="Guardar Alterações",
        command=guardar_edicao
    ).pack(pady=20)






# Função para eliminar equipamento
def eliminar():
    selecionado = tabela.selection()

    if not selecionado:
        messagebox.showwarning(
            "Atenção",
            "Selecione um equipamento para eliminar."
        )
        return

    equipamento = tabela.item(selecionado[0], "values")
    equipamento_id = equipamento[0]

    database.eliminar_equipamento(equipamento_id)

    atualizar_lista()

    messagebox.showinfo("Sucesso", "Equipamento eliminado!")


# Botões
botoes = tk.Frame(janela)
botoes.pack(pady=15)

tk.Button(
    botoes,
    text="Adicionar Equipamento",
    command=adicionar,
    bg="#2E8B57",
    fg="white",
    width=22
).pack(side="left", padx=10)

tk.Button(
    botoes,
    text="Eliminar Equipamento",
    command=eliminar,
    bg="#B22222",
    fg="white",
    width=22
).pack(side="left", padx=10)

tk.Button(
    botoes,
    text="Editar Equipamento",
    command=editar,
    bg="#4169E1",
    fg="white",
    width=22
).pack(side="left", padx=10)




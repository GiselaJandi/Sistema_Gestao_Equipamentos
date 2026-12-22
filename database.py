import sqlite3


def ligar_base_dados():
    conexao = sqlite3.connect("equipamentos.db")
    return conexao


def criar_tabela():
    conexao = ligar_base_dados()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS equipamentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo TEXT NOT NULL,
            marca TEXT NOT NULL,
            modelo TEXT NOT NULL,
            estado TEXT NOT NULL
        )
    """)

    conexao.commit()
    conexao.close()


def adicionar_equipamento(tipo, marca, modelo, estado):
    conexao = ligar_base_dados()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO equipamentos (tipo, marca, modelo, estado)
        VALUES (?, ?, ?, ?)
    """, (tipo, marca, modelo, estado))

    conexao.commit()
    conexao.close()


def consultar_equipamentos():
    conexao = ligar_base_dados()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM equipamentos")
    equipamentos = cursor.fetchall()

    conexao.close()
    return equipamentos


def eliminar_equipamento(id):
    conexao = ligar_base_dados()
    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM equipamentos WHERE id = ?", (id,)
    )

    conexao.commit()
    conexao.close()


def pesquisar_equipamentos(pesquisa):
    conexao = ligar_base_dados()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT * FROM equipamentos
        WHERE tipo LIKE ?
        OR marca LIKE ?
        OR modelo LIKE ?
        OR estado LIKE ?
    """, (
        f"%{pesquisa}%",
        f"%{pesquisa}%",
        f"%{pesquisa}%",
        f"%{pesquisa}%"
    ))

    resultados = cursor.fetchall()
    conexao.close()

    return resultados

def editar_equipamento(id, tipo, marca, modelo, estado):
    conexao = ligar_base_dados()
    cursor = conexao.cursor()

    cursor.execute("""
        UPDATE equipamentos
        SET tipo = ?, marca = ?, modelo = ?, estado = ?
        WHERE id = ?
    """, (tipo, marca, modelo, estado, id))

    conexao.commit()
    conexao.close()

def contar_equipamentos():
    conexao = ligar_base_dados()
    cursor = conexao.cursor()

    cursor.execute("SELECT COUNT(*) FROM equipamentos")
    total = cursor.fetchone()[0]

    cursor.execute("""
        SELECT estado, COUNT(*)
        FROM equipamentos
        GROUP BY estado
    """)
    estados = cursor.fetchall()
    conexao.close()
    return total, estados



criar_tabela()

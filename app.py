from flask import Flask, render_template_string, request, redirect, url_for
import database

app = Flask(__name__)
@app.route("/adicionar", methods=["POST"])
def adicionar():
    tipo = request.form.get("tipo", "").strip()
    marca = request.form.get("marca", "").strip()
    modelo = request.form.get("modelo", "").strip()
    estado = request.form.get("estado", "").strip()

    estados_validos = [
        "Disponível",
        "Em utilização",
        "Em manutenção"
    ]
    if tipo and marca and modelo and estado in estados_validos:
        database.adicionar_equipamento(
            tipo, marca, modelo, estado
        )

    return redirect(url_for("inicio"))
@app.route("/eliminar/<int:id>", methods=["POST"])
def eliminar(id):
    database.eliminar_equipamento(id)
    return redirect(url_for("inicio"))

@app.route("/editar/<int:id>", methods=["POST"])
def editar(id):
    tipo = request.form.get("tipo", "").strip()
    marca = request.form.get("marca", "").strip()
    modelo = request.form.get("modelo", "").strip()
    estado = request.form.get("estado", "").strip()

    estados_validos = [
        "Disponível",
        "Em utilização",
        "Em manutenção"
    ]

    if tipo and marca and modelo and estado in estados_validos:
        database.editar_equipamento(
            id, tipo, marca, modelo, estado
        )

    return redirect(url_for("inicio"))


HTML = """
<!DOCTYPE html>
<html lang="pt">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Gestão Tech</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: Arial, sans-serif;
        }

        body {
            background: #f7f1f4;
            color: #381321;
        }

        header {
            background: #481126;
            color: white;
            padding: 25px 40px;
        }

        header h1 {
            font-size: 28px;
            letter-spacing: 1px;
        }

        header p {
            color: #e7c4d2;
            margin-top: 6px;
        }

        .container {
            max-width: 1200px;
            margin: 35px auto;
            padding: 0 25px;
        }

        .boas-vindas {
            margin-bottom: 25px;
        }

        .boas-vindas h2 {
            font-size: 27px;
            margin-bottom: 8px;
        }

        .estatisticas {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 18px;
            margin-bottom: 30px;
        }

        .cartao {
            background: white;
            padding: 25px;
            border-radius: 14px;
            border-left: 5px solid #702541;
            box-shadow: 0 4px 15px #48112612;
        }

        .cartao h3 {
            font-size: 30px;
            color: #702541;
            margin-bottom: 8px;
        }

        .cartao p {
            color: #777;
        }

        .conteudo {
            background: white;
            padding: 25px;
            border-radius: 14px;
            box-shadow: 0 4px 15px #48112612;
        }

        .conteudo h2 {
            margin-bottom: 20px;
        }

        table {
            width: 100%;
            border-collapse: collapse;
        }

        th, td {
            padding: 15px;
            text-align: left;
            border-bottom: 1px solid #eee;
        }

        th {
            background: #481126;
            color: white;
        }

        tr:hover {
            background: #faf3f6;
        }

        .estado {
            color: #702541;
            font-weight: bold;
        }

        @media (max-width: 750px) {
            .estatisticas {
                grid-template-columns: repeat(2, 1fr);
            }

            .conteudo {
                overflow-x: auto;
            }
        }

        @media (max-width: 450px) {
            .estatisticas {
                grid-template-columns: 1fr;
            }
        }
        .formulario {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 15px;
    margin-bottom: 30px;
}

.formulario input,
.formulario select {
    padding: 14px;
    border: 1px solid #e1cbd4;
    border-radius: 8px;
    font-size: 14px;
    outline-color: #702541;
    background: white;
}

.formulario button {
    background: #651D3A;
    color: white;
    padding: 14px;
    border: none;
    border-radius: 8px;
    font-weight: bold;
    cursor: pointer;
}

.formulario button:hover {
    background: #8D3456;
}

@media (max-width: 600px) {
    .formulario {
        grid-template-columns: 1fr;
    }
}
.btn-eliminar {
    background: #A83250;
    color: white;
    border: none;
    padding: 9px 15px;
    border-radius: 7px;
    cursor: pointer;
    font-weight: bold;
}

.btn-eliminar:hover {
    background: #75152F;
}

.form-editar {
    display: flex;
    flex-direction: column;
    gap: 7px;
    margin-bottom: 10px;
}

.form-editar input,
.form-editar select {
    padding: 8px;
    border: 1px solid #e1cbd4;
    border-radius: 6px;
}

.barra-pesquisa {
    display: flex;
    gap: 10px;
    margin: 20px 0;
    flex-wrap: wrap;
}

.barra-pesquisa input {
    flex: 1;
    min-width: 200px;
    padding: 13px;
    border: 1px solid #d8b8c5;
    border-radius: 8px;
    font-size: 14px;
}

.barra-pesquisa button {
    background: #651D3A;
    color: white;
    border: none;
    padding: 13px 20px;
    border-radius: 8px;
    cursor: pointer;
}

.btn-limpar {
    background: #eee3e8;
    color: #651D3A;
    padding: 13px 18px;
    border-radius: 8px;
    text-decoration: none;
    font-weight: bold;
}
    </style>
</head>

<body>

<header>
    <h1>GESTÃO TECH</h1>
    <p>Sistema de Gestão de Equipamentos Informáticos</p>
</header>

<div class="container">

    <div class="boas-vindas">
        <h2>Painel de Controlo</h2>
        <p>Bem-vinda ao teu sistema de gestão!</p>
    </div>

    <div class="estatisticas">
        <div class="cartao">
            <h3>{{ total }}</h3>
            <p>Total de equipamentos</p>
        </div>

        <div class="cartao">
            <h3>{{ disponiveis }}</h3>
            <p>Disponíveis</p>
        </div>

        <div class="cartao">
            <h3>{{ utilizacao }}</h3>
            <p>Em utilização</p>
        </div>

        <div class="cartao">
            <h3>{{ manutencao }}</h3>
            <p>Em manutenção</p>
        </div>
    </div>

<div class="conteudo">

    <h2>Registar Novo Equipamento</h2>

    <form action="/adicionar" method="POST" class="formulario">

        <input type="text" name="tipo"
               placeholder="Tipo de equipamento" required>

        <input type="text" name="marca"
               placeholder="Marca" required>

        <input type="text" name="modelo"
               placeholder="Modelo" required>

        <select name="estado" required>
            <option value="">Selecionar estado</option>
            <option value="Disponível">Disponível</option>
            <option value="Em utilização">Em utilização</option>
            <option value="Em manutenção">Em manutenção</option>
        </select>

        <button type="submit">+ Adicionar Equipamento</button>

    </form>

    <h2>Equipamentos Registados</h2>

    <form action="/" method="GET" class="barra-pesquisa">

    <input
        type="text"
        name="pesquisa"
        placeholder="Pesquisar por tipo, marca, modelo ou estado..."
        value="{{ request.args.get('pesquisa', '') }}"
    >

    <button type="submit">Pesquisar</button>

    <a href="/" class="btn-limpar">Limpar</a>

</form>

        <table>
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Tipo</th>
                    <th>Marca</th>
                    <th>Modelo</th>
                    <th>Estado</th>
                </tr>
            </thead>

            
   <tbody>
    {% for equipamento in equipamentos %}
    <tr>
        <td>{{ equipamento[0] }}</td>
        <td>{{ equipamento[1] }}</td>
        <td>{{ equipamento[2] }}</td>
        <td>{{ equipamento[3] }}</td>
        <td class="estado">{{ equipamento[4] }}</td>

        <td>
            <form action="/editar/{{ equipamento[0] }}" method="POST" class="form-editar">
                <input type="text" name="tipo" value="{{ equipamento[1] }}" required>
                <input type="text" name="marca" value="{{ equipamento[2] }}" required>
                <input type="text" name="modelo" value="{{ equipamento[3] }}" required>

                <select name="estado" required>
                    <option value="Disponível" {% if equipamento[4] == "Disponível" %}selected{% endif %}>Disponível</option>
                    <option value="Em utilização" {% if equipamento[4] == "Em utilização" %}selected{% endif %}>Em utilização</option>
                    <option value="Em manutenção" {% if equipamento[4] == "Em manutenção" %}selected{% endif %}>Em manutenção</option>
                </select>

                <button type="submit" class="btn-editar">Guardar alterações</button>
            </form>

            <form action="/eliminar/{{ equipamento[0] }}" method="POST"
                  onsubmit="return confirm('Tens a certeza que queres eliminar este equipamento?');">
                <button type="submit" class="btn-eliminar">Eliminar</button>
            </form>
        </td>
    </tr>
    {% endfor %}
</tbody>


        </table>
    </div>

</div>

</body>
</html>
"""

@app.route("/")
def inicio():
    total, estados = database.contar_equipamentos()

    contagem = {
        "Disponível": 0,
        "Em utilização": 0,
        "Em manutenção": 0
    }

    for estado, quantidade in estados:
        contagem[estado] = quantidade

    pesquisa = request.args.get("pesquisa", "").strip()

    if pesquisa:
        equipamentos = database.pesquisar_equipamentos(pesquisa)
    else:
        equipamentos = database.consultar_equipamentos()

    return render_template_string(
        HTML,
        total=total,
        disponiveis=contagem["Disponível"],
        utilizacao=contagem["Em utilização"],
        manutencao=contagem["Em manutenção"],
        equipamentos=equipamentos
    )
    if __name__ == "__main__":
        app.run(debug=True)

# Carregar equipamentos existentes


# Executar aplicação
if __name__ == "__main__":
   app.run(debug=True)
   
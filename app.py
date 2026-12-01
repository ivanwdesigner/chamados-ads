
from flask import Flask, jsonify, request

app = Flask(__name__)

# Armazenamento dos chamados em memória
chamados = {}

# Identificador automático
proximo_id = 1


# Rota inicial
@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensagem": "API de chamados em funcionamento"
    })


# Cadastrar chamado
@app.route("/chamados", methods=["POST"])
def cadastrar_chamado():
    global proximo_id

    dados = request.get_json()

    chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto"
    }

    chamados[proximo_id] = chamado
    proximo_id += 1

    return jsonify(chamado), 201


# Listar todos os chamados
@app.route("/chamados", methods=["GET"])
def listar_chamados():
    return jsonify(list(chamados.values())), 200


# Consultar chamado por ID
@app.route("/chamados/<int:id>", methods=["GET"])
def consultar_chamado(id):
    chamado = chamados.get(id)

    if chamado is None:
        return jsonify({
            "mensagem": "Chamado não encontrado"
        }), 404

    return jsonify(chamado), 200

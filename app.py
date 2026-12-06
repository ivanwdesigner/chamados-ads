
from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)

# Configuração da interface Swagger.
app.config["SWAGGER"] = {
    "uiversion": 3
}

# Template explícito para garantir Swagger 2.0.
swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "Documentação da API de gerenciamento de chamados.",
        "version": "1.0.0"
    },
    "basePath": "/",
    "schemes": ["http", "https"],
    "consumes": ["application/json"],
    "produces": ["application/json"]
}

# Inicializa o Flasgger utilizando o template Swagger 2.0.
Swagger(app, template=swagger_template)

# Armazenamento em memória.
# Os dados são perdidos quando o servidor é reiniciado.
chamados = {}
proximo_id = 1


@app.route("/", methods=["GET"])
def inicio():
    """
    Rota inicial da API.
    ---
    tags:
      - Geral
    summary: Verifica o funcionamento da API.
    description: Retorna uma mensagem informando que a API está funcionando.
    responses:
      200:
        description: API em funcionamento.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: API de chamados em funcionamento
    """
    return jsonify({
        "mensagem": "API de chamados em funcionamento"
    }), 200


@app.route("/chamados", methods=["POST"])
def cadastrar_chamado():
    """
    Cadastra um novo chamado.
    ---
    tags:
      - Chamados
    summary: Cadastra um chamado.
    description: Cria um novo chamado, atribuindo automaticamente um ID e o status inicial aberto.
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - in: body
        name: chamado
        required: true
        description: Dados necessários para cadastrar o chamado.
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado cadastrado com sucesso.
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
      400:
        description: Corpo JSON ausente ou com campos obrigatórios faltando.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Informe um JSON com titulo, descricao, solicitante e prioridade.
    """
    global proximo_id

    dados = request.get_json(silent=True)

    campos = (
        "titulo",
        "descricao",
        "solicitante",
        "prioridade"
    )

    if not isinstance(dados, dict) or any(
        campo not in dados for campo in campos
    ):
        return jsonify({
            "mensagem": (
                "Informe um JSON com titulo, descricao, "
                "solicitante e prioridade."
            )
        }), 400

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


@app.route("/chamados", methods=["GET"])
def listar_chamados():
    """
    Lista todos os chamados cadastrados.
    ---
    tags:
      - Chamados
    summary: Lista os chamados.
    description: Retorna todos os chamados cadastrados. Se não houver registros, retorna um array vazio.
    produces:
      - application/json
    responses:
      200:
        description: Lista de chamados retornada com sucesso.
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              titulo:
                type: string
                example: Impressora sem conexão
              descricao:
                type: string
                example: A impressora do laboratório não aparece na rede.
              solicitante:
                type: string
                example: Ana
              prioridade:
                type: string
                example: media
              status:
                type: string
                example: aberto
    """
    return jsonify(list(chamados.values())), 200


@app.route("/chamados/<int:id>", methods=["GET"])
def consultar_chamado(id):
    """
    Consulta um chamado pelo identificador.
    ---
    tags:
      - Chamados
    summary: Consulta um chamado.
    description: Retorna os dados de um chamado específico utilizando seu ID.
    produces:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado.
    responses:
      200:
        description: Chamado encontrado.
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
      404:
        description: Chamado não encontrado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    chamado = chamados.get(id)

    if chamado is None:
        return jsonify({
            "mensagem": "Chamado não encontrado"
        }), 404

    return jsonify(chamado), 200


@app.route("/chamados/<int:id>", methods=["PUT"])
def atualizar_chamado(id):
    """
    Atualiza um chamado existente.
    ---
    tags:
      - Chamados
    summary: Atualiza um chamado.
    description: Atualiza os campos editáveis do chamado indicado, preservando seu ID e os demais registros.
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado que será atualizado.
      - in: body
        name: chamado
        required: true
        description: Dados atualizados do chamado.
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora do laboratório
            descricao:
              type: string
              example: Equipamento voltou a apresentar falha de conexão.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em_atendimento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado com sucesso. O identificador original é preservado.
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora do laboratório
            descricao:
              type: string
              example: Equipamento voltou a apresentar falha de conexão.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em_atendimento
            prioridade:
              type: string
              example: alta
      400:
        description: Corpo JSON ausente ou com campos obrigatórios faltando.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Informe titulo, descricao, solicitante, status e prioridade.
      404:
        description: Chamado não encontrado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    chamado = chamados.get(id)

    if chamado is None:
        return jsonify({
            "mensagem": "Chamado não encontrado"
        }), 404

    dados = request.get_json(silent=True)

    campos = (
        "titulo",
        "descricao",
        "solicitante",
        "status",
        "prioridade"
    )

    if not isinstance(dados, dict) or any(
        campo not in dados for campo in campos
    ):
        return jsonify({
            "mensagem": (
                "Informe titulo, descricao, solicitante, "
                "status e prioridade."
            )
        }), 400

    # Atualiza somente os campos editáveis.
    # O ID original permanece preservado.
    for campo in campos:
        chamado[campo] = dados[campo]

    return jsonify(chamado), 200


@app.route("/chamados/<int:id>", methods=["DELETE"])
def excluir_chamado(id):
    """
    Exclui um chamado pelo identificador.
    ---
    tags:
      - Chamados
    summary: Exclui um chamado.
    description: Remove o chamado indicado da memória. Em caso de sucesso, retorna HTTP 204 sem corpo.
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado que será removido.
    responses:
      204:
        description: Chamado removido com sucesso. Resposta sem corpo.
      404:
        description: Chamado não encontrado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    if id not in chamados:
        return jsonify({
            "mensagem": "Chamado não encontrado"
        }), 404

    del chamados[id]

    return "", 204


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )

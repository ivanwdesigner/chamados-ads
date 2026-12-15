
import sqlite3
from pathlib import Path

from flask import Flask, jsonify, request, g
from flasgger import Swagger


app = Flask(__name__)


# ==================================================
# CONFIGURAÇÃO DO BANCO DE DADOS SQLITE
# ==================================================

app.config["DATABASE"] = str(
    Path(app.instance_path) / "chamados.sqlite"
)

Path(app.instance_path).mkdir(
    parents=True, exist_ok=True
)


def get_db():
    """Abre uma conexão com o banco de dados."""
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row

    return g.db


@app.teardown_appcontext
def fechar_db(exception=None):
    """Fecha a conexão ao finalizar o contexto."""
    db = g.pop("db", None)

    if db is not None:
        db.close()


def init_db():
    """Inicializa o banco sem excluir registros existentes."""
    db = get_db()

    with app.open_resource("schema.sql") as arquivo:
        db.executescript(arquivo.read().decode("utf-8"))

    db.commit()


@app.cli.command("init-db")
def init_db_command():
    """Comando para inicializar o banco de dados."""
    init_db()
    print("Banco de dados inicializado com sucesso.")


# ==================================================
# CONFIGURAÇÃO DA DOCUMENTAÇÃO SWAGGER
# ==================================================

app.config["SWAGGER"] = {
    "title": "API de Chamados de Suporte",
    "uiversion": 3,
}

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "API REST com persistência em SQLite.",
        "version": "4.0.0",
    },
    "definitions": {
        "Chamado": {
            "type": "object",
            "properties": {
                "id": {
                    "type": "integer",
                    "example": 10,
                },
                "titulo": {
                    "type": "string",
                    "example": "Impressora sem conexão",
                },
                "descricao": {
                    "type": "string",
                    "example": "A impressora não aparece na rede.",
                },
                "solicitante": {
                    "type": "string",
                    "example": "Ana",
                },
                "prioridade": {
                    "type": "string",
                    "example": "media",
                },
                "status": {
                    "type": "string",
                    "example": "aberto",
                },
            },
        },
        "Erro": {
            "type": "object",
            "properties": {
                "mensagem": {
                    "type": "string",
                },
            },
        },
    },
}

Swagger(app, template=swagger_template)


# ==================================================
# FUNÇÕES AUXILIARES
# ==================================================

def buscar_chamado(id):
    """Consulta um chamado pelo ID no SQLite."""
    db = get_db()

    return db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (id,),
    ).fetchone()


def validar_campos(dados, campos):
    """Verifica os campos obrigatórios do JSON."""
    if not isinstance(dados, dict):
        return False

    return all(
        campo in dados
        and isinstance(dados[campo], str)
        and dados[campo].strip()
        for campo in campos
    )


# ==================================================
# ROTA INICIAL
# ==================================================

@app.route("/", methods=["GET"])
def inicio():
    """Rota inicial da API.
    ---
    tags:
      - Geral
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


# ==================================================
# POST - CADASTRAR CHAMADO
# ==================================================

@app.route("/chamados", methods=["POST"])
def cadastrar_chamado():
    """Cadastra um novo chamado no SQLite.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - in: body
        name: chamado
        required: true
        description: Dados necessários para cadastrar um chamado.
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
          $ref: '#/definitions/Chamado'
      400:
        description: Corpo JSON ausente ou inválido.
        schema:
          $ref: '#/definitions/Erro'
    """
    dados = request.get_json(silent=True)

    campos = (
        "titulo",
        "descricao",
        "solicitante",
        "prioridade",
    )

    if not validar_campos(dados, campos):
        return jsonify({
            "mensagem": (
                "Informe um JSON com titulo, descricao, "
                "solicitante e prioridade."
            )
        }), 400

    db = get_db()

    cursor = db.execute(
        """
        INSERT INTO chamados (
            titulo,
            descricao,
            solicitante,
            prioridade,
            status
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            dados["titulo"],
            dados["descricao"],
            dados["solicitante"],
            dados["prioridade"],
            "aberto",
        ),
    )

    id_criado = cursor.lastrowid

    chamado = buscar_chamado(id_criado)

    db.commit()

    return jsonify(dict(chamado)), 201


# ==================================================
# GET - LISTAR TODOS OS CHAMADOS
# ==================================================

@app.route("/chamados", methods=["GET"])
def listar_chamados():
    """Lista todos os chamados cadastrados no SQLite.
    ---
    tags:
      - Chamados
    produces:
      - application/json
    responses:
      200:
        description: Lista de chamados ou array vazio.
        schema:
          type: array
          items:
            $ref: '#/definitions/Chamado'
    """
    db = get_db()

    registros = db.execute(
        "SELECT * FROM chamados ORDER BY id"
    ).fetchall()

    chamados = [
        dict(registro) for registro in registros
    ]

    return jsonify(chamados), 200


# ==================================================
# GET - CONSULTAR CHAMADO POR ID
# ==================================================

@app.route("/chamados/<int:id>", methods=["GET"])
def consultar_chamado(id):
    """Consulta um chamado pelo identificador.
    ---
    tags:
      - Chamados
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
          $ref: '#/definitions/Chamado'
      404:
        description: Chamado não encontrado.
        schema:
          $ref: '#/definitions/Erro'
    """
    chamado = buscar_chamado(id)

    if chamado is None:
        return jsonify({
            "mensagem": "Chamado não encontrado"
        }), 404

    return jsonify(dict(chamado)), 200


# ==================================================
# PUT - ATUALIZAR CHAMADO
# ==================================================

@app.route("/chamados/<int:id>", methods=["PUT"])
def atualizar_chamado(id):
    """Atualiza os campos de um chamado existente.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado.
      - in: body
        name: chamado
        required: true
        description: Novos valores dos campos editáveis.
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
            - status
          properties:
            titulo:
              type: string
              example: Impressora do laboratório
            descricao:
              type: string
              example: Equipamento voltou a apresentar falha.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: alta
            status:
              type: string
              example: em_atendimento
    responses:
      200:
        description: Chamado atualizado com ID preservado.
        schema:
          $ref: '#/definitions/Chamado'
      400:
        description: Corpo JSON ausente ou inválido.
        schema:
          $ref: '#/definitions/Erro'
      404:
        description: Chamado não encontrado.
        schema:
          $ref: '#/definitions/Erro'
    """
    chamado = buscar_chamado(id)

    if chamado is None:
        return jsonify({
            "mensagem": "Chamado não encontrado"
        }), 404

    dados = request.get_json(silent=True)

    campos = (
        "titulo",
        "descricao",
        "solicitante",
        "prioridade",
        "status",
    )

    if not validar_campos(dados, campos):
        return jsonify({
            "mensagem": (
                "Informe titulo, descricao, solicitante, "
                "status e prioridade."
            )
        }), 400

    db = get_db()

    cursor = db.execute(
        """
        UPDATE chamados
        SET titulo = ?,
            descricao = ?,
            solicitante = ?,
            prioridade = ?,
            status = ?
        WHERE id = ?
        """,
        (
            dados["titulo"],
            dados["descricao"],
            dados["solicitante"],
            dados["prioridade"],
            dados["status"],
            id,
        ),
    )

    if cursor.rowcount == 0:
        db.rollback()

        return jsonify({
            "mensagem": "Chamado não encontrado"
        }), 404

    chamado_atualizado = buscar_chamado(id)

    db.commit()

    return jsonify(dict(chamado_atualizado)), 200


# ==================================================
# DELETE - EXCLUIR CHAMADO
# ==================================================

@app.route("/chamados/<int:id>", methods=["DELETE"])
def excluir_chamado(id):
    """Remove um chamado do banco de dados pelo ID.
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado.
    responses:
      204:
        description: Chamado removido com sucesso. Sem corpo.
      404:
        description: Chamado não encontrado.
        schema:
          $ref: '#/definitions/Erro'
    """
    db = get_db()

    cursor = db.execute(
        "DELETE FROM chamados WHERE id = ?",
        (id,),
    )

    if cursor.rowcount == 0:
        db.rollback()

        return jsonify({
            "mensagem": "Chamado não encontrado"
        }), 404

    db.commit()

    return "", 204


# ==================================================
# EXECUÇÃO DA API
# ==================================================

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True,
    )

# API de Chamados de Suporte

**Aluno:** JOSE IVAN SIMAO DA SILVA  
**Atividade:** 02 – Cadastro e Consulta de Chamados

## Sobre o projeto

Este projeto foi desenvolvido como parte das atividades individuais de introdução ao desenvolvimento de APIs utilizando Flask.

A aplicação permite cadastrar chamados de suporte, listar todos os chamados registrados e consultar um chamado específico pelo seu identificador.

Os dados são armazenados em memória utilizando estruturas Python, sem necessidade de banco de dados nesta etapa.

## Tecnologias utilizadas

- Python
- Flask
- uv
- Git
- GitHub
- GitHub Codespaces

## Estrutura do projeto

```text
chamados-ads/
├── src/
│   └── chamados_ads/
│       └── __init__.py
├── .gitignore
├── .python-version
├── app.py
├── LICENSE
├── pyproject.toml
├── README.md
└── uv.lock
```

## Instalação das dependências

Com o projeto aberto no terminal, execute:

```bash
uv sync --locked
```

Esse comando instala as dependências necessárias para executar a aplicação, utilizando as versões definidas no arquivo `uv.lock`.

## Como executar a aplicação

Para iniciar o servidor Flask, utilize:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

Após iniciar o servidor, a aplicação estará disponível na porta 5000.

## Endpoints da API

### 1. Rota inicial

- **Método:** GET
- **Caminho:** `/`
- **Resposta HTTP:** 200 OK
- **Formato:** JSON

Resposta:

```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

### 2. Cadastrar chamado

- **Método:** POST
- **Caminho:** `/chamados`
- **Resposta HTTP:** 201 Created
- **Formato:** JSON

Exemplo de requisição:

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

Comando para testar:

```bash
curl -i -X POST http://localhost:5000/chamados \
-H "Content-Type: application/json" \
-d '{"titulo":"Impressora sem conexão","descricao":"A impressora do laboratório não aparece na rede.","solicitante":"Ana","prioridade":"media"}'
```

A aplicação gera automaticamente um identificador inteiro, define o status inicial como `aberto` e armazena o chamado.

Exemplo de resposta:

```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```

### 3. Listar chamados

- **Método:** GET
- **Caminho:** `/chamados`
- **Resposta HTTP:** 200 OK
- **Formato:** Array JSON

Comando para testar:

```bash
curl -i http://localhost:5000/chamados
```

A resposta apresenta todos os chamados cadastrados.

Caso não existam chamados, a API retorna:

```json
[]
```

### 4. Consultar chamado por identificador

- **Método:** GET
- **Caminho:** `/chamados/{id}`
- **Resposta HTTP:** 200 OK quando encontrado.
- **Resposta HTTP:** 404 Not Found quando não encontrado.

Exemplo de consulta:

```bash
curl -i http://localhost:5000/chamados/1
```

Quando o chamado existe, a API retorna os dados correspondentes ao identificador informado.

Quando o chamado não existe, retorna:

```json
{
  "mensagem": "Chamado não encontrado"
}
```

## Armazenamento dos dados

Os chamados são armazenados em memória utilizando um dicionário Python.

Cada chamado recebe um identificador inteiro único durante a execução da aplicação.

Os dados permanecem disponíveis enquanto o servidor estiver em execução e podem desaparecer quando a aplicação for reiniciada.

Não é utilizado banco de dados nesta atividade.

## Testes realizados

Foram realizados testes utilizando o comando `curl` no terminal do GitHub Codespaces.

| Funcionalidade | Método | Resultado |
|---|---|---|
| Rota inicial | GET / | HTTP 200 |
| Cadastro de chamado | POST /chamados | HTTP 201 |
| Listagem de chamados | GET /chamados | HTTP 200 |
| Consulta por ID existente | GET /chamados/1 | HTTP 200 |
| Consulta por ID inexistente | GET /chamados/999 | HTTP 404 |

Todos os testes apresentaram os resultados esperados.

## Controle de versão

O projeto é versionado utilizando Git e hospedado no GitHub.

A entrega da primeira atividade está identificada pela tag `semana-01`.

A segunda atividade será identificada pela tag `semana-02`.

## Conclusão

Com esta atividade, foram implementadas funcionalidades de cadastro, listagem e consulta de chamados utilizando Flask.

Também foram praticados conceitos de rotas HTTP, requisições JSON, códigos de resposta HTTP, armazenamento em memória e controle de versão com Git e GitHub.

A aplicação representa a evolução da API inicial desenvolvida na Atividade 1, mantendo sua estrutura e adicionando novas funcionalidades.
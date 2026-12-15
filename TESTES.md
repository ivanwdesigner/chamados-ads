
# Registro dos testes manuais – Atividade 04

**Projeto:** API de Chamados de Suporte  
**Aluno:** JOSE IVAN SIMAO DA SILVA  
**Atividade:** 04 – CRUD persistido em SQLite  
**Versão da API:** 4.0.0  
**Interface utilizada:** Swagger UI (`/apidocs/`)  
**Ambiente de execução:** GitHub Codespaces  
**Data da execução:** 14/12/2026 (horário de Brasília)  
**Banco de dados:** SQLite  
**Arquivo do banco:** `instance/chamados.sqlite`  

**Observação:** Os testes foram realizados manualmente pela Swagger UI e pelo terminal do GitHub Codespaces, iniciando com um banco de dados vazio.

Os identificadores utilizados nos testes foram obtidos diretamente das respostas da API durante o cadastro, sem pressupor que a numeração começaria em 1.

## Preparação do ambiente

Antes da realização dos testes, foi verificada a sintaxe do arquivo `app.py` por meio do comando:

```bash
uv run python -m py_compile app.py
```

A verificação foi concluída sem erros.

Em seguida, o banco de dados foi inicializado:

```bash
uv run flask --app app init-db
```

Resultado observado:

```text
Banco de dados inicializado com sucesso.
```

A criação do arquivo do banco foi confirmada por meio do comando:

```bash
ls -la instance/
```

Após a confirmação, a API foi iniciada:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

O servidor Flask foi iniciado com sucesso e a documentação Swagger ficou disponível para a execução dos testes.

## Registro dos testes

| Passo | Operação executada | Resultado esperado | Status/resultado observado | Situação |
|---:|---|---|---|---|
| 1 | GET `/chamados` com banco vazio | HTTP 200 e array vazio `[]` | HTTP 200 — array vazio `[]` | Aprovado |
| 2 | POST `/chamados` — cadastrar primeiro chamado | HTTP 201, ID automático e status aberto | HTTP 201 — ID 1 gerado automaticamente e status aberto | Aprovado |
| 3 | POST `/chamados` — cadastrar segundo chamado | HTTP 201, ID distinto e status aberto | HTTP 201 — ID 2 gerado automaticamente e status aberto | Aprovado |
| 4 | GET `/chamados` | HTTP 200 e os dois registros cadastrados | HTTP 200 — chamados IDs 1 e 2 listados corretamente | Aprovado |
| 5 | GET `/chamados/1` | HTTP 200 e dados do chamado correspondente | HTTP 200 — dados originais do chamado ID 1 retornados corretamente | Aprovado |
| 6 | Reiniciar a API e executar GET `/chamados/1` | HTTP 200 e dados cadastrados preservados | HTTP 200 — chamado ID 1 permaneceu armazenado após reiniciar o servidor | Aprovado |
| 7 | PUT `/chamados/1` | HTTP 200, campos atualizados e ID preservado | HTTP 200 — título, descrição, prioridade e status atualizados, mantendo ID 1 e solicitante Ana | Aprovado |
| 8 | Reiniciar a API e executar GET `/chamados/1` | HTTP 200 e dados atualizados preservados | HTTP 200 — alterações permaneceram gravadas no SQLite | Aprovado |
| 9 | GET `/chamados/2` após atualização do primeiro chamado | HTTP 200 e segundo registro sem alterações | HTTP 200 — todos os dados originais do chamado ID 2 foram preservados | Aprovado |
| 10 | DELETE `/chamados/1` | HTTP 204, sem corpo de resposta | HTTP 204 — exclusão realizada sem corpo de resposta | Aprovado |
| 11 | Reiniciar a API e consultar os IDs 1 e 2 | HTTP 404 para o ID 1 e HTTP 200 para o ID 2 | ID 1: HTTP 404. ID 2: HTTP 200, com dados originais preservados | Aprovado |
| 12 | GET `/chamados/999` | HTTP 404 e mensagem de chamado não encontrado | HTTP 404 — mensagem JSON de chamado não encontrado | Aprovado |
| 13 | PUT `/chamados/999` | HTTP 404 e mensagem de chamado não encontrado | HTTP 404 — atualização de registro inexistente rejeitada | Aprovado |
| 14 | DELETE `/chamados/999` | HTTP 404 e mensagem de chamado não encontrado | HTTP 404 — exclusão de registro inexistente rejeitada | Aprovado |
| 15 | POST `/chamados` com JSON incompleto | HTTP 400 e mensagem de validação | HTTP 400 — cadastro incompleto rejeitado | Aprovado |
| 16 | PUT `/chamados/2` com JSON incompleto | HTTP 400 e mensagem de validação | HTTP 400 — atualização incompleta rejeitada | Aprovado |
| 17 | Executar novamente `init-db`, iniciar a API e realizar GET `/chamados` | HTTP 200 e registro existente preservado | Inicialização bem-sucedida. HTTP 200 — somente o chamado ID 2 permaneceu, sem alterações | Aprovado |

## JSON utilizado no cadastro 1

**Método:** POST  
**Rota:** `/chamados`

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

### Resposta obtida — HTTP 201

```json
{
  "descricao": "A impressora do laboratório não aparece na rede.",
  "id": 1,
  "prioridade": "media",
  "solicitante": "Ana",
  "status": "aberto",
  "titulo": "Impressora sem conexão"
}
```

O ID 1 foi gerado automaticamente pelo SQLite e o status inicial foi definido como `aberto`.

## JSON utilizado no cadastro 2

**Método:** POST  
**Rota:** `/chamados`

```json
{
  "titulo": "Computador não liga",
  "descricao": "O computador da secretaria não apresenta sinais de funcionamento.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```

### Resposta obtida — HTTP 201

```json
{
  "descricao": "O computador da secretaria não apresenta sinais de funcionamento.",
  "id": 2,
  "prioridade": "alta",
  "solicitante": "Carlos",
  "status": "aberto",
  "titulo": "Computador não liga"
}
```

O ID 2 foi gerado automaticamente pelo SQLite, sendo diferente do identificador do primeiro chamado.

## JSON utilizado na atualização

**Método:** PUT  
**Rota:** `/chamados/1`

```json
{
  "titulo": "Impressora do laboratório",
  "descricao": "Equipamento voltou a apresentar falha.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em_atendimento"
}
```

### Resposta obtida — HTTP 200

```json
{
  "descricao": "Equipamento voltou a apresentar falha.",
  "id": 1,
  "prioridade": "alta",
  "solicitante": "Ana",
  "status": "em_atendimento",
  "titulo": "Impressora do laboratório"
}
```

A atualização preservou o ID original do chamado.

Após a reinicialização da API, foi realizada uma nova consulta ao ID 1, confirmando que os dados atualizados permaneceram armazenados no banco SQLite.

## Testes de persistência

### Persistência do cadastro

Procedimentos realizados:

1. Cadastro de dois chamados utilizando POST.
2. Consulta dos registros cadastrados.
3. Encerramento do servidor Flask utilizando `Ctrl + C`.
4. Reinicialização da API.
5. Nova consulta ao chamado de ID 1.

Comando utilizado para reiniciar a API:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

**Resultado observado:** HTTP 200, com todos os dados originais do chamado preservados.

**Situação:** Aprovado.

### Persistência da atualização

Procedimentos realizados:

1. Atualização do chamado de ID 1 utilizando PUT.
2. Confirmação do retorno HTTP 200.
3. Encerramento do servidor Flask.
4. Reinicialização da API.
5. Nova consulta ao chamado de ID 1.
6. Consulta ao chamado de ID 2.

**Resultado observado:** O chamado de ID 1 permaneceu com os dados atualizados e o chamado de ID 2 permaneceu com todos os dados originais.

**Situação:** Aprovado.

### Persistência da exclusão

Procedimentos realizados:

1. Exclusão do chamado de ID 1 utilizando DELETE.
2. Confirmação do retorno HTTP 204 sem corpo.
3. Encerramento do servidor Flask.
4. Reinicialização da API.
5. Consulta ao chamado excluído.
6. Consulta ao chamado de ID 2.

Resultado da consulta ao ID 1 — HTTP 404:

```json
{
  "mensagem": "Chamado não encontrado"
}
```

Resultado da consulta ao ID 2 — HTTP 200:

```json
{
  "descricao": "O computador da secretaria não apresenta sinais de funcionamento.",
  "id": 2,
  "prioridade": "alta",
  "solicitante": "Carlos",
  "status": "aberto",
  "titulo": "Computador não liga"
}
```

**Resultado observado:** A exclusão permaneceu efetivada após a reinicialização da API, sem afetar o outro registro.

**Situação:** Aprovado.

## Testes de IDs inexistentes

Foi utilizado o identificador 999, inexistente no banco durante a execução dos testes.

| Método | Rota | HTTP esperado | HTTP obtido | Situação |
|---|---|---:|---:|---|
| GET | `/chamados/999` | 404 | 404 | Aprovado |
| PUT | `/chamados/999` | 404 | 404 | Aprovado |
| DELETE | `/chamados/999` | 404 | 404 | Aprovado |

Todas as operações retornaram a seguinte mensagem JSON:

```json
{
  "mensagem": "Chamado não encontrado"
}
```

## Testes de validação dos campos obrigatórios

### Validação do POST

**Método:** POST  
**Rota:** `/chamados`

JSON incompleto utilizado:

```json
{
  "titulo": "Teste de validação"
}
```

Resposta obtida — HTTP 400:

```json
{
  "mensagem": "Informe um JSON com titulo, descricao, solicitante e prioridade."
}
```

**Resultado observado:** O cadastro foi rejeitado corretamente.

**Situação:** Aprovado.

### Validação do PUT

**Método:** PUT  
**Rota:** `/chamados/2`

JSON incompleto utilizado:

```json
{
  "titulo": "Teste de atualização incompleta"
}
```

Resposta obtida — HTTP 400:

```json
{
  "mensagem": "Informe titulo, descricao, solicitante, status e prioridade."
}
```

**Resultado observado:** A atualização foi rejeitada corretamente. A listagem final confirmou que os dados originais do chamado de ID 2 permaneceram preservados.

**Situação:** Aprovado.

## Teste de reinicialização não destrutiva do banco

Para verificar se a inicialização do banco de dados preserva os registros existentes, foram realizados os seguintes procedimentos:

1. Encerramento da API utilizando `Ctrl + C`.
2. Nova execução do comando de inicialização do banco.
3. Reinicialização do servidor Flask.
4. Listagem de todos os chamados utilizando GET `/chamados`.

Comando utilizado:

```bash
uv run flask --app app init-db
```

Resultado apresentado no terminal:

```text
Banco de dados inicializado com sucesso.
```

Após iniciar novamente a API, foi realizada a listagem dos registros.

### Resposta final obtida — HTTP 200

```json
[
  {
    "descricao": "O computador da secretaria não apresenta sinais de funcionamento.",
    "id": 2,
    "prioridade": "alta",
    "solicitante": "Carlos",
    "status": "aberto",
    "titulo": "Computador não liga"
  }
]
```

O resultado confirmou que:

- O chamado de ID 1 permaneceu excluído.
- O chamado de ID 2 permaneceu armazenado.
- Os dados originais do chamado de ID 2 foram preservados.
- Nenhum registro indevido foi criado durante os testes de validação.
- A inicialização do banco não apagou os registros existentes.

O comportamento está de acordo com a utilização do comando `CREATE TABLE IF NOT EXISTS` no arquivo `schema.sql`.

**Situação:** Aprovado.

## Resultado geral

| Indicador | Resultado |
|---|---:|
| Total de cenários executados | 17 |
| Cenários aprovados | 17 |
| Cenários reprovados | 0 |
| Cenários pendentes | 0 |
| Percentual de aprovação | 100% |

## Conclusão

Todos os 17 cenários de testes manuais foram executados com sucesso utilizando a Swagger UI e o terminal do GitHub Codespaces.

A API de Chamados de Suporte apresentou os comportamentos esperados nas operações de cadastro, listagem, consulta individual, atualização e exclusão de chamados utilizando o banco de dados SQLite.

Os testes confirmaram a persistência dos registros após o encerramento e a reinicialização da aplicação, a preservação dos identificadores durante as atualizações e a manutenção dos demais registros após operações de atualização e exclusão.

Também foram comprovados o tratamento de identificadores inexistentes, a validação dos campos obrigatórios e a inicialização não destrutiva do banco de dados.

Com base nos resultados obtidos, os comportamentos funcionais testados estão de acordo com os requisitos da Atividade 04 – CRUD persistido em SQLite.

**Resultado final dos testes: 17 de 17 cenários aprovados.**

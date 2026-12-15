
# API de Chamados de Suporte

**Aluno:** JOSE IVAN SIMAO DA SILVA  
**Atividade:** 04 – CRUD persistido em SQLite

## Sobre o projeto

API REST de chamados de suporte desenvolvida com Flask, dando continuidade às atividades anteriores.

Nesta atividade, o armazenamento em memória foi substituído por um banco de dados SQLite, garantindo a persistência dos registros mesmo após o encerramento e a reinicialização do servidor.

A API permite cadastrar, listar, consultar, atualizar e excluir chamados de suporte. A documentação interativa das rotas é disponibilizada com Flasgger, seguindo o padrão Swagger 2.0.

## Tecnologias

- Python 3.14 ou superior, conforme configuração original do projeto
- Flask
- Flasgger
- Swagger UI
- SQLite
- uv
- Git e GitHub
- GitHub Codespaces

## Funcionalidades

- Cadastro de chamados com geração automática de ID.
- Definição automática do status inicial como `aberto`.
- Listagem de todos os chamados cadastrados.
- Consulta de chamado pelo ID.
- Atualização dos campos editáveis, preservando o ID original.
- Exclusão de chamados.
- Validação dos campos obrigatórios.
- Tratamento de registros inexistentes.
- Persistência dos dados em SQLite.
- Inicialização do banco sem perda de registros existentes.
- Documentação interativa da API com Swagger.

## Estrutura

```text
chamados-ads/
├── src/
│   └── chamados_ads/
│       └── __init__.py
├── instance/
│   └── chamados.sqlite
├── .gitignore
├── .python-version
├── app.py
├── schema.sql
├── pyproject.toml
├── uv.lock
├── README.md
├── TESTES.md
└── LICENSE
```

A pasta `instance/` e o arquivo `chamados.sqlite` são gerados localmente durante a inicialização do projeto e não são enviados ao GitHub.

## Requisitos

Para executar o projeto, é necessário possuir:

- Python compatível com a versão definida no arquivo `.python-version`.
- Gerenciador de dependências uv.
- Git.
- Terminal para execução dos comandos.

O SQLite está disponível na biblioteca padrão do Python, por meio do módulo `sqlite3`, não sendo necessária a instalação de uma dependência adicional.

## Instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/ivanwdesigner/chamados-ads.git
cd chamados-ads
```

Para acessar especificamente a versão correspondente à entrega da Atividade 04, após a publicação da tag, execute:

```bash
git checkout semana-04
```

### 2. Instalar as dependências

```bash
uv sync
```

O comando instala as dependências definidas no arquivo `pyproject.toml`, utilizando o arquivo `uv.lock` do projeto.

## Inicialização do banco de dados

Antes de iniciar a API pela primeira vez, execute:

```bash
uv run flask --app app init-db
```

Resultado esperado:

```text
Banco de dados inicializado com sucesso.
```

O banco de dados será criado automaticamente no seguinte caminho:

```text
instance/chamados.sqlite
```

A estrutura da tabela de chamados é definida no arquivo `schema.sql`.

A inicialização utiliza o comando SQL `CREATE TABLE IF NOT EXISTS`, permitindo executar novamente o comando de inicialização sem excluir registros existentes.

## Execução

Para iniciar a API, execute:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

Ou, alternativamente:

```bash
uv run python app.py
```

A API ficará disponível em:

http://localhost:5000/

Para encerrar o servidor, pressione `Ctrl + C` no terminal.

Os registros armazenados no SQLite permanecem disponíveis após o encerramento e a reinicialização da aplicação.

## Documentação Swagger

- Interface Swagger UI: http://localhost:5000/apidocs/
- Especificação Swagger JSON: http://localhost:5000/apispec_1.json

A documentação interativa permite consultar e executar as operações da API diretamente pelo navegador.

No GitHub Codespaces, acesse o endereço encaminhado da porta 5000 e acrescente `/apidocs/` ao final da URL.

## Estrutura dos chamados

| Campo | Tipo | Descrição |
|---|---|---|
| id | Inteiro | Identificador único gerado automaticamente pelo SQLite |
| titulo | Texto | Título do chamado |
| descricao | Texto | Descrição do problema |
| solicitante | Texto | Nome do solicitante |
| prioridade | Texto | Prioridade do chamado |
| status | Texto | Situação atual do chamado |

## Endpoints

| Método | Rota | Finalidade | Respostas principais |
|---|---|---|---|
| GET | `/` | Verificar se a API está funcionando | 200 |
| POST | `/chamados` | Cadastrar chamado no SQLite com status inicial `aberto` | 201; 400 |
| GET | `/chamados` | Listar todos os chamados; retorna `[]` quando vazio | 200 |
| GET | `/chamados/{id}` | Consultar chamado pelo ID | 200; 404 |
| PUT | `/chamados/{id}` | Atualizar título, descrição, solicitante, prioridade e status | 200; 400; 404 |
| DELETE | `/chamados/{id}` | Excluir chamado do banco de dados | 204; 404 |

## Códigos de resposta HTTP

| Código | Significado |
|---|---|
| 200 | Requisição realizada com sucesso |
| 201 | Chamado criado com sucesso |
| 204 | Chamado excluído com sucesso, sem corpo de resposta |
| 400 | Corpo JSON inválido ou campos obrigatórios ausentes ou inválidos |
| 404 | Chamado não encontrado |

### Exemplo de cadastro – POST `/chamados`

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

O ID é gerado automaticamente pelo SQLite e o status inicial é definido como `aberto`.

Resposta esperada: HTTP 201 Created.

O corpo da resposta contém todos os dados do chamado criado, incluindo o ID gerado.

### Exemplo de atualização – PUT `/chamados/{id}`

Utilize o ID efetivamente retornado pela API durante o cadastro.

```json
{
  "titulo": "Impressora do laboratório",
  "descricao": "Equipamento voltou a apresentar falha.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em_atendimento"
}
```

O PUT exige os cinco campos editáveis.

O ID original é preservado e somente o chamado indicado é atualizado.

Resposta esperada: HTTP 200 OK.

### Exemplo de consulta de registro inexistente

Quando o ID informado não existe no banco de dados, as operações GET, PUT e DELETE retornam HTTP 404 com a seguinte mensagem JSON:

```json
{
  "mensagem": "Chamado não encontrado"
}
```

### Exclusão de chamados

A operação DELETE remove somente o chamado correspondente ao ID informado.

Quando a exclusão é realizada com sucesso, a API retorna HTTP 204 No Content, sem corpo de resposta.

## Validação dos dados

A API verifica se o corpo da requisição é um objeto JSON válido e se todos os campos obrigatórios estão presentes.

Os campos obrigatórios devem conter valores textuais não vazios.

No cadastro, são obrigatórios:

- titulo
- descricao
- solicitante
- prioridade

Na atualização, são obrigatórios:

- titulo
- descricao
- solicitante
- prioridade
- status

Quando os dados são inválidos ou incompletos, a API retorna HTTP 400.

## Armazenamento e persistência

Nesta atividade, todos os registros são armazenados em um banco de dados SQLite.

O armazenamento em memória e o contador global de IDs utilizados nas atividades anteriores foram removidos.

As operações utilizam os seguintes comandos SQL:

| Operação | Comando SQL |
|---|---|
| Cadastro | INSERT INTO |
| Listagem | SELECT |
| Consulta por ID | SELECT com WHERE |
| Atualização | UPDATE com WHERE |
| Exclusão | DELETE FROM com WHERE |

As instruções SQL que recebem valores utilizam parâmetros representados pelo marcador `?`, evitando a concatenação direta dos dados fornecidos pelo usuário nas consultas.

As alterações de cadastro, atualização e exclusão são confirmadas por meio do método `commit()`.

A conexão com o banco de dados é gerenciada pelo contexto da aplicação Flask e encerrada ao final desse contexto.

A tabela de chamados utiliza uma chave primária inteira com `AUTOINCREMENT`, garantindo a geração automática dos identificadores.

A pasta `instance/` está incluída no arquivo `.gitignore`, impedindo o envio do banco de dados local ao repositório.

## Testes manuais

Foram realizados 17 cenários de testes utilizando a interface Swagger UI e o terminal do GitHub Codespaces.

Os testes verificaram:

- Listagem com banco vazio.
- Cadastro de dois chamados.
- Listagem dos registros cadastrados.
- Consulta individual por ID.
- Persistência do cadastro após reiniciar a API.
- Atualização de chamado com preservação do ID.
- Persistência da atualização após reiniciar a API.
- Preservação dos demais registros após atualização.
- Exclusão com resposta HTTP 204 sem corpo.
- Persistência da exclusão após reiniciar a API.
- Preservação dos demais registros após exclusão.
- Consulta de ID inexistente.
- Atualização de ID inexistente.
- Exclusão de ID inexistente.
- Validação dos campos obrigatórios no POST.
- Validação dos campos obrigatórios no PUT.
- Reinicialização do banco sem perda de registros.

### Resultado dos testes

| Situação | Quantidade |
|---|---:|
| Testes realizados | 17 |
| Testes aprovados | 17 |
| Testes reprovados | 0 |
| Aproveitamento | 100% |

Os procedimentos, os IDs retornados pela API, os códigos HTTP obtidos e os resultados observados estão documentados no arquivo [TESTES.md](TESTES.md).

## Controle de versão e entrega

As versões das atividades anteriores são preservadas por meio das tags do Git.

- `semana-01` – Atividade 01.
- `semana-02` – Atividade 02.
- `semana-03` – CRUD completo, documentação e testes da API.
- `semana-04` – CRUD persistido em SQLite.

Após concluir a implementação, atualizar a documentação e conferir os testes, os comandos utilizados para publicar a Atividade 04 são:

```bash
git add app.py schema.sql .gitignore README.md TESTES.md
git commit -m "feat: implementa CRUD persistido em SQLite"
git push origin main
git tag -a semana-04 -m "Entrega da atividade 4 - CRUD persistido em SQLite"
git push origin semana-04
```

O banco de dados local e os arquivos auxiliares das atividades anteriores não devem ser incluídos no commit.

## Link de entrega

https://github.com/ivanwdesigner/chamados-ads/tree/semana-04

## Autor

JOSE IVAN SIMAO DA SILVA

## Licença

Projeto disponibilizado sob a licença MIT.

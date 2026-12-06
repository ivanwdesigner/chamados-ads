# API de Chamados de Suporte

**Aluno:** JOSE IVAN SIMAO DA SILVA  
**Atividade:** 03 – CRUD Completo, Documentação e Testes da API

## Sobre o projeto

API de chamados de suporte desenvolvida com Flask. Nesta etapa, o projeto mantém os dados em memória e oferece cadastro, listagem, consulta, atualização e exclusão de chamados. A documentação das rotas é disponibilizada com Flasgger, seguindo Swagger 2.0.

## Tecnologias

- Python 3.14 ou superior (conforme configuração original do projeto)
- Flask
- Flasgger
- uv
- Git e GitHub

## Estrutura

```text
chamados-ads/
├── src/chamados_ads/__init__.py
├── app.py
├── pyproject.toml
├── uv.lock
├── README.md
└── TESTES.md
```

## Instalação

Com Python compatível e uv instalados, abra o terminal na pasta do projeto e execute:

```bash
uv lock
uv sync
```

O comando `uv lock` atualiza o arquivo de dependências para incluir o Flasgger. Depois, `uv sync` instala as dependências.

## Execução

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

Ou, alternativamente:

```bash
uv run python app.py
```

A API ficará disponível em `http://localhost:5000`.

## Documentação Swagger

- Interface Swagger UI: `http://localhost:5000/apidocs/`
- Especificação Swagger JSON: `http://localhost:5000/apispec_1.json`

## Endpoints

| Método | Rota | Finalidade | Respostas principais |
|---|---|---|---|
| GET | `/` | Verificar se a API está funcionando | 200 |
| POST | `/chamados` | Cadastrar chamado; o status inicial é `aberto` | 201; 400 para JSON/campos ausentes |
| GET | `/chamados` | Listar todos os chamados; retorna `[]` quando vazio | 200 |
| GET | `/chamados/{id}` | Consultar chamado pelo ID | 200; 404 |
| PUT | `/chamados/{id}` | Atualizar título, descrição, solicitante, status e prioridade | 200; 400; 404 |
| DELETE | `/chamados/{id}` | Excluir chamado; resposta 204 sem corpo | 204; 404 |

### Exemplo de cadastro – POST `/chamados`

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

O ID é gerado pela API e o status inicial é definido como `aberto`.

### Exemplo de atualização – PUT `/chamados/1`

```json
{
  "titulo": "Impressora do laboratório",
  "descricao": "Equipamento voltou a apresentar falha de conexão.",
  "solicitante": "Ana",
  "status": "em_atendimento",
  "prioridade": "alta"
}
```

O PUT exige os cinco campos editáveis. O ID não pode ser alterado e somente o chamado indicado é atualizado.

## Armazenamento

Os registros ficam em um dicionário Python durante a execução. Não há banco de dados nesta atividade; ao reiniciar o servidor, os dados em memória são perdidos.

## Testes manuais

Execute os dez cenários descritos em `TESTES.md` pela Swagger UI, começando com o servidor recém-iniciado. Registre os IDs realmente retornados pelo POST e os resultados observados. Não considere os resultados como concluídos antes de executar os cenários.

## Controle de versão e entrega

Depois de concluir os testes e atualizar o `uv.lock`, faça o commit e publique a tag solicitada:

```bash
git add app.py pyproject.toml uv.lock README.md TESTES.md
git commit -m "feat: completa CRUD e documenta API com Swagger"
git tag -a semana-03 -m "Entrega da atividade 3"
git push origin semana-03
```

A URL da entrega será:

`https://github.com/SEU_USUARIO/SEU_REPOSITORIO/tree/semana-03`

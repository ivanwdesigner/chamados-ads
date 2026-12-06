
# Registro dos testes manuais – Atividade 03

**Projeto:** API de Chamados de Suporte
**Interface utilizada:** Swagger UI (`/apidocs/`)
**Data da execução:** 05/12/2026
**Observação:** Testes realizados manualmente pela Swagger UI, com servidor recém-iniciado.

| Passo | Operação executada | Resultado esperado | Status/resultado observado | Situação |
|---:|---|---|---|---|
| 1 | GET `/chamados` sem registros | HTTP 200 e `[]` | HTTP 200 — lista vazia `[]` | Aprovado |
| 2 | POST `/chamados` – cadastrar dois chamados | HTTP 201 em ambos, IDs distintos e status aberto | Cadastro 1: ID 1, HTTP 201. Cadastro 2: ID 2, HTTP 201. Ambos com status aberto | Aprovado |
| 3 | GET `/chamados` | HTTP 200 e os dois registros | HTTP 200 — chamados IDs 1 e 2 listados | Aprovado |
| 4 | GET `/chamados/{id}` para cada ID criado | HTTP 200 e dados correspondentes | GET ID 1: HTTP 200. GET ID 2: HTTP 200 | Aprovado |
| 5 | PUT `/chamados/1` para atualizar o primeiro | HTTP 200; mesmo ID e campos atualizados | HTTP 200 — ID 1 preservado e campos atualizados | Aprovado |
| 6 | GET dos dois chamados novamente | Primeiro atualizado; segundo preservado | HTTP 200 — ID 1 atualizado e ID 2 mantido sem alterações | Aprovado |
| 7 | DELETE `/chamados/1` | HTTP 204, sem corpo | HTTP 204 — exclusão realizada sem corpo de resposta | Aprovado |
| 8 | GET do chamado excluído | HTTP 404 e mensagem de não encontrado | HTTP 404 — `{"mensagem":"Chamado não encontrado"}` | Aprovado |
| 9 | GET `/chamados` | HTTP 200 e somente o segundo registro | HTTP 200 — somente o chamado ID 2 permaneceu | Aprovado |
| 10 | PUT e DELETE para ID inexistente (999) | HTTP 404 em ambas as operações | PUT: HTTP 404. DELETE: HTTP 404. Registro existente preservado | Aprovado |

## JSON utilizado no cadastro 1

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

## JSON utilizado no cadastro 2

```json
{
  "titulo": "Computador não liga",
  "descricao": "O computador da recepção não está iniciando.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```

## JSON utilizado na atualização

```json
{
  "titulo": "Impressora do laboratório",
  "descricao": "Equipamento voltou a apresentar falha de conexão.",
  "solicitante": "Ana",
  "status": "em_atendimento",
  "prioridade": "alta"
}
```

## Testes complementares

- GET `/chamados/999`: HTTP 404 — mensagem de chamado não encontrado.
- POST `/chamados` com campo obrigatório ausente (`prioridade`): HTTP 400 — erro de validação dos campos obrigatórios.

## Resultado geral

**Total de cenários principais:** 10
**Aprovados:** 10
**Reprovados:** 0

**Testes complementares:** aprovados.

**Conclusão:** Todos os dez cenários principais foram executados com sucesso pela Swagger UI. O CRUD de chamados apresentou os comportamentos esperados para criação, consulta, atualização e exclusão de registros, incluindo o tratamento de IDs inexistentes e validação de dados obrigatórios.

A documentação e os testes demonstram o funcionamento esperado da API de Chamados de Suporte.

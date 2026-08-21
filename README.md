# Mini Projeto Docker API Flask com PostgreSQL


# Mini Projeto Docker

API Flask com PostgreSQL.

## Descrição

API simples com CRUD de usuários, desenvolvida com **Flask** e **PostgreSQL**, rodando via **Docker Compose**.

## Como rodar

```bash
docker compose up --build
```

## Endpoints

* `GET /usuarios` — Lista todos os usuários
* `POST /usuarios` — Cria um novo usuário
* `PUT /usuarios/<id>` — Atualiza um usuário
* `DELETE /usuarios/<id>` — Remove um usuário
* `GET /health` — Verifica se a API está funcionando

## Tecnologias

* Python
* Flask
* PostgreSQL
* Docker
* Docker Compose

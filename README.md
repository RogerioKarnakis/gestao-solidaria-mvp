# Gestão Solidária — MVP de Controle de Doações

Sistema web *mobile-first* desenvolvido para a disciplina de **Projeto de Software**, com o objetivo de substituir as fichas de papel utilizadas no pátio de uma associação comunitária por um fluxo digital ágil, seguro e acessível para os voluntários.

* **Autor:** Rogerio A. R. Karnakis
* **Alinhamento:** ODS 1 — Erradicação da Pobreza (Meta 1.3)

## Tecnologias Utilizadas
* **Back-end:** Python 3, Flask (arquitetura MVC) e Flask-SQLAlchemy (ORM)
* **Front-end:** HTML5, Bootstrap 5.3 (otimizado para telas de 360px)
* **Banco de Dados:** PostgreSQL
* **Testes e CI:** Pytest e GitHub Actions

## Funcionalidades Principais (MVP)
* **RF01 — Cadastro de Famílias:** Registro de beneficiários com validação de CPF único, endereço e quantidade de dependentes.
* **RF02 — Consulta Rápida:** Busca por nome ou CPF na tela inicial e visualização do status e do saldo em estoque.
* **RF03 — Registro de Entrega:** Confirmação de entrega de doações com baixa automática no estoque apenas para famílias com status ativo.

## Segurança e Acessibilidade
* **Segurança (RNF01 / RNF02):** Rotas protegidas por sessão autenticada, consultas parametrizadas via ORM (prevenção contra SQL Injection), sanitização contra XSS e credenciais isoladas em variáveis de ambiente (`.env`).
* **Acessibilidade (RNF04):** Interface desenhada para uso com uma única mão no celular, com botões de área mínima de **44x44 px**, contraste mínimo de **4,5:1**, rótulos persistentes e alertas multimodais (cor, ícone e texto).

## Estrutura do Projeto
```text
gestao-solidaria-mvp/
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   ├── templates/
│   └── static/
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
├── run.py
└── README.md

# Plataforma de Estudos GCM Pouso Alegre — v12

Versão melhorada da plataforma em Flask, com foco em segurança básica, fluxo de estudo mais guiado e UX mais prática.

## O que entrou nesta versão

- home com atalho para continuar de onde parou
- dashboard com ações rápidas
- simulado com filtro de quantidade de questões
- banco de erros com remoção individual
- logout por POST
- proteção simples por token CSRF nos formulários
- healthcheck verificando banco
- limpeza do projeto (sem banco SQLite e cache dentro do zip)
- variáveis de ambiente de exemplo

## Como rodar

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Abra no navegador:

```bash
http://127.0.0.1:5000
```

## Configuração opcional

Crie um arquivo `.env` ou configure as variáveis do sistema com base no `.env.example`.

Variáveis úteis:

- `SECRET_KEY`
- `FLASK_DEBUG`
- `SESSION_COOKIE_SECURE`
- `QUIZ_DEFAULT_LIMIT`
- `QUIZ_MAX_HISTORY`

## Tecnologias

- Flask
- Flask-Login
- Flask-SQLAlchemy
- SQLite

## Observação

Na primeira execução, o banco será criado automaticamente dentro da pasta `instance`.


## Tutor IA integrado

- Nova página `Tutor IA` dentro do site.
- Aceita chave da API no próprio navegador, sem gravar no banco.
- Permite conversar com contexto da matéria aberta.
- Requer a dependência `openai-agents` instalada no ambiente.

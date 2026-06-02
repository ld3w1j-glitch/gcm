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

## Atualização aplicada nesta entrega

- PDF da Retificação nº 01 analisado e transformado em área própria no site.
- Nova página `Retificação` com comparativo antes/agora, cronograma atualizado, critérios de desempate e etapas do concurso.
- Dashboard e início agora exibem alerta da nova data da prova objetiva.
- Simulado recebeu questões novas sobre a retificação para fixar data da prova, isenção e desempate.

Principais mudanças do edital consideradas:

- Prova objetiva: 02/08/2026 às 09h15.
- Isenção: 02/06 a 05/06/2026.
- Inscrições e envio de laudos: 02/06 a 02/07/2026.
- Desempate: idade igual ou superior a 60 anos passa a ser o primeiro critério.
- Curso de formação: 15/05 a 23/11/2027, com resultado final em 10/12/2027.

## Configuração da API Gemini

O site agora permite usar o Gemini no Tutor IA.

Opções:

1. Pelo próprio site: entre em **API Gemini**, cole a chave, escolha o provedor **Gemini** e o modelo desejado. A chave fica apenas no navegador do usuário.
2. Pelo servidor/Railway: configure a variável de ambiente `GEMINI_API_KEY`. Assim o tutor IA usa a chave do servidor quando o campo do formulário estiver vazio.

Variáveis opcionais:

- `AI_PROVIDER=gemini`
- `GEMINI_MODEL=gemini-2.5-flash`
- `GEMINI_API_KEY=sua_chave`

Modelos Gemini disponíveis na interface:

- `gemini-2.5-flash`
- `gemini-2.5-flash-lite`
- `gemini-2.5-pro`

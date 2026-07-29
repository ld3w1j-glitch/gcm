# Plataforma de Estudos GCM Pouso Alegre — V15

Sistema Flask preparado para o Concurso da Guarda Civil Municipal de Pouso Alegre/MG, Edital nº 01/2026, banca IBGP.

## O que esta versão oferece

- checklist integral do Anexo II, com 76 tópicos e marcação por usuário;
- 51 aulas ampliadas e conteúdo vinculado ao edital;
- banco com 142 questões comentadas e corretamente filtráveis;
- guia completo da história de Pouso Alegre em 10 capítulos, com roteiro de leitura, linha do tempo, geografia urbana, glossário e fontes oficiais;
- simulado oficial de 40 questões, 4 horas e nota ponderada de 0 a 100;
- distribuição real: Português 25 pontos, Lógica 10, Informática 10, História/Geografia 10 e Específicos 45;
- diagnóstico por matéria e histórico de tentativas;
- banco automático de erros;
- revisão final econômica para impressão;
- biblioteca de leis e fontes oficiais;
- flashcards de revisão ativa;
- TAF com exercícios, execução, mínimos eliminatórios e tabelas de pontuação do Anexo V;
- plano de reta final e checklist do dia da prova;
- login e progresso individual;
- Tutor IA por Gemini, Ollama local ou OpenAI opcional.

> A plataforma ajuda a organizar e medir a preparação, mas não pode garantir aprovação. Para aumentar a margem, não use apenas o mínimo de 50 pontos como meta: busque 70 ou mais nos simulados.

## Executar no Windows

Para iniciar com dois cliques, execute `INICIAR_WINDOWS.bat`. Na primeira vez, ele cria o ambiente e instala as dependências.

Se preferir fazer manualmente, use o Prompt de Comando dentro da pasta:

```bat
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

Abra:

```text
http://127.0.0.1:5000
```

Na primeira execução, o banco SQLite é criado automaticamente na pasta `instance`.
O pacote `tzdata` também é instalado para garantir o funcionamento do fuso de São Paulo no Windows.

## Tutor IA

Gemini e Ollama usam a integração já incluída no projeto.

Para habilitar também o provedor OpenAI:

```bat
pip install -r requirements-ai.txt
```

O Ollama funciona localmente. Exemplo:

```bat
ollama pull qwen2.5:3b
ollama serve
```

## Variáveis úteis

Copie `.env.example` apenas como referência e configure as variáveis no Windows ou na hospedagem:

- `SECRET_KEY`: obrigatória em publicação;
- `DATABASE_URL`: SQLite local por padrão;
- `ADMIN_EMAIL` ou `ADMIN_USERNAME`: define explicitamente o administrador;
- `SESSION_COOKIE_SECURE=true`: use em produção HTTPS;
- `GEMINI_API_KEY`, `OPENAI_API_KEY`: opcionais;
- `AI_PROVIDER`, `GEMINI_MODEL`, `OPENAI_MODEL`, `OLLAMA_MODEL`: opcionais.

Não existe mais administrador automático apenas por criar o usuário `admin`.

## Railway

O projeto contém `Procfile` e pode iniciar com:

```text
gunicorn app:app
```

Para manter SQLite entre deploys, use um volume persistente e defina, por exemplo:

```text
DATABASE_URL=sqlite:////data/study_platform.db
```

Veja também `README_DEPLOY.md`.

## Fontes do conteúdo

O menu **Fontes oficiais** reúne página do concurso, edital, Anexo II, TAF, leis municipais, Prefeitura e IBGE. Em caso de nova retificação, a publicação oficial mais recente sempre prevalece.

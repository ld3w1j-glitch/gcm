# Publicar o site online via GitHub + hospedagem

## Importante
Este projeto é Flask. Então o repositório do GitHub sozinho **não executa** o site.
Você precisa:
1. enviar o código para o GitHub
2. conectar o repositório a um host como Render ou Railway
3. compartilhar o link público gerado por esse host

## Opção recomendada: Render
1. Crie um repositório no GitHub e envie todos os arquivos.
2. No Render, crie um **Web Service** conectado ao repositório.
3. Use:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
4. Defina uma variável `SECRET_KEY`.
5. Para manter os dados do SQLite, anexe um disco persistente e use:
   - `DATABASE_URL=sqlite:////var/data/study_platform.db`
6. Depois do deploy, compartilhe o link `onrender.com`.

## Opção 2: Railway
1. Crie um projeto novo.
2. Escolha **Deploy from GitHub repo**.
3. Conecte o repositório.
4. Configure o start command, se necessário, como:
   - `gunicorn app:app`
5. Defina `SECRET_KEY`.
6. Se for manter SQLite, monte um volume e configure:
   - `DATABASE_URL=sqlite:////data/study_platform.db`
7. Gere o domínio público do projeto.

## GitHub Pages
GitHub Pages serve para site estático. Não roda Flask com login e banco.

## Dica
Se você quiser algo mais estável para vários usuários, o ideal é trocar SQLite por PostgreSQL.

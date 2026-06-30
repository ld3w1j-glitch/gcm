# GCM Plataforma Melhorada - V13

## O que foi melhorado

1. **Painel Admin básico**
   - Nova rota: `/admin`
   - Mostra usuários cadastrados, progresso, quantidade de erros, simulados e média.
   - Para acessar, crie um usuário chamado `admin` ou configure a variável `ADMIN_EMAIL` no servidor.

2. **Tutor IA com Ollama Local**
   - Agora o Tutor IA aceita 3 provedores:
     - Gemini
     - OpenAI
     - Ollama Local
   - Para usar Ollama:
     ```bash
     ollama pull llama3.2:3b
     ollama run llama3.2:3b
     ```
   - Depois abra o site, vá em **IA**, selecione **Ollama Local** e deixe o campo de chave vazio.

3. **Melhorias de interface**
   - Melhor responsividade para celular.
   - Tabela administrativa moderna.
   - Ajustes no menu e nos cards.

4. **Configuração de IA mais clara**
   - A tela antiga “API Gemini” virou tela de configuração geral de IA.
   - Explica Gemini, OpenAI e Ollama Local.

## Como rodar

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Acesse:

```text
http://127.0.0.1:5000
```

## Observação

O conteúdo das matérias e questões continua no arquivo `data.py`. A próxima evolução ideal é criar um CRUD completo para editar aulas e questões pela área Admin.

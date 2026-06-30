# Melhorias V14 - Materiais de Estudo GCM Pouso Alegre

Esta versão adiciona uma central de preparação focada em estudo para Guarda Civil Municipal de Pouso Alegre.

## Novas páginas

- `/materiais` - Central de materiais.
- `/trilha-gcm` - Trilha por missões de estudo.
- `/biblioteca-leis` - Biblioteca de leis e temas para revisão.
- `/flashcards` - Flashcards por baralho.
- `/taf` - Plano base de preparação física.
- `/simulado-ibgp` - Atalhos de simulado direcionado.

## O que foi melhorado

- Navegação com novos atalhos no menu.
- Dashboard com card de acesso à Central de Materiais.
- Biblioteca com Constituição, Lei 13.022/2014, Direitos Humanos, Trânsito, normas municipais e história/geografia local.
- Trilha em formato de missão, simulando uma experiência mais parecida com plataforma de curso.
- Flashcards de revisão ativa.
- Módulo de TAF com controle semanal manual.
- CSS extra para cards, missões, tabela de treino e biblioteca.

## Como rodar

```bash
pip install -r requirements.txt
python app.py
```

Depois acesse no navegador:

```text
http://127.0.0.1:5000
```

## Observação importante

O conteúdo foi organizado como base de estudo e pode ser expandido pelo painel admin ou diretamente no código. Para uso real em concurso, confira sempre o edital oficial e atualize pesos, datas, cargos e etapas conforme a publicação vigente.
